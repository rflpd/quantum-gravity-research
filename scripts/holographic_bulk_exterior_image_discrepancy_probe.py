"""Refine the largest matched-response discrepancy, without changing its gate."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, write_json, validate_hashes, require_single_threads
from holographic_bulk_exterior_fourier_response_replay import read_verified, REFERENCE, PILOT
from holographic_bulk_exterior_fourier_ring_control import sample
from holographic_bulk_euclidean_kernel_fast import contract


def calculate(job):
    require_single_threads()
    node = job['node']
    result = sample('image', dict(source=8, xorder=job['xorder'], yorder=job['yorder'], radial_order=36),
                    node[0], [node[1:]])
    tensor = np.asarray(result['tensor'])
    term = 16*np.pi*job['volume']*node[0]**4*contract(job['point'], np.asarray([node]), tensor)[0]
    return dict(job=job, sample=result, term=term.tolist())


def main():
    require_single_threads()
    report, _, rows = read_verified(REFERENCE)
    pilot, _, legacy = read_verified(PILOT)
    target = next(r for r in legacy if r['job']['key'] == 'domain-0-00160')
    job = target['job']
    if job['config']['source'] != 8:
        raise ValueError('Unexpected source order.')
    terms = {}
    for row in rows:
        if row['job']['case'] == 'domain' and row['job']['point_index'] == 0:
            terms.update(zip(row['job']['indices'], row['results']['32']['terms']))
    reference = np.sum([terms[i] for i in range(job['start'], job['stop'])], axis=0)
    jobs = [dict(key=f'{xorder}-{i:02d}', xorder=xorder, yorder=yorder,
                 node=node, volume=volume, point=job['point'])
            for xorder, yorder in ((12, 16), (20, 28))
            for i, (node, volume) in enumerate(zip(job['nodes'], job['volumes']))]
    hashes = {name: sha256(ROOT/name) for name in (REFERENCE, PILOT,
        'data/derived/holographic-bulk-exterior-fourier-response-replay-v1/report.json',
        'scripts/holographic_bulk_exterior_image_discrepancy_probe.py',
        'scripts/holographic_bulk_exterior_fourier_response_replay.py')}
    out = ROOT/'data/derived/holographic-bulk-exterior-image-discrepancy-probe-v1'
    out.mkdir(parents=True, exist_ok=False)
    manifest = dict(jobs=jobs, sha256=hashes, workers=32,
                    selection='Largest chunk norm discrepancy; diagnostic selection, not independent validation.',
                    criterion='Refined chunk relative difference <1e-3; no whole-domain acceptance.')
    token = digest(manifest)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
    results = []
    with ProcessPoolExecutor(max_workers=32) as pool:
        for future in as_completed([pool.submit(calculate, j) for j in jobs]):
            row = future.result()
            row['input_digest'] = token
            results.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(results)}/{len(jobs)}', flush=True)
    if sorted(r['job']['key'] for r in results) != sorted(j['key'] for j in jobs):
        raise ValueError('Coverage mismatch.')
    values = {'8': target['hTT_over_G']}
    for order in (12, 20):
        values[str(order)] = np.sum([r['term'] for r in sorted(results, key=lambda r: r['job']['key'])
                                    if r['job']['xorder'] == order], axis=0).tolist()
    comparisons = {key: dict(absolute=float(np.linalg.norm(np.asarray(value)-reference)),
                            relative=float(np.linalg.norm(np.asarray(value)-reference)/np.linalg.norm(reference)))
                   for key, value in values.items()}
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    result = dict(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  target_job=job, fourier32=reference.tolist(), image_totals=values,
                  differences=comparisons, refined_chunk_pass=comparisons['20']['relative'] < 1e-3,
                  scope='A posteriori selected single chunk. Not full-domain image refinement or source/angular convergence.')
    write_json(out/'report.json', result)
    print(json.dumps(comparisons, indent=2), flush=True)


if __name__ == '__main__':
    main()
