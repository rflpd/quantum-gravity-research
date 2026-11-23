"""Resumable u32 fine matrix with imported pilot groups and history checks."""
import argparse
import fcntl
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_u_probes as probes

qualified = probes.qualification
grouped, matrix = probes.grouped, probes.matrix
blocks = qualified.blocks
ROOT = probes.ROOT
DIRECTORY = ROOT/'data/derived/allfield-u-matrix-v1'
CAP = 32*1024**2


def groups(layout):
    coarse = [{'spec': s} for s in matrix.tasks(layout) if layout[s['node']]['case'] != 'fine']
    return grouped.groups(layout, coarse)


def validate(result, group, pinned):
    if type(result['id']) is not int or result['id'] != group['id']:
        raise ValueError('Invalid group identity')
    job = {'id': group['id'], 'group': group, 'u_order': 32}
    qualified.validate(dict(result, job=job), job)
    idx = str(group['id'])
    if idx in pinned['imports']:
        if matrix.digest(result) != pinned['imports'][idx]:
            raise ValueError('Imported group changed')
    elif result['origin'] != {'kind': 'computed'}:
        raise ValueError('Computed group origin mismatch')


def read_groups(directory, pinned):
    results, digests = {}, {}
    for path in sorted(directory.glob('group-*.json')):
        record = json.loads(path.read_text())
        result = record['result']
        idx = result['id']
        if type(idx) is not int or not 0 <= idx < len(pinned['groups']) or path.name != f'group-{idx:04d}.json':
            raise ValueError('Invalid group filename or ID')
        if matrix.digest(result) != record['sha256']:
            raise ValueError('Group checksum mismatch')
        validate(result, pinned['groups'][idx], pinned)
        results[idx] = result
        digests[str(idx)] = hashlib.sha256(path.read_bytes()).hexdigest()
    return results, digests


def history(directory, pinned, digests):
    previous = {}
    for path in sorted((directory/'batches').glob('*.json')):
        batch = json.loads(path.read_text())
        before, after = batch['prefix_digests'], batch['group_digests']
        new = list(map(str, batch['new_ids']))
        origins = list(map(str, batch['imported_ids']+batch['computed_ids']))
        if (len(before) != batch['groups_before'] or len(after) != batch['groups_after']
                or len(set(new)) != len(new) or len(set(origins)) != len(origins)
                or set(new) != set(origins) or set(new) & set(before)
                or set(after) != set(before) | set(new)):
            raise ValueError('Historical coverage mismatch')
        if any(before.get(k) != v for k, v in previous.items()) or any(after.get(k) != v for k, v in before.items()):
            raise ValueError('Historical prefix changed')
        if any(digests.get(k) != v for k, v in after.items()):
            raise ValueError('Previously committed group missing or changed')
        if any(str(k) not in pinned['imports'] for k in batch['imported_ids']) or any(str(k) in pinned['imports'] for k in batch['computed_ids']):
            raise ValueError('Historical origin mismatch')
        if batch['entries'] != sum(len(pinned['groups'][int(k)]['specs']) for k in after):
            raise ValueError('Historical entry count mismatch')
        if not batch['pass']:
            raise ValueError('Previous numerical gate failed')
        previous = after
    return sorted(set(digests)-set(previous))


def rows(results):
    return [row for idx in sorted(results) for row in results[idx]['rows']]


def node_checks(values, layout, references):
    with mp.workdps(60):
        checks = []
        for node, value in sorted(matrix.node_matrices(values, layout).items()):
            if layout[node]['case'] != 'fine':
                raise ValueError('Non-fine node in refined matrix')
            for k in range(6):
                checks.append({'node': node, 'k': k, **probes.comparison(
                    matrix.contraction(value, k), mp.mpc(*references[node, k]), '1e-25')})
        return checks


def assemble(values, layout):
    expected = [s for s in matrix.tasks(layout) if layout[s['node']]['case'] == 'fine']
    if sorted((r['spec'] for r in values), key=lambda s: s['id']) != expected:
        raise ValueError('Incomplete or duplicate fine matrix coverage')
    result = mp.matrix(33)
    for node, value in sorted(matrix.node_matrices(values, layout).items()):
        n = layout[node]
        result += 2*mp.pi*mp.mpf((8, 10)[n['angular']])/9*mp.mpf(n['weight'])*value
    return result


def summarize(values, layout, old_fine, references, integrals):
    with mp.workdps(60):
        fine = assemble(values, layout)
        norm = mp.sqrt(sum(abs(v)**2 for v in fine))
        if norm < mp.mpf('1e-50'):
            raise ValueError('Unresolved matrix norm')
        delta = fine-old_fine
        errors = {'frobenius': mp.sqrt(sum(abs(v)**2 for v in delta))/norm,
                  'maximum_entry': max(abs(v) for v in delta)/norm,
                  'imaginary': mp.sqrt(sum(abs(v.imag)**2 for v in fine))/norm}
        nodes = node_checks(values, layout, references)
        direct = [{'k': k, **probes.comparison(matrix.contraction(fine, k), mp.mpc(*integrals[k]), '1e-25')} for k in range(6)]
        block = blocks.summarize(old_fine, fine)
        encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
        passed = (errors['frobenius'] < mp.mpf('1e-6') and errors['maximum_entry'] < mp.mpf('1e-6')
                  and errors['imaginary'] < mp.mpf('1e-30') and all(c['pass'] for c in nodes+direct) and block['pass'])
        return {'matrix': [[encode(fine[i, j]) for j in range(33)] for i in range(33)],
                'errors': {k: str(v) for k, v in errors.items()}, 'node_checks': nodes,
                'integrated_checks': direct, 'block_checks': block, 'pass': bool(passed)}


def frozen():
    layout, old_nodes, old_fine, hashes = probes.baseline()
    receipt = json.loads(probes.OUTPUT.read_text())
    manifest_path = probes.DIRECTORY/'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    if (manifest['hashes'] != hashes or manifest['jobs'] != probes.jobs(layout)
            or receipt['manifest_sha256'] != hashlib.sha256(manifest_path.read_bytes()).hexdigest()):
        raise ValueError('Probe manifest mismatch')
    results = []
    for name, digest in receipt['job_digests'].items():
        path = probes.DIRECTORY/name
        record = json.loads(path.read_text())
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest or matrix.digest(record['result']) != record['sha256']:
            raise ValueError('Probe record changed')
        results.append(record['result'])
    if probes.summarize(results, layout, old_nodes, old_fine) != receipt['checks'] or not receipt['pass']:
        raise ValueError('Probe scientific replay failed')
    references = {(row['node'], r['spec']['k']): row['value'] for r in results if r['spec']['u_order'] == 32 for row in r['rows']}
    integrals = {r['k']: r['u32'] for r in receipt['checks']['integrals']}
    imported = {}
    for path in sorted(qualified.DIRECTORY.glob('job-*.json')):
        r = json.loads(path.read_text())['result']
        if r['u_order'] == 32:
            value = {k: r[k] for k in ('rows', 'projection_calls', 'u_order', 'seconds')}
            value.update(id=r['job']['group']['id'], origin={'kind': 'pilot', 'path': str(path.relative_to(ROOT)),
                         'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
            imported[value['id']] = value
    names = set(hashes) | {'scripts/allfield_u_matrix.py', 'docs/allfield_u_matrix_contract_20260924.md'}
    names.update(str(p.relative_to(ROOT)) for p in probes.DIRECTORY.iterdir() if p.is_file() and p.name != 'run.lock')
    pinned = {'version': 1, 'design': layout, 'groups': groups(layout), 'u_order': 32, 'dps': 60,
              'imports': {str(k): matrix.digest(v) for k, v in imported.items()},
              'hashes': {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)},
              'task_count': 7000}
    if len(pinned['groups']) != 350 or len(imported) != 12 or any(len(g['specs']) != 20 for g in pinned['groups']):
        raise ValueError('Unexpected refinement design')
    for idx, result in imported.items():
        validate(result, pinned['groups'][idx], pinned)
    return pinned, imported, old_fine, references, integrals


def task(job):
    group, layout = job
    return dict(qualified.vector_task(group['specs'], layout, 32), id=group['id'], origin={'kind': 'computed'})


def verify_sources(pinned):
    for name, digest in pinned['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Frozen source changed: {name}')


def run(directory, pinned, imported, old_fine, references, integrals, max_groups, max_seconds, workers=32):
    if max_groups < 1 or not 0 < max_seconds < float('inf') or not 1 <= workers <= 32:
        raise ValueError('Positive finite budgets and1..32 workers required')
    if pinned['groups'] != groups(pinned['design']):
        raise ValueError('Planned group coverage mismatch')
    if {str(k): matrix.digest(v) for k, v in imported.items()} != pinned['imports']:
        raise ValueError('Import inventory mismatch')
    directory.mkdir(parents=True, exist_ok=True)
    with (directory/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (directory/'checks.json').exists():
            raise FileExistsError('Final result exists; preserve')
        verify_sources(pinned)
        path = directory/'manifest.json'
        if path.exists():
            if json.loads(path.read_text()) != pinned:
                raise ValueError('Resume manifest mismatch')
        else:
            if list(directory.glob('group-*.json')) or list((directory/'batches').glob('*.json')):
                raise ValueError('Data without manifest')
            grouped.atomic(path, pinned)
        results, before = read_groups(directory, pinned)
        unjournaled = history(directory, pinned, before)
        imported_ids, computed_ids = [], []
        for idx, result in sorted(imported.items()):
            if idx not in results:
                validate(result, pinned['groups'][idx], pinned)
                grouped.atomic(directory/f'group-{idx:04d}.json', {'result': result, 'sha256': matrix.digest(result)})
                results[idx] = result
                imported_ids.append(idx)
        checks = node_checks(rows(results), pinned['design'], references)
        if any(not c['pass'] for c in checks):
            raise ValueError('Existing node check failed')
        pending = [g for g in pinned['groups'] if g['id'] not in results][:max_groups]
        count = min(workers, len(pending))
        started = time.monotonic()
        if pending:
            with get_context('spawn').Pool(count) as pool:
                for offset in range(0, len(pending), workers):
                    if time.monotonic()-started >= max_seconds:
                        break
                    for result in pool.imap_unordered(task, [(g, pinned['design']) for g in pending[offset:offset+workers]]):
                        idx = result['id']
                        validate(result, pinned['groups'][idx], pinned)
                        grouped.atomic(directory/f'group-{idx:04d}.json', {'result': result, 'sha256': matrix.digest(result)})
                        results[idx] = result
                        computed_ids.append(idx)
                    if sum(p.stat().st_size for p in directory.rglob('*') if p.is_file()) > CAP:
                        raise RuntimeError('Output cap exceeded')
                    print(f'Completed {len(results)}/{len(pinned["groups"])} groups; {len(rows(results))}/{pinned["task_count"]} entries in {time.monotonic()-started:.1f}s', flush=True)
        results, after = read_groups(directory, pinned)
        if any(after.get(k) != v for k, v in before.items()):
            raise ValueError('Committed prefix changed')
        verify_sources(pinned)
        history(directory, pinned, after)
        values = rows(results)
        checks = node_checks(values, pinned['design'], references)
        passed = all(c['pass'] for c in checks)
        batch = {'groups_before': len(before), 'groups_after': len(after), 'prefix_digests': before,
                 'group_digests': after, 'new_ids': sorted(imported_ids+computed_ids),
                 'imported_ids': imported_ids, 'computed_ids': sorted(computed_ids), 'entries': len(values),
                 'max_groups': max_groups, 'max_seconds': max_seconds, 'workers': count,
                 'seconds': time.monotonic()-started, 'node_checks': checks, 'pass': passed,
                 'complete': len(values) == pinned['task_count'], 'recovered_unjournaled_groups': unjournaled,
                 'pending_files': sorted(p.name for p in directory.glob('.pending-*'))}
        batches = directory/'batches'
        batches.mkdir(exist_ok=True)
        grouped.atomic(batches/f'{time.time_ns()}.json', batch)
        if batch['complete']:
            summary = summarize(values, pinned['design'], old_fine, references, integrals)
            grouped.atomic(directory/'checks.json', {'manifest_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                           'group_digests': after, 'checks': summary})
            passed = passed and summary['pass']
        if sum(p.stat().st_size for p in directory.rglob('*') if p.is_file()) > CAP:
            raise RuntimeError('Output cap exceeded; results retained')
        print(json.dumps({k: batch[k] for k in ('groups_before', 'groups_after', 'entries', 'seconds', 'pass', 'complete')}), flush=True)
        if not passed:
            raise RuntimeError('Numerical gate failed; preserve outputs')
        return batch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-groups', type=int, default=64)
    parser.add_argument('--max-seconds', type=float, default=600)
    args = parser.parse_args()
    if shutil.disk_usage(ROOT).free-CAP < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    pinned, imported, old_fine, references, integrals = frozen()
    run(DIRECTORY, pinned, imported, old_fine, references, integrals, args.max_groups, args.max_seconds)


if __name__ == '__main__':
    main()
