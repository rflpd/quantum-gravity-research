"""Immutable, resumable proper-time groups for the original masked matrix."""
import argparse
import fcntl
import hashlib
import json
from multiprocessing import get_context
import os
from pathlib import Path
import shutil
import tempfile
import time

import mpmath as mp
from scripts import allfield_vector_range as qualification

vector = qualification.vector
matrix = vector.matrix
ROOT = matrix.ROOT
DIRECTORY = ROOT/'data/derived/allfield-grouped-matrix-v1'
CAP = 32*1024**2


def atomic(path, payload):
    encoded = (json.dumps(payload, allow_nan=False, sort_keys=True)+'\n').encode()
    fd, temporary = tempfile.mkstemp(prefix='.pending-', dir=path.parent)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(encoded)
        stream.flush()
        os.fsync(stream.fileno())
    # Hard-link publication fails rather than overwriting an existing result.
    os.link(temporary, path)
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
        os.unlink(temporary)
        os.fsync(directory)
    finally:
        os.close(directory)


def groups(layout, baseline):
    seen = {r['spec']['id'] for r in baseline}
    selected = {}
    for spec in matrix.tasks(layout):
        if spec['id'] not in seen:
            key = (spec['i'], spec['j'], layout[spec['node']]['angular'])
            selected.setdefault(key, []).append(spec)
    return [{'id': n, 'specs': selected[key]} for n, key in enumerate(sorted(selected))]


def validate_result(result, group):
    if result['id'] != group['id'] or [r['spec'] for r in result['rows']] != group['specs']:
        raise ValueError('Group coverage mismatch')
    for row in result['rows']:
        if len(row['value']) != 2 or not all(isinstance(v, str) and mp.isfinite(mp.mpf(v)) for v in row['value']):
            raise ValueError('Nonfinite group value')
    if not mp.isfinite(result['seconds']) or result['seconds'] < 0:
        raise ValueError('Invalid group timing')
    spec = group['specs'][0]
    if result['projection_calls'] != (3 if spec['i'] == spec['j'] else 4):
        raise ValueError('Projection count mismatch')
    if group['id'] % 50 == 0:
        ref = result['scalar_reference']
        if ref['spec'] != group['specs'][-1]:
            raise ValueError('Scalar reference coverage mismatch')
        if not mp.isfinite(ref['seconds']) or ref['seconds'] < 0:
            raise ValueError('Invalid reference timing')
        if len(ref['value']) != 2 or not all(isinstance(v, str) and mp.isfinite(mp.mpf(v)) for v in ref['value']):
            raise ValueError('Nonfinite scalar reference')
        replay = vector.summarize([{'rows': [result['rows'][-1]]}], {ref['spec']['id']: ref}, [[ref['spec']]])
        if replay != result['comparison']:
            raise ValueError('Scalar decision mismatch')
        return replay['pass']
    if 'scalar_reference' in result or 'comparison' in result:
        raise ValueError('Unexpected scalar reference')
    return True


def task(job):
    group, layout = job
    result = dict(vector.vector_task(group['specs'], layout), id=group['id'])
    if group['id'] % 50 == 0:
        spec = group['specs'][-1]
        ref = matrix.task((spec, layout[spec['node']]))
        result['scalar_reference'] = ref
        result['comparison'] = vector.summarize([{'rows': [result['rows'][-1]]}],
                                               {spec['id']: ref}, [[spec]])
    validate_result(result, group)
    return result


def frozen():
    pinned, closed, reference, _ = vector.baseline()
    baseline = matrix.read_rows(matrix.CHECKPOINT, matrix.tasks(pinned['design']))
    if len(baseline) != closed['completed_after'] or len(baseline) != 3500:
        raise ValueError('Expected closed3500-entry original baseline')
    names = set(pinned['hashes']) | {
        str(matrix.MANIFEST.relative_to(ROOT)), str(matrix.CHECKPOINT.relative_to(ROOT)),
        str(matrix.BATCHES.relative_to(ROOT)), 'scripts/allfield_grouped_matrix.py',
        'docs/allfield_grouped_matrix_contract_20260924.md'}
    for path in (vector.OUTPUT, qualification.OUTPUT):
        receipt = json.loads(path.read_text())
        if not (receipt['checks']['pass'] if path == vector.OUTPUT else receipt['pass']):
            raise ValueError('Reuse qualification failed')
        for name, expected in receipt['hashes'].items():
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'Qualification source changed: {name}')
        names.update(receipt['hashes'])
        names.add(str(path.relative_to(ROOT)))
    hashes = {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)}
    planned = groups(pinned['design'], baseline)
    if len(planned) != 350 or any(len(g['specs']) != 22 for g in planned):
        raise ValueError('Unexpected group design')
    current = {'version': 1, 'hashes': hashes, 'design': pinned['design'],
               'groups': planned, 'baseline_sha256': matrix.digest(baseline),
               'baseline_count': len(baseline), 'task_count': pinned['task_count'],
               'dps': 60, 'u': 20, 'scalar_reference_stride': 50}
    return current, baseline


def read_groups(directory, planned):
    results, digests = {}, {}
    for path in sorted(directory.glob('group-*.json')):
        record = json.loads(path.read_text())
        result = record['result']
        idx = result['id']
        if type(idx) is not int or not 0 <= idx < len(planned) or path.name != f'group-{idx:04d}.json':
            raise ValueError('Invalid group identity')
        if matrix.digest(result) != record['sha256']:
            raise ValueError('Group checksum mismatch')
        validate_result(result, planned[idx])
        results[idx] = result
        digests[str(idx)] = hashlib.sha256(path.read_bytes()).hexdigest()
    return results, digests


def combined(baseline, results):
    return baseline + [row for idx in sorted(results) for row in results[idx]['rows']]


def run(directory, pinned, baseline, max_groups, max_seconds, workers=32):
    if max_groups < 1 or not 0 < max_seconds < float('inf') or not 1 <= workers <= 32:
        raise ValueError('Invalid execution budget')
    if pinned['groups'] != groups(pinned['design'], baseline):
        raise ValueError('Planned group coverage mismatch')
    directory.mkdir(parents=True, exist_ok=True)
    with (directory/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (directory/'checks.json').exists():
            raise FileExistsError('Final result already exists')
        manifest_path = directory/'manifest.json'
        if manifest_path.exists():
            if json.loads(manifest_path.read_text()) != pinned:
                raise ValueError('Resume manifest mismatch')
        else:
            if list(directory.glob('group-*.json')) or (directory/'baseline.json').exists():
                raise ValueError('Data without manifest')
            atomic(manifest_path, pinned)
        if matrix.digest(baseline) != pinned['baseline_sha256'] or len(baseline) != pinned['baseline_count']:
            raise ValueError('Baseline mismatch')
        baseline_path = directory/'baseline.json'
        baseline_record = {'rows': baseline, 'sha256': matrix.digest(baseline)}
        if baseline_path.exists():
            if json.loads(baseline_path.read_text()) != baseline_record:
                raise ValueError('Imported baseline mismatch')
        else:
            atomic(baseline_path, baseline_record)
        for name, expected in pinned['hashes'].items():
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'Frozen source changed: {name}')
        planned = pinned['groups']
        results, before = read_groups(directory, planned)
        previous = json.loads(matrix.lag.OUTPUT.read_text())
        checks = matrix.node_checks(combined(baseline, results), pinned['design'], previous)
        if any(not c['pass'] for c in checks) or any(not validate_result(r, planned[i]) for i, r in results.items()):
            raise ValueError('Existing numerical gate failed')
        pending = [g for g in planned if g['id'] not in results][:max_groups]
        started, new_ids = time.monotonic(), []
        count = min(workers, len(pending))
        if pending:
            with get_context('spawn').Pool(count) as pool:
                for offset in range(0, len(pending), workers):
                    if time.monotonic()-started >= max_seconds:
                        break
                    jobs = [(g, pinned['design']) for g in pending[offset:offset+workers]]
                    for result in pool.imap_unordered(task, jobs):
                        idx = result['id']
                        validate_result(result, planned[idx])
                        atomic(directory/f'group-{idx:04d}.json', {'result': result, 'sha256': matrix.digest(result)})
                        results[idx] = result
                        new_ids.append(idx)
                    if any(not validate_result(results[g['id']], g) for g, _ in jobs):
                        break
                    if sum(p.stat().st_size for p in directory.rglob('*') if p.is_file()) > CAP:
                        raise RuntimeError('Output cap exceeded')
                    print(f'Completed {len(results)}/{len(planned)} groups; {len(combined(baseline, results))}/{pinned["task_count"]} entries in {time.monotonic()-started:.1f}s', flush=True)
        results, after = read_groups(directory, planned)
        if any(after.get(k) != v for k, v in before.items()):
            raise ValueError('Committed prefix changed')
        for name, expected in pinned['hashes'].items():
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'Frozen source changed during run: {name}')
        rows = combined(baseline, results)
        checks = matrix.node_checks(rows, pinned['design'], previous)
        gates = all(c['pass'] for c in checks) and all(validate_result(r, planned[i]) for i, r in results.items())
        batch = {'groups_before': len(before), 'groups_after': len(after), 'new_ids': sorted(new_ids),
                 'prefix_digests': before, 'group_digests': after, 'entries': len(rows),
                 'max_groups': max_groups, 'max_seconds': max_seconds, 'workers': count,
                 'seconds': time.monotonic()-started, 'node_checks': checks, 'pass': gates,
                 'complete': len(rows) == pinned['task_count'],
                 'uncommitted_files': sorted(p.name for p in directory.glob('.pending-*'))}
        batches = directory/'batches'
        batches.mkdir(exist_ok=True)
        atomic(batches/f'{time.time_ns()}.json', batch)
        if batch['complete']:
            final = {'manifest_sha256': hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
                     'baseline_sha256': hashlib.sha256(baseline_path.read_bytes()).hexdigest(),
                     'group_digests': after, 'scalar_checks_pass': gates,
                     'checks': matrix.summarize(rows, pinned['design'], previous)}
            atomic(directory/'checks.json', final)
            gates = gates and final['checks']['pass']
        if sum(p.stat().st_size for p in directory.rglob('*') if p.is_file()) > CAP:
            raise RuntimeError('Output cap exceeded; preserve results')
        print(json.dumps({k: batch[k] for k in ('groups_before', 'groups_after', 'entries', 'seconds', 'pass', 'complete')}), flush=True)
        if not gates:
            raise RuntimeError('Numerical gate failed; preserve results')
        return batch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-groups', type=int, default=64)
    parser.add_argument('--max-seconds', type=float, default=600)
    args = parser.parse_args()
    if args.max_groups < 1 or not 0 < args.max_seconds < float('inf'):
        raise ValueError('Positive finite budgets required')
    if shutil.disk_usage(ROOT).free-CAP < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    pinned, baseline = frozen()
    run(DIRECTORY, pinned, baseline, args.max_groups, args.max_seconds)


if __name__ == '__main__':
    main()
