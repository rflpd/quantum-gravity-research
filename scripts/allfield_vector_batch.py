"""Share tensor projection across proper-time nodes in vector derivatives."""
import hashlib
import json
import shutil
import time

import mpmath as mp
from scripts import allfield_integrated_matrix as matrix

ROOT = matrix.ROOT
OUTPUT = ROOT/'data/derived/allfield-vector-batch-v1/checks.json'


def groups(layout):
    slots = matrix.pilot.coupled.quotient.SURVIVORS
    names = [(('h0', 0, 0), ('h0', 0, 0)),
             (('p0', 0, 1), ('p0', 0, 1)),
             (('h0', 0, 0), ('p0', 0, 1)),
             (('h1', 0, 0), ('h1', 2, 0))]
    lookup = {(s['node'], s['i'], s['j']): s for s in matrix.tasks(layout)}
    result = []
    for left, right in names:
        i, j = sorted((slots.index(left), slots.index(right)))
        for angular in (0, 1):
            result.append([lookup[n+angular, i, j] for n in (0, 6, 12)])
    return result


def vector_task(specs, layout):
    started = time.monotonic()
    with mp.workdps(60):
        if not specs or len({(s['i'], s['j'], layout[s['node']]['angular']) for s in specs}) != 1:
            raise ValueError('A group must share pair and angular node')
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
                projected, prepared, t, 20)[0]/(mp.sin(theta)*t**3) for t in times])
        values = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(
            evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        rows = [{'spec': s, 'value': [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]}
                for s, v in zip(specs, values)]
    return {'rows': rows, 'projection_calls': calls, 'seconds': time.monotonic()-started}


def baseline():
    pinned = json.loads(matrix.MANIFEST.read_text())
    if pinned != matrix.manifest():
        raise ValueError('Original manifest mismatch')
    closed = json.loads(matrix.BATCHES.read_text().splitlines()[-1])
    if any(not check['pass'] for check in closed['node_checks']):
        raise ValueError('Prior closed-node check failed')
    with matrix.CHECKPOINT.open('rb') as stream:
        data = b''.join(next(stream) for _ in range(closed['completed_after']))
    if hashlib.sha256(data).hexdigest() != closed['checkpoint_sha256']:
        raise ValueError('Closed prefix mismatch')
    expected = matrix.tasks(pinned['design'])
    rows = {}
    for line in data.splitlines():
        record = json.loads(line)
        row = record['row']
        idx = row['spec']['id']
        if record['sha256'] != matrix.digest(row) or row['spec'] != expected[idx] or idx in rows:
            raise ValueError('Invalid baseline record')
        rows[idx] = row
    return pinned, closed, rows, len(data)


def summarize(results, reference, planned):
    with mp.workdps(60):
        checks = []
        for result in results:
            for row in result['rows']:
                old = reference[row['spec']['id']]
                if old['spec'] != row['spec']:
                    raise ValueError('Reference spec mismatch')
                value, ref = mp.mpc(*row['value']), mp.mpc(*old['value'])
                error = abs(value-ref)
                resolved = abs(ref) > mp.mpf('1e-50')
                checks.append({'id': row['spec']['id'], 'resolved': resolved,
                               'absolute_error': str(error),
                               'relative_error': str(error/abs(ref)) if resolved else None,
                               'pass': error/abs(ref) < mp.mpf('1e-40') if resolved else error < mp.mpf('1e-50')})
        actual = [row['spec'] for result in results for row in result['rows']]
        complete = actual == [s for group in planned for s in group]
        return {'entries': checks, 'complete': complete, 'pass': complete and all(c['pass'] for c in checks)}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    pinned, closed, reference, prefix_bytes = baseline()
    planned = groups(pinned['design'])
    if any(s['id'] not in reference for group in planned for s in group):
        raise ValueError('Required baseline entries unavailable')
    names = set(pinned['hashes']) | {str(matrix.MANIFEST.relative_to(ROOT)),
        'scripts/allfield_vector_batch.py', 'docs/allfield_vector_batch_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    results = []
    for specs in planned:
        if time.monotonic()-started >= 600:
            break
        results.append(vector_task(specs, pinned['design']))
        print(f'Completed {len(results)}/{len(planned)} vector groups in {time.monotonic()-started:.1f}s', flush=True)
    result = {'scope': 'Shared-projection equivalence pilot, not production grid modification',
              'hashes': hashes, 'prefix_bytes': prefix_bytes,
              'prefix_sha256': closed['checkpoint_sha256'], 'prefix_records': closed['completed_after'],
              'groups': planned, 'results': results, 'checks': summarize(results, reference, planned),
              'reference_seconds_sum': sum(reference[s['id']]['seconds'] for group in planned for s in group),
              'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB cap exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in ('checks', 'reference_seconds_sum', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
