"""Source refinement on frozen coarse exterior geometry; not full convergence."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import copy
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, write_json, validate_hashes, require_single_threads
from holographic_bulk_exterior_fourier_response_control import calculate, relative
from holographic_bulk_exterior_fourier_response_replay import read_verified, REFERENCE
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


def make_jobs(manifest):
    result = []
    for source in (16, 24):
        for original in manifest['jobs']:
            if original['case'] != 'baseline':
                continue
            job = copy.deepcopy(original)
            job.update(source=source, case=f'source{source}', key=f's{source}-'+original['key'])
            result.append(job)
    if not result:
        raise ValueError('Missing reference geometry.')
    return result


def aggregate(rows, jobs, reference):
    expected = {j['key']: j for j in jobs}
    if len(expected) != len(jobs) or len(rows) != len(jobs):
        raise ValueError('Invalid job count.')
    actual = {r['job']['key']: r for r in rows}
    if set(actual) != set(expected) or any(r['job'] != expected[k] for k, r in actual.items()):
        raise ValueError('Missing, duplicate or changed job.')
    q36 = CollarWeight(.04, .4, 36).normalization
    totals = {'8': reference['totals']['baseline'], '12': reference['totals']['source']}
    momenta, masses = [], {}
    for source in (16, 24):
        mass = float(2*np.sum(source_grid(source, 2*source)[2]))
        masses[str(source)] = mass
        totals[str(source)] = []
        for observer in (0, 1):
            selected = [r for r in rows if r['job']['source'] == source and r['job']['point_index'] == observer]
            if not selected:
                raise ValueError('Missing source/observer.')
            count = selected[0]['job']['total_nodes']
            coverage = np.zeros(count, dtype=int)
            terms = {str(order): np.zeros((count, 3, 3)) for order in (24, 32)}
            for row in selected:
                indices = row['job']['indices']
                if len(set(indices)) != len(indices) or any(i < 0 or i >= count for i in indices):
                    raise ValueError('Invalid indices.')
                coverage[indices] += 1
                for order, dest in terms.items():
                    value = row['results'][order]
                    if value['radial_normalization'] != q36 or not np.isclose(value['source_mass'], mass, rtol=1e-14, atol=0):
                        raise ValueError('Changed normalization or source mass.')
                    array = np.asarray(value['terms'])
                    if array.shape != (len(indices), 3, 3) or not np.all(np.isfinite(array)):
                        raise ValueError('Invalid terms.')
                    dest[indices] = array
                momenta.append(dict(key=row['job']['key'], tensor=relative(row['results']['24']['tensor'], row['results']['32']['tensor']),
                                    square=relative(row['results']['24']['square'], row['results']['32']['square'])))
            if np.any(coverage != 1):
                raise ValueError('Incomplete or duplicate spatial coverage.')
            values = {order: array.sum(axis=0).tolist() for order, array in terms.items()}
            totals[str(source)].append(dict(point=selected[0]['job']['point'], values=values, nodes=count,
                                            source_mass=mass,
                                            sampled_absolute_sum=float(np.linalg.norm(terms['32'], axis=(1, 2)).sum())))
    changes = {}
    for lo, hi in ((8, 12), (12, 16), (16, 24)):
        changes[f'{lo}_to_{hi}'] = [relative(a['values']['32'], b['values']['32'])
                                   for a, b in zip(totals[str(lo)], totals[str(hi)])]
    integrated = [relative(v['values']['24'], v['values']['32']) for source in ('16', '24') for v in totals[source]]
    def passes(values):
        return bool(values) and all(v['relative'] is not None and v['relative'] < 1e-3 for v in values)
    gates = dict(source16_to24=passes(changes['16_to_24']), momentum_integrated=passes(integrated),
                 momentum_tensor=passes([v['tensor'] for v in momenta]),
                 momentum_square=passes([v['square'] for v in momenta]))
    return dict(totals=totals, source_changes=changes, source_masses=masses,
                ring_momentum=momenta, integrated_momentum=integrated, gates=gates, threshold=1e-3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('Require 1..32 workers.')
    require_single_threads()
    reference, old_manifest, _ = read_verified(REFERENCE)
    for key in ('momentum', 'tensor', 'square'):
        if reference['gates'][key] is not True:
            raise ValueError('Reference Fourier control failed.')
    baseline = [j for j in old_manifest['jobs'] if j['case'] == 'baseline']
    finer = [j for j in old_manifest['jobs'] if j['case'] == 'source']
    for a, b in zip(baseline, finer, strict=True):
        for field in ('nodes', 'volumes', 'indices', 'point', 'point_index', 'total_nodes'):
            if a[field] != b[field]:
                raise ValueError('Source reference geometry differs.')
    jobs = make_jobs(old_manifest)
    hashes = dict(reference['sha256'])
    for name in (REFERENCE, 'scripts/holographic_bulk_exterior_fourier_response_replay.py',
                 'scripts/holographic_bulk_exterior_source_sequence.py',
                 'tests/test_holographic_bulk_exterior_source_sequence.py',
                 'docs/holographic_bulk_exterior_source_sequence_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    manifest = dict(jobs=jobs, sha256=hashes, workers=args.workers, retained_reference_gates=reference['gates'])
    token = digest(manifest)
    out = ROOT/'data/derived/holographic-bulk-exterior-source-sequence-v1'
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
    rows = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for future in as_completed([pool.submit(calculate, job, token) for job in jobs]):
            row = future.result()
            rows.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/{len(jobs)}', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    if any(r['input_digest'] != token for r in rows):
        raise ValueError('Changed manifest token.')
    report = aggregate(sorted(rows, key=lambda r: r['job']['key']), jobs, reference)
    report.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Source and momentum refinement on the original unconverged coarse distance3 geometry. '
                        'Not spatial/domain/cutoff convergence or a full metric/entropy result.')
    write_json(out/'report.json', report)
    print(json.dumps(dict(changes=report['source_changes'], gates=report['gates']), indent=2), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Source sequence failed; evidence retained.')


if __name__ == '__main__':
    main()
