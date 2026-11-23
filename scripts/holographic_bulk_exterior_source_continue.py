"""Continue a frozen source sequence without changing prior evidence."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import copy
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, write_json, require_single_threads
from holographic_bulk_exterior_fourier_response_control import calculate
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_extension import assemble, compare, environment

REFERENCE = 'data/derived/holographic-bulk-exterior-source-extension-v1/report.json'


def make_jobs(jobs, source):
    old_source = max(j['source'] for j in jobs)
    if isinstance(source, bool) or not isinstance(source, int) or source <= old_source:
        raise ValueError('Require an integer source order above the reference.')
    result = []
    for old in jobs:
        if old['source'] != old_source:
            continue
        job = copy.deepcopy(old)
        job.update(source=source, case=f'source{source}', key=f's{source}-'+old['key'])
        result.append(job)
    return old_source, result


def aggregate(rows, jobs, old_rows, old_jobs):
    new, totals = assemble(rows, jobs)
    old, old_totals = assemble(old_rows, old_jobs)
    sources = {j['source'] for j in jobs}
    if len(sources) != 1:
        raise ValueError('Continuation expects one new source order.')
    source = sources.pop()
    previous = max(j['source'] for j in old_jobs)
    changes, momentum = [], []
    for observer in (0, 1):
        values = new[source, observer]
        changes.append(compare(old[previous, observer], values))
        low = dict(values, arrays={'32': values['arrays']['24']})
        momentum.append(compare(low, values))
    def passes(values):
        return all(v is not None and np.isfinite(v) and v < 1e-3 for v in values)
    gates = {}
    for label, values in (('source', changes), ('momentum', momentum)):
        gates[label+'_integrated'] = passes([v['integrated']['relative'] for v in values])
        gates[label+'_absolute_node_sum'] = passes([v['absolute_node_change_over_total'] for v in values])
    totals.update(old_totals)
    return dict(totals=totals, previous_source=previous, source=source,
                source_changes=changes, momentum=momentum, gates=gates, threshold=1e-3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', default=REFERENCE)
    parser.add_argument('--source', type=int, default=64)
    parser.add_argument('--output', type=Path, default=ROOT/'data/derived/holographic-bulk-exterior-source64-v1')
    args = parser.parse_args()
    require_single_threads()
    old, manifest, old_rows = read_verified(args.reference)
    _, rebuilt = assemble(old_rows, manifest['jobs'])
    if any(value != old['totals'][source] for source, value in rebuilt.items()):
        raise ValueError('Reference total fails replay.')
    for key in ('momentum_integrated', 'momentum_absolute_node_sum'):
        if old['gates'][key] is not True:
            raise ValueError('Reference Fourier check failed.')
    previous, jobs = make_jobs(manifest['jobs'], args.source)
    hashes = dict(old['sha256'])
    for name in (args.reference, 'scripts/holographic_bulk_exterior_source_continue.py',
                 'tests/test_holographic_bulk_exterior_source_continue.py',
                 'docs/holographic_bulk_exterior_source_continue_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    metadata = dict(jobs=jobs, sha256=hashes, workers=32, environment=environment(),
                    retained_previous_gates=old['gates'], previous_source=previous)
    token = digest(metadata)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', metadata)}
    rows = []
    with ProcessPoolExecutor(max_workers=32) as pool:
        for future in as_completed([pool.submit(calculate, j, token) for j in jobs]):
            row = future.result()
            rows.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/{len(jobs)}', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    if any(r['input_digest'] != token for r in rows):
        raise ValueError('Manifest identity changed.')
    selected = [r for r in old_rows if r['job']['source'] == previous]
    result = aggregate(rows, jobs, selected, [r['job'] for r in selected])
    result.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Same coarse distance3 geometry and fixed regulator; no spatial/domain/cutoff convergence, '
                        'full metric, entropy, novelty or new physics claim.')
    write_json(out/'report.json', result)
    print(json.dumps(result['gates']), flush=True)
    if not all(result['gates'].values()):
        raise SystemExit('Source continuation failed; evidence retained.')


if __name__ == '__main__':
    main()
