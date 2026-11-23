"""Verify matched response receipts and localize legacy disagreement by chunk."""
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, write_json
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_exterior_fourier_response_control import PILOT, aggregate

REFERENCE = 'data/derived/holographic-bulk-exterior-fourier-response-control-v1/report.json'


def read_verified(name):
    path = ROOT/name
    report = json.loads(path.read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(path.parent, report['checkpoint_sha256'])
    manifest = json.loads((path.parent/'manifest.json').read_text())
    rows = []
    for filename in report['checkpoint_sha256']:
        if filename == 'manifest.json':
            continue
        wrapper = json.loads((path.parent/filename).read_text())
        row = wrapper['payload']
        if digest(row) != wrapper['payload_sha256'] or row['input_digest'] != digest(manifest):
            raise ValueError('Payload or manifest mismatch.')
        rows.append(row)
    return report, manifest, rows


def main():
    report, manifest, rows = read_verified(REFERENCE)
    pilot, _, old_rows = read_verified(PILOT)
    replay = aggregate(sorted(rows, key=lambda r: r['job']['key']), manifest['jobs'], pilot)
    if json.loads(json.dumps(replay)) != {key: report[key] for key in replay}:
        raise ValueError('Reaggregation mismatch.')
    q36 = CollarWeight(.04, .4, 36).normalization
    if any(v['radial_normalization'] != q36 for row in rows for v in row['results'].values()):
        raise ValueError('Not the declared fixed Q36.')
    chunks = []
    for case in report['totals']:
        for observer in (0, 1):
            selected = [r for r in rows if r['job']['case'] == case and r['job']['point_index'] == observer]
            count = selected[0]['job']['total_nodes']
            terms = np.zeros((count, 3, 3))
            nodes = np.zeros((count, 3))
            for row in selected:
                indices = row['job']['indices']
                terms[indices] = row['results']['32']['terms']
                nodes[indices] = row['job']['nodes']
            old = sorted((r for r in old_rows if r['job']['case'] == case and r['job']['point_index'] == observer),
                         key=lambda r: r['job']['start'])
            for row in old:
                job = row['job']
                sl = slice(job['start'], job['stop'])
                if not np.array_equal(nodes[sl], job['nodes']):
                    raise ValueError('Node ordering differs from old chunk.')
                delta = terms[sl].sum(axis=0)-row['hTT_over_G']
                chunks.append(dict(case=case, point_index=observer, legacy_key=job['key'],
                                   start=job['start'], stop=job['stop'],
                                   min_z=float(nodes[sl, 0].min()), max_z=float(nodes[sl, 0].max()),
                                   delta=delta.tolist(), absolute=float(np.linalg.norm(delta))))
    chunks.sort(key=lambda r: r['absolute'], reverse=True)
    checks = []
    for case in report['totals']:
        for observer in (0, 1):
            differences = [r['delta'] for r in chunks if r['case'] == case and r['point_index'] == observer]
            actual = np.asarray(report['totals'][case][observer]['values']['32'])-pilot['totals'][case][observer]['hTT_over_G']
            error = float(np.linalg.norm(np.sum(differences, axis=0)-actual))
            if error > 1e-15:
                raise ValueError('Chunk discrepancy does not recover total.')
            checks.append(dict(case=case, point_index=observer, absolute_replay_error=error))
    output = ROOT/'data/derived/holographic-bulk-exterior-fourier-response-replay-v1'
    output.mkdir(parents=True, exist_ok=False)
    hashes = {name: sha256(ROOT/name) for name in (REFERENCE, PILOT, str(__file__).removeprefix(str(ROOT)+'/'))}
    result = dict(sha256=hashes, reaggregation_exact=True, fixed_Q36=q36,
                  verified_response_jobs=len(rows), verified_legacy_jobs=len(old_rows),
                  chunk_replay=checks, ranked_chunks=chunks,
                  scope='Localization only. Ranking by norm does not account for cancellation; '
                        'no attribution of discrepancy to either backend without further refinement.')
    write_json(output/'report.json', result)
    print(json.dumps(dict(response_jobs=len(rows), legacy_jobs=len(old_rows), top_chunks=chunks[:6]), indent=2))


if __name__ == '__main__':
    main()
