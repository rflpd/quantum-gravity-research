"""Qualify shared projection at the remaining proper-time range."""
import hashlib
import json
import shutil
import time

from scripts import allfield_vector_batch as vector

matrix = vector.matrix
ROOT = matrix.ROOT
OUTPUT = ROOT/'data/derived/allfield-vector-range-v1/checks.json'


def groups(layout, reference):
    slots = matrix.pilot.coupled.quotient.SURVIVORS
    h = slots.index(('h0', 0, 0))
    p = slots.index(('p0', 0, 1))
    todo = matrix.tasks(layout)
    result = []
    for i, j, angular in ((p, p, 0), (min(h, p), max(h, p), 1)):
        group = [s for s in todo if (s['i'], s['j']) == (i, j)
                 and layout[s['node']]['angular'] == angular and s['id'] not in reference]
        if len(group) != 22:
            raise ValueError('Expected22 missing nodes per group')
        result.append(group)
    return result


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free < 100*1024**3 + 1024**2:
        raise RuntimeError('Reserve violated')
    pinned, closed, reference, prefix_bytes = vector.baseline()
    layout = pinned['design']
    planned = groups(layout, reference)
    names = set(pinned['hashes']) | {
        'scripts/allfield_vector_batch.py', 'scripts/allfield_vector_range.py',
        'docs/allfield_vector_range_contract_20260924.md',
        str(matrix.MANIFEST.relative_to(ROOT)), str(matrix.CHECKPOINT.relative_to(ROOT)),
        str(matrix.BATCHES.relative_to(ROOT)), str(vector.OUTPUT.relative_to(ROOT))}
    def hashes():
        return {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)}
    before = hashes()
    results, references, comparisons = [], [], []
    started = time.monotonic()
    for group in planned:
        if time.monotonic()-started >= 600:
            break
        result = vector.vector_task(group, layout)
        selected = [group[0], next(s for s in group if layout[s['node']]['case'] == 'fine'), group[-1]]
        refs = [matrix.task((s, layout[s['node']])) for s in selected]
        lookup = {r['spec']['id']: r for r in result['rows']}
        comparison = vector.summarize(
            [{'rows': [lookup[s['id']] for s in selected]}],
            {r['spec']['id']: r for r in refs}, [selected])
        comparison['projection_count_pass'] = result['projection_calls'] == (3 if group[0]['i'] == group[0]['j'] else 4)
        results.append(result)
        references.append(refs)
        comparisons.append(comparison)
        print(f'Completed {len(results)}/2 groups in {time.monotonic()-started:.1f}s', flush=True)
    unchanged = hashes() == before
    complete = len(results) == len(planned)
    receipt = {'scope': 'Long-vector reuse qualification only', 'hashes': before,
               'prefix_records': closed['completed_after'], 'prefix_bytes': prefix_bytes,
               'groups': planned, 'results': results, 'references': references,
               'comparisons': comparisons, 'sources_unchanged': unchanged,
               'complete': complete, 'pass': complete and unchanged and all(
                   c['pass'] and c['projection_count_pass'] for c in comparisons),
               'seconds': time.monotonic()-started}
    encoded = json.dumps(receipt, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('Output cap exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({k: receipt[k] for k in ('complete', 'pass', 'seconds')}))


if __name__ == '__main__':
    main()
