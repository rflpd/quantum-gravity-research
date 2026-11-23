"""Check whether global matrix norms hide smaller-block discrepancies."""
import hashlib
import json

import mpmath as mp
from scripts import allfield_grouped_matrix as grouped

ROOT = grouped.ROOT
OUTPUT = ROOT/'data/derived/allfield-matrix-blocks-v1/checks.json'


def sector(i, j):
    slots = grouped.matrix.pilot.coupled.quotient.SURVIVORS
    gauge = sum(slots[k][0] in ('p0', 'p1') for k in (i, j))
    return ('metric', 'mixed', 'electromagnetic')[gauge]


def summarize(coarse, fine):
    with mp.workdps(60):
        blocks = {}
        entries = []
        for name in ('metric', 'mixed', 'electromagnetic'):
            indices = [(i, j) for i in range(33) for j in range(33) if sector(i, j) == name]
            norm = mp.sqrt(sum(abs(fine[i, j])**2 for i, j in indices))
            difference = mp.sqrt(sum(abs(fine[i, j]-coarse[i, j])**2 for i, j in indices))
            maximum = max(abs(fine[i, j]-coarse[i, j]) for i, j in indices)
            relative = difference/norm if norm else None
            resolved_errors = []
            for i, j in grouped.matrix.sparsity.allowed_pairs():
                if sector(i, j) != name:
                    continue
                delta = abs(fine[i, j]-coarse[i, j])
                resolved = bool(abs(fine[i, j]) > mp.mpf('1e-12')*norm)
                error = delta/abs(fine[i, j]) if resolved else None
                if resolved:
                    resolved_errors.append(error)
                entries.append({'i': i, 'j': j, 'sector': name, 'resolved': resolved,
                                'absolute_difference': str(delta),
                                'relative_difference': str(error) if resolved else None})
            entry_maximum = max(resolved_errors, default=mp.mpf(0))
            blocks[name] = {'fine_norm': str(norm), 'difference_norm': str(difference),
                            'maximum_absolute_difference': str(maximum),
                            'relative_difference': str(relative) if relative is not None else None,
                            'zero_at_both_orders': bool(norm == 0 and difference == 0),
                            'resolved_entries': len(resolved_errors),
                            'maximum_resolved_relative_difference': str(entry_maximum) if resolved_errors else None,
                            'pass': bool((relative < mp.mpf('1e-6') if norm else difference == 0)
                                         and entry_maximum < mp.mpf('1e-6'))}
        return {'blocks': blocks, 'entries': entries, 'pass': all(b['pass'] for b in blocks.values())}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    source = grouped.DIRECTORY/'checks.json'
    receipt = json.loads(source.read_text())
    pinned, baseline = grouped.frozen()
    results, digests = grouped.read_groups(grouped.DIRECTORY, pinned['groups'])
    if digests != receipt['group_digests']:
        raise ValueError('Final group digests changed')
    rows = grouped.combined(baseline, results)
    replay = grouped.matrix.summarize(rows, pinned['design'], json.loads(grouped.matrix.lag.OUTPUT.read_text()))
    if replay != receipt['checks']:
        raise ValueError('Final scientific decision replay mismatch')
    with mp.workdps(60):
        matrices = {name: mp.matrix([[mp.mpc(*v) for v in row] for row in encoded])
                    for name, encoded in receipt['checks']['matrices'].items()}
        checks = summarize(matrices['coarse'], matrices['fine'])
    names = set(pinned['hashes']) | {str(source.relative_to(ROOT)),
        'scripts/allfield_matrix_blocks.py', 'docs/allfield_matrix_blocks_contract_20260924.md'}
    hashes = {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    grouped.atomic(OUTPUT, {'scope': 'Finite-order normalized Euclidean block diagnostics',
                           'hashes': hashes, 'prior_matrix_pass': receipt['checks']['pass'], 'checks': checks})
    print(json.dumps({'pass': checks['pass'], 'blocks': checks['blocks']}, indent=2))


if __name__ == '__main__':
    main()
