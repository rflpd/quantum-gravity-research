"""Qualify configurable worldline quadrature on full fine-node vectors."""
import fcntl
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_matrix_blocks as blocks
from scripts import allfield_grouped_history as history

grouped = blocks.grouped
matrix = grouped.matrix
ROOT = grouped.ROOT
DIRECTORY = ROOT/'data/derived/allfield-u-pilot-v1'
OUTPUT = DIRECTORY/'checks.json'
CAP = 8*1024**2


def vector_task(specs, layout, u_order):
    if type(u_order) is not int or u_order < 1:
        raise ValueError('Positive integer internal order required')
    expected = matrix.tasks(layout)
    ids = [s['id'] for s in specs]
    if not specs or len(ids) != len(set(ids)) or any(
            type(s['id']) is not int or not 0 <= s['id'] < len(expected) or s != expected[s['id']]
            for s in specs):
        raise ValueError('Invalid vector task coverage')
    if len({(s['i'], s['j'], layout[s['node']]['angular']) for s in specs}) != 1:
        raise ValueError('A group must share pair and angular node')
    started = time.monotonic()
    with mp.workdps(60):
        angular = layout[specs[0]['node']]['angular']
        theta = mp.acos(0 if angular == 0 else mp.sqrt(mp.mpf(3)/5))
        times = [mp.mpf(layout[s['node']]['t']) for s in specs]
        i, j = specs[0]['i'], specs[0]['j']
        calls = 0
        def evaluate(a, b=0):
            nonlocal calls
            v = [mp.mpf(0)]*33
            v[i] += a
            v[j] += b
            jet = matrix.pilot.prepared(matrix.pilot.coupled.quotient.lift(v), theta)
            projected = dict(jet, sqrtg=mp.mpf(1))
            prepared = matrix.pilot.six.matrix.jets.coefficients(projected)
            calls += 1
            return mp.matrix([jet['sqrtg']*matrix.pilot.six.matrix.jets.renormalized_kernel(
                projected, prepared, t, u_order)[0]/(mp.sin(theta)*t**3) for t in times])
        values = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(
            evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        rows = [{'spec': s, 'value': [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]}
                for s, v in zip(specs, values)]
    return {'rows': rows, 'projection_calls': calls, 'u_order': u_order, 'seconds': time.monotonic()-started}


def groups(layout):
    slots = matrix.pilot.coupled.quotient.SURVIVORS
    names = [(('h0', 0, 0), ('h0', 0, 0)),
             (('p0', 0, 1), ('p0', 0, 1)),
             (('h0', 0, 0), ('p0', 0, 1)),
             (('h1', 0, 0), ('h1', 2, 0)),
             (('h1', 1, 0), ('h1', 1, 0)),
             (('p0', 0, 2), ('p0', 0, 2))]
    wanted = {tuple(sorted((slots.index(a), slots.index(b)))) for a, b in names}
    coarse = [{'spec': s} for s in matrix.tasks(layout) if layout[s['node']]['case'] == 'coarse']
    return [g for g in grouped.groups(layout, coarse)
            if (g['specs'][0]['i'], g['specs'][0]['j']) in wanted]


def jobs(layout):
    return [{'id': n, 'group': g, 'u_order': u} for n, (g, u) in enumerate(
        (g, u) for g in groups(layout) for u in (20, 32))]


def task(job):
    specification, layout = job
    return dict(vector_task(specification['group']['specs'], layout, specification['u_order']), job=specification)


def validate(result, specification):
    if result['job'] != specification or result['u_order'] != specification['u_order']:
        raise ValueError('Job or internal order mismatch')
    if [r['spec'] for r in result['rows']] != specification['group']['specs']:
        raise ValueError('Result coverage mismatch')
    spec = specification['group']['specs'][0]
    if result['projection_calls'] != (3 if spec['i'] == spec['j'] else 4):
        raise ValueError('Projection count mismatch')
    if not mp.isfinite(result['seconds']) or result['seconds'] < 0:
        raise ValueError('Invalid group timing')
    for row in result['rows']:
        if len(row['value']) != 2 or not all(isinstance(v, str) and mp.isfinite(mp.mpf(v)) for v in row['value']):
            raise ValueError('Nonfinite result')


def compare(rows, reference, tolerance):
    with mp.workdps(60):
        checks = []
        for row in rows:
            ref = reference[row['spec']['id']]
            if row['spec'] != ref['spec']:
                raise ValueError('Reference task mismatch')
            value, old = mp.mpc(*row['value']), mp.mpc(*ref['value'])
            if not mp.isfinite(value) or not mp.isfinite(old):
                raise ValueError('Nonfinite comparison')
            error = abs(value-old)
            resolved = abs(old) > mp.mpf('1e-50')
            relative = error/abs(old) if resolved else None
            checks.append({'id': row['spec']['id'], 'resolved': resolved, 'absolute_error': str(error),
                           'relative_error': str(relative) if resolved else None,
                           'pass': bool(relative < mp.mpf(tolerance) if resolved else error < mp.mpf('1e-50'))})
        return checks


def summarize(results, planned, reference):
    lookup = {}
    for result in results:
        idx = result['job']['id']
        if type(idx) is not int or not 0 <= idx < len(planned) or idx in lookup:
            raise ValueError('Duplicate or invalid job')
        validate(result, planned[idx])
        lookup[idx] = result
    complete = len(lookup) == len(planned)
    low = [r for idx in sorted(lookup) if lookup[idx]['u_order'] == 20 for r in lookup[idx]['rows']]
    high = {r['spec']['id']: r for result in results if result['u_order'] == 32 for r in result['rows']}
    equivalence = compare(low, reference, '1e-40')
    refinement = compare([r for r in low if r['spec']['id'] in high], high, '1e-6')
    evaluator_pass = complete and all(c['pass'] for c in equivalence)
    refinement_pass = complete and all(c['pass'] for c in refinement)
    return {'complete': complete, 'equivalence': equivalence, 'refinement': refinement,
            'evaluator_pass': evaluator_pass, 'pilot_refinement_pass': refinement_pass,
            'pass': evaluator_pass and refinement_pass}


def baseline():
    pinned, base = grouped.frozen()
    history_result = history.audit(grouped.DIRECTORY)
    historical = json.loads(history.OUTPUT.read_text())
    if history_result != historical['audit'] or history_result['unjournaled_groups']:
        raise ValueError('Closed history mismatch')
    results, digests = grouped.read_groups(grouped.DIRECTORY, pinned['groups'])
    rows = grouped.combined(base, results)
    final = json.loads((grouped.DIRECTORY/'checks.json').read_text())
    if final['group_digests'] != digests or not final['scalar_checks_pass']:
        raise ValueError('Final groups mismatch')
    if final['manifest_sha256'] != hashlib.sha256((grouped.DIRECTORY/'manifest.json').read_bytes()).hexdigest():
        raise ValueError('Final manifest mismatch')
    if final['baseline_sha256'] != hashlib.sha256((grouped.DIRECTORY/'baseline.json').read_bytes()).hexdigest():
        raise ValueError('Final baseline mismatch')
    replay = matrix.summarize(rows, pinned['design'], json.loads(matrix.lag.OUTPUT.read_text()))
    if replay != final['checks'] or not replay['pass']:
        raise ValueError('Final scientific replay failed')
    names = set(pinned['hashes']) | {
        'scripts/allfield_u_pilot.py', 'docs/allfield_u_pilot_contract_20260924.md',
        'scripts/allfield_grouped_history.py', str(history.OUTPUT.relative_to(ROOT))}
    for p in grouped.DIRECTORY.rglob('*'):
        if p.is_file() and p.name != 'run.lock':
            names.add(str(p.relative_to(ROOT)))
    prior_blocks = json.loads(blocks.OUTPUT.read_text())
    if not prior_blocks['checks']['pass']:
        raise ValueError('Prior block audit failed')
    for name, expected in prior_blocks['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Block source changed: {name}')
    names.update(prior_blocks['hashes'])
    names.add(str(blocks.OUTPUT.relative_to(ROOT)))
    hashes = {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)}
    if historical['runner_sha256'] != hashes['scripts/allfield_grouped_history.py']:
        raise ValueError('History implementation changed')
    return pinned['design'], {r['spec']['id']: r for r in rows}, hashes


def main():
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (DIRECTORY/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest_path = DIRECTORY/'manifest.json'
        if manifest_path.exists() or OUTPUT.exists() or list(DIRECTORY.glob('job-*.json')):
            raise FileExistsError('Pilot already started; preserve and investigate')
        if shutil.disk_usage(ROOT).free-CAP < 100*1024**3:
            raise RuntimeError('100GiB reserve violated')
        layout, reference, hashes = baseline()
        planned = jobs(layout)
        if len(planned) != 24 or any(len(j['group']['specs']) != 20 for j in planned):
            raise ValueError('Unexpected pilot design')
        grouped.atomic(manifest_path, {'hashes': hashes, 'jobs': planned, 'design': layout, 'workers': 24})
        started, results = time.monotonic(), []
        with get_context('spawn').Pool(24) as pool:
            for result in pool.imap_unordered(task, [(s, layout) for s in planned]):
                idx = result['job']['id']
                validate(result, planned[idx])
                grouped.atomic(DIRECTORY/f'job-{idx:02d}.json', {'result': result, 'sha256': matrix.digest(result)})
                results.append(result)
                print(f'Completed {len(results)}/24 jobs in {time.monotonic()-started:.1f}s', flush=True)
        unchanged = all(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == digest for n, digest in hashes.items())
        checks = summarize(results, planned, reference)
        receipt = {'scope': 'Internal-order evaluator qualification and selected refinement only',
                   'manifest_sha256': hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
                   'job_digests': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DIRECTORY.glob('job-*.json'))},
                   'checks': checks, 'sources_unchanged': unchanged, 'seconds': time.monotonic()-started,
                   'pass': checks['pass'] and unchanged}
        grouped.atomic(OUTPUT, receipt)
        if sum(p.stat().st_size for p in DIRECTORY.iterdir() if p.is_file()) > CAP:
            raise RuntimeError('Output cap exceeded; preserve results')
        print(json.dumps({'pass': receipt['pass'], 'seconds': receipt['seconds'],
                          'evaluator_pass': checks['evaluator_pass'], 'pilot_refinement_pass': checks['pilot_refinement_pass']}))


if __name__ == '__main__':
    main()
