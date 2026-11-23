"""Resumable masked matrix integration with complete-node probe checks."""
import argparse
import fcntl
import hashlib
import json
from multiprocessing import get_context
import os
from pathlib import Path
import shutil
import time

import mpmath as mp
from scripts import allfield_laguerre as lag

pilot = lag.pilot
sparsity = pilot.sparsity
ROOT = lag.ROOT
DIRECTORY = ROOT/'data/derived/allfield-integrated-matrix-v1'
MANIFEST = DIRECTORY/'manifest.json'
CHECKPOINT = DIRECTORY/'entries.jsonl'
BATCHES = DIRECTORY/'batches.jsonl'
OUTPUT = DIRECTORY/'checks.json'
CAP = 32*1024**2


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def design():
    return [{key: s[key] for key in ('case', 'angular', 't', 'weight')}
            for s in lag.tasks() if s['k'] == 0 and s['case'] != 'tail']


def tasks(layout):
    return [{'id': n, 'node': node, 'i': i, 'j': j} for n, (node, i, j) in enumerate(
        (node, i, j) for node in range(len(layout)) for i, j in sparsity.allowed_pairs())]


def sources():
    previous = json.loads(lag.OUTPUT.read_text())
    if not previous['checks']['pass']:
        raise ValueError('Prior integration checks failed')
    for name, expected in previous['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(previous['hashes']) | {str(lag.OUTPUT.relative_to(ROOT)),
        'scripts/allfield_integrated_matrix.py', 'docs/allfield_integrated_matrix_contract_20260924.md'}
    return {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}


def manifest():
    layout = design()
    todo = tasks(layout)
    return {'version': 1, 'hashes': sources(), 'design': layout, 'task_count': len(todo),
            'tasks_sha256': digest(todo), 'dps': 60, 'u': 20, 'pairs': [list(p) for p in sparsity.allowed_pairs()]}


def read_rows(path, todo):
    if not path.exists():
        return []
    data = path.read_bytes()
    if data and not data.endswith(b'\n'):
        raise ValueError('Truncated checkpoint; preserve and investigate')
    rows, seen = [], set()
    for line in data.splitlines():
        record = json.loads(line)
        row = record['row']
        if digest(row) != record['sha256']:
            raise ValueError('Checkpoint checksum mismatch')
        spec = row['spec']
        idx = spec['id']
        if type(idx) is not int or not 0 <= idx < len(todo) or spec != todo[idx]:
            raise ValueError('Checkpoint task mismatch')
        if idx in seen:
            raise ValueError('Duplicate checkpoint task')
        if len(row['value']) != 2 or not all(isinstance(v, str) and mp.isfinite(mp.mpf(v)) for v in row['value']):
            raise ValueError('Nonfinite or malformed checkpoint value')
        if not mp.isfinite(row['seconds']) or row['seconds'] < 0:
            raise ValueError('Invalid task timing')
        rows.append(row)
        seen.add(idx)
    return rows


def append(stream, value):
    stream.write(json.dumps(value, allow_nan=False)+'\n')
    stream.flush()
    os.fsync(stream.fileno())


def task(job):
    spec, node = job
    started = time.monotonic()
    with mp.workdps(60):
        theta = mp.acos(0 if node['angular'] == 0 else mp.sqrt(mp.mpf(3)/5))
        proper = mp.mpf(node['t'])
        i, j = spec['i'], spec['j']
        def evaluate(a, b=0):
            v = [mp.mpf(0)]*33
            v[i] += a
            v[j] += b
            jet = pilot.prepared(pilot.coupled.quotient.lift(v), theta)
            kernel = pilot.six.matrix.projected_kernel(jet['F'], jet['D'], jet['H'], jet['R'], proper, 20)
            return jet['sqrtg']*kernel/(mp.sin(theta)*proper**3)
        value = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-started}


def node_matrices(rows, layout, complete=False):
    expected = tasks(layout)
    seen = set()
    groups = {}
    for row in rows:
        s = row['spec']
        idx = s['id']
        if type(idx) is not int or not 0 <= idx < len(expected) or s != expected[idx] or idx in seen:
            raise ValueError('Matrix task coverage mismatch')
        seen.add(idx)
        groups.setdefault(s['node'], []).append(row)
    if complete and len(seen) != len(expected):
        raise ValueError('Incomplete matrix coverage')
    result = {}
    for node, group in groups.items():
        if len(group) != len(sparsity.allowed_pairs()):
            continue
        matrix = mp.matrix(33)
        for row in group:
            s = row['spec']
            matrix[s['i'], s['j']] = matrix[s['j'], s['i']] = mp.mpc(*row['value'])
        result[node] = matrix
    return result


def contraction(matrix, k):
    direction = pilot.coupled.quotient.coordinates(pilot.coupled.probe(k))
    return sum(direction[i]*matrix[i, j]*direction[j] for i in range(33) for j in range(33))


def node_checks(rows, layout, previous):
    with mp.workdps(60):
        lookup = {(r['spec']['case'], r['spec']['t'], r['spec']['angular'], r['spec']['k']): mp.mpc(*r['value'])
                  for r in previous['rows']}
        checks = []
        for idx, matrix in sorted(node_matrices(rows, layout).items()):
            node = layout[idx]
            errors = []
            for k in range(3):
                ref = lookup[node['case'], node['t'], node['angular'], k]
                if abs(ref) < mp.mpf('1e-50'):
                    raise ValueError('Unresolved node reference')
                errors.append(abs(contraction(matrix, k)-ref)/abs(ref))
            checks.append({'node': idx, 'errors': [str(e) for e in errors], 'pass': max(errors) < mp.mpf('1e-25')})
        return checks


def assemble(rows, layout):
    nodes = node_matrices(rows, layout, complete=True)
    result = {case: mp.matrix(33) for case in ('coarse', 'fine')}
    for idx, node in enumerate(layout):
        weight = 2*mp.pi*mp.mpf((8, 10)[node['angular']])/9*mp.mpf(node['weight'])
        result[node['case']] += weight*nodes[idx]
    return result


def summarize(rows, layout, previous):
    with mp.workdps(60):
        matrices = assemble(rows, layout)
        coarse, fine = matrices['coarse'], matrices['fine']
        norm = mp.sqrt(sum(abs(v)**2 for v in fine))
        if norm < mp.mpf('1e-50'):
            raise ValueError('Unresolved matrix norm')
        difference = fine-coarse
        errors = {'frobenius': mp.sqrt(sum(abs(v)**2 for v in difference))/norm,
                  'maximum_entry': max(abs(v) for v in difference)/norm,
                  'imaginary': mp.sqrt(sum(abs(v.imag)**2 for v in fine))/norm}
        probe_errors = []
        for k in range(3):
            for case in ('coarse', 'fine'):
                ref = mp.mpc(*previous['checks']['probes'][k]['integrals'][case])
                if abs(ref) < mp.mpf('1e-50'):
                    raise ValueError('Unresolved integrated probe')
                probe_errors.append(abs(contraction(matrices[case], k)-ref)/abs(ref))
        checks = node_checks(rows, layout, previous)
        encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
        return {'matrices': {case: [[encode(m[i, j]) for j in range(33)] for i in range(33)] for case, m in matrices.items()},
                'entry_absolute_differences': [[mp.nstr(abs(difference[i, j]), 50) for j in range(33)] for i in range(33)],
                'errors': {key: str(v) for key, v in errors.items()}, 'probe_errors': [str(e) for e in probe_errors],
                'node_checks': checks,
                'pass': errors['frobenius'] < mp.mpf('1e-6') and errors['maximum_entry'] < mp.mpf('1e-6')
                        and errors['imaginary'] < mp.mpf('1e-30') and max(probe_errors) < mp.mpf('1e-25')
                        and all(c['pass'] for c in checks)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-tasks', type=int, default=256)
    parser.add_argument('--max-seconds', type=float, default=600)
    args = parser.parse_args()
    if args.max_tasks < 1 or not 0 < args.max_seconds < float('inf'):
        raise ValueError('Positive finite batch budgets required')
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with (DIRECTORY/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if OUTPUT.exists():
            raise FileExistsError('Final result already exists; preserve it')
        if shutil.disk_usage(ROOT).free-CAP < 100*1024**3:
            raise RuntimeError('100GiB reserve violated')
        pinned = manifest()
        if MANIFEST.exists():
            if json.loads(MANIFEST.read_text()) != pinned:
                raise ValueError('Resume manifest mismatch')
        else:
            if CHECKPOINT.exists() or BATCHES.exists():
                raise ValueError('Checkpoint exists without manifest')
            with MANIFEST.open('x') as stream:
                append(stream, pinned)
        todo = tasks(pinned['design'])
        rows = read_rows(CHECKPOINT, todo)
        before = CHECKPOINT.read_bytes() if CHECKPOINT.exists() else b''
        seen = {r['spec']['id'] for r in rows}
        pending = [s for s in todo if s['id'] not in seen][:args.max_tasks]
        started, new_ids = time.monotonic(), []
        workers = min(32, len(pending))
        if pending:
            with CHECKPOINT.open('a') as stream, get_context('spawn').Pool(workers) as pool:
                for offset in range(0, len(pending), 32):
                    if time.monotonic()-started >= args.max_seconds:
                        break
                    jobs = [(s, pinned['design'][s['node']]) for s in pending[offset:offset+32]]
                    for row in pool.imap_unordered(task, jobs):
                        append(stream, {'row': row, 'sha256': digest(row)})
                        rows.append(row)
                        new_ids.append(row['spec']['id'])
                    if sum(p.stat().st_size for p in DIRECTORY.iterdir() if p.is_file()) > CAP:
                        raise RuntimeError('Output cap exceeded; checkpoint preserved')
                    print(f'Completed {len(rows)}/{len(todo)}; batch {len(new_ids)} in {time.monotonic()-started:.1f}s', flush=True)
        after = CHECKPOINT.read_bytes()
        if after[:len(before)] != before or sources() != pinned['hashes']:
            raise ValueError('Checkpoint prefix or sources changed during execution')
        rows = read_rows(CHECKPOINT, todo)
        previous = json.loads(lag.OUTPUT.read_text())
        checks = node_checks(rows, pinned['design'], previous)
        batch = {'completed_before': len(seen), 'completed_after': len(rows), 'new_ids': sorted(new_ids),
                 'max_tasks': args.max_tasks, 'max_seconds': args.max_seconds, 'workers': workers,
                 'seconds': time.monotonic()-started, 'prefix_bytes': len(before),
                 'prefix_sha256': hashlib.sha256(before).hexdigest(), 'checkpoint_sha256': hashlib.sha256(after).hexdigest(),
                 'node_checks': checks, 'complete': len(rows) == len(todo)}
        with BATCHES.open('a') as stream:
            append(stream, batch)
        if len(rows) == len(todo):
            result = {'manifest_sha256': hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
                      'checkpoint_sha256': batch['checkpoint_sha256'],
                      'checks': summarize(rows, pinned['design'], previous)}
            encoded = json.dumps(result, indent=2)+'\n'
            if len(encoded.encode())+sum(p.stat().st_size for p in DIRECTORY.iterdir() if p.is_file()) > CAP:
                raise RuntimeError('Final output cap exceeded; checkpoint preserved')
            with OUTPUT.open('x') as stream:
                stream.write(encoded)
        print(json.dumps({key: batch[key] for key in ('completed_before', 'completed_after', 'workers', 'seconds', 'node_checks', 'complete')}, indent=2))
        if any(not c['pass'] for c in checks):
            raise RuntimeError('Completed node check failed; preserve batch and investigate')


if __name__ == '__main__':
    main()
