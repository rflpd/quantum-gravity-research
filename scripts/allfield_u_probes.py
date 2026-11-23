"""Direct unreduced probes for worldline refinement and held-out checks."""
import fcntl
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_u_pilot as qualification

grouped = qualification.grouped
matrix = qualification.matrix
ROOT = qualification.ROOT
DIRECTORY = ROOT/'data/derived/allfield-u-probes-v1'
OUTPUT = DIRECTORY/'checks.json'
CAP = 8*1024**2


def jobs(layout):
    return [{'id': n, 'k': k, 'angular': angular, 'u_order': order,
             'nodes': [i for i, node in enumerate(layout) if node['case'] == 'fine' and node['angular'] == angular]}
            for n, (k, angular, order) in enumerate(
                (k, angular, order) for k in range(6) for angular in (0, 1) for order in (20, 32))]


def task(job):
    spec, layout = job
    started = time.monotonic()
    with mp.workdps(60):
        theta = mp.acos(0 if spec['angular'] == 0 else mp.sqrt(mp.mpf(3)/5))
        direction = matrix.pilot.coupled.probe(spec['k'])
        times = [mp.mpf(layout[n]['t']) for n in spec['nodes']]
        calls = 0
        def evaluate(amplitude):
            nonlocal calls
            jet = matrix.pilot.prepared(matrix.pilot.coupled.scaled(direction, amplitude), theta)
            projected = dict(jet, sqrtg=mp.mpf(1))
            prepared = matrix.pilot.six.matrix.jets.coefficients(projected)
            calls += 1
            return mp.matrix([jet['sqrtg']*matrix.pilot.six.matrix.jets.renormalized_kernel(
                projected, prepared, t, spec['u_order'])[0]/(mp.sin(theta)*t**3) for t in times])
        values = mp.diff(evaluate, mp.mpf(0), 2)
        rows = [{'node': n, 'value': [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]}
                for n, v in zip(spec['nodes'], values)]
    return {'spec': spec, 'rows': rows, 'projection_calls': calls, 'seconds': time.monotonic()-started}


def validate(result, spec):
    if result['spec'] != spec or [r['node'] for r in result['rows']] != spec['nodes']:
        raise ValueError('Probe coverage mismatch')
    if result['projection_calls'] != 3 or not mp.isfinite(result['seconds']) or result['seconds'] < 0:
        raise ValueError('Probe evaluation metadata mismatch')
    for row in result['rows']:
        if len(row['value']) != 2 or not all(isinstance(v, str) and mp.isfinite(mp.mpf(v)) for v in row['value']):
            raise ValueError('Nonfinite probe value')


def comparison(value, ref, tolerance):
    if not mp.isfinite(value) or not mp.isfinite(ref):
        raise ValueError('Nonfinite comparison')
    error = abs(value-ref)
    resolved = abs(ref) > mp.mpf('1e-50')
    relative = error/abs(ref) if resolved else None
    return {'resolved': resolved, 'absolute_error': str(error),
            'relative_error': str(relative) if resolved else None,
            'pass': bool(relative < mp.mpf(tolerance) if resolved else error < mp.mpf('1e-50'))}


def summarize(results, layout, node_matrices, fine):
    planned = jobs(layout)
    values, seen = {}, set()
    with mp.workdps(60):
        for result in results:
            idx = result['spec']['id']
            if type(idx) is not int or not 0 <= idx < len(planned) or idx in seen:
                raise ValueError('Duplicate or invalid probe job')
            validate(result, planned[idx])
            seen.add(idx)
            spec = result['spec']
            for row in result['rows']:
                values[spec['k'], spec['u_order'], row['node']] = mp.mpc(*row['value'])
        complete = len(seen) == len(planned)
        node_checks, refinement = [], []
        totals = {(k, order): mp.mpc(0) for k in range(6) for order in (20, 32)}
        for (k, order, node), value in sorted(values.items()):
            n = layout[node]
            weight = 2*mp.pi*mp.mpf((8, 10)[n['angular']])/9*mp.mpf(n['weight'])
            totals[k, order] += weight*value
            if order == 20:
                node_checks.append({'k': k, 'node': node, **comparison(value, matrix.contraction(node_matrices[node], k), '1e-25')})
                if (k, 32, node) in values:
                    refinement.append({'k': k, 'node': node, **comparison(value, values[k, 32, node], '1e-6')})
        integrated = []
        if complete:
            for k in range(6):
                encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
                integrated.append({'k': k, 'u20': encode(totals[k, 20]), 'u32': encode(totals[k, 32]),
                                   'matrix_comparison': comparison(totals[k, 20], matrix.contraction(fine, k), '1e-25'),
                                   'refinement': comparison(totals[k, 20], totals[k, 32], '1e-6')})
        assembly_pass = complete and all(c['pass'] for c in node_checks) and all(r['matrix_comparison']['pass'] for r in integrated)
        refinement_pass = complete and all(c['pass'] for c in refinement) and all(r['refinement']['pass'] for r in integrated)
        return {'complete': complete, 'node_checks': node_checks, 'node_refinement': refinement,
                'integrals': integrated, 'assembly_pass': assembly_pass,
                'refinement_pass': refinement_pass, 'pass': assembly_pass and refinement_pass}


def baseline():
    layout, reference, hashes = qualification.baseline()
    receipt = json.loads(qualification.OUTPUT.read_text())
    manifest_path = qualification.DIRECTORY/'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    if hashlib.sha256(manifest_path.read_bytes()).hexdigest() != receipt['manifest_sha256']:
        raise ValueError('Qualification manifest mismatch')
    if manifest['hashes'] != hashes or manifest['jobs'] != qualification.jobs(layout):
        raise ValueError('Qualification source/design mismatch')
    results = []
    for name, digest in receipt['job_digests'].items():
        path = qualification.DIRECTORY/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Qualification job changed')
        record = json.loads(path.read_text())
        if matrix.digest(record['result']) != record['sha256']:
            raise ValueError('Qualification record mismatch')
        results.append(record['result'])
    if qualification.summarize(results, manifest['jobs'], reference) != receipt['checks'] or not receipt['checks']['evaluator_pass'] or not receipt['sources_unchanged']:
        raise ValueError('Evaluator qualification failed')
    names = set(hashes) | {'scripts/allfield_u_probes.py', 'docs/allfield_u_probes_contract_20260924.md'}
    names.update(str(p.relative_to(ROOT)) for p in qualification.DIRECTORY.iterdir() if p.is_file() and p.name != 'run.lock')
    pinned = {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)}
    with mp.workdps(60):
        nodes = matrix.node_matrices(list(reference.values()), layout, complete=True)
        fine = matrix.assemble(list(reference.values()), layout)['fine']
    return layout, nodes, fine, pinned


def main():
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (DIRECTORY/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path = DIRECTORY/'manifest.json'
        if path.exists() or OUTPUT.exists() or list(DIRECTORY.glob('job-*.json')):
            raise FileExistsError('Probe batch already started; preserve')
        if shutil.disk_usage(ROOT).free-CAP < 100*1024**3:
            raise RuntimeError('100GiB reserve violated')
        layout, nodes, fine, hashes = baseline()
        planned = jobs(layout)
        grouped.atomic(path, {'hashes': hashes, 'jobs': planned, 'design': layout, 'workers': 24})
        started, results = time.monotonic(), []
        with get_context('spawn').Pool(24) as pool:
            for result in pool.imap_unordered(task, [(spec, layout) for spec in planned]):
                idx = result['spec']['id']
                validate(result, planned[idx])
                grouped.atomic(DIRECTORY/f'job-{idx:02d}.json', {'result': result, 'sha256': matrix.digest(result)})
                results.append(result)
                print(f'Completed {len(results)}/24 probes in {time.monotonic()-started:.1f}s', flush=True)
        unchanged = all(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == digest for n, digest in hashes.items())
        checks = summarize(results, layout, nodes, fine)
        receipt = {'scope': 'Direct unreduced probes, not full matrix u refinement',
                   'manifest_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                   'job_digests': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DIRECTORY.glob('job-*.json'))},
                   'checks': checks, 'sources_unchanged': unchanged, 'seconds': time.monotonic()-started,
                   'pass': unchanged and checks['pass']}
        grouped.atomic(OUTPUT, receipt)
        if sum(p.stat().st_size for p in DIRECTORY.iterdir() if p.is_file()) > CAP:
            raise RuntimeError('Output cap exceeded; preserve results')
        print(json.dumps({k: receipt[k] for k in ('seconds', 'pass', 'sources_unchanged')}))


if __name__ == '__main__':
    main()
