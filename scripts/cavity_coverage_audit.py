"""Audit fixed MDEV window selection using only the archive validity mask."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/raw/cavity-source-pilot-v1/833000_s_874000_s_data_for_fig_2.txt'


def coverage(valid, m):
    valid = np.asarray(valid, dtype=bool)
    if valid.ndim != 1 or not isinstance(m, int) or m < 1:
        raise ValueError('Expected one-dimensional mask and positive integer m')
    width = 3*m-1
    edges = np.diff(np.r_[False, valid, False].astype(int))
    runs = [(int(a), int(b)) for a,b in
            zip(np.flatnonzero(edges == 1), np.flatnonzero(edges == -1))]
    eligible = [{'start_index': a, 'end_index_exclusive': b,
                 'samples': b-a, 'windows': b-a-width+1}
                for a,b in runs if b-a >= width]
    total = sum(r['windows'] for r in eligible)
    nominal = max(len(valid)-width+1, 0)
    used = sum(r['samples'] for r in eligible)
    return {'tau_s': m, 'window_samples': width, 'valid_runs_total': len(runs),
            'eligible_runs': eligible, 'complete_windows': total,
            'nominal_windows': nominal,
            'retained_window_fraction': total/nominal if nominal else None,
            'samples_in_eligible_runs': used,
            'fraction_of_valid_samples_covered': used/int(valid.sum()) if valid.any() else None,
            'largest_run_window_fraction': max((r['windows'] for r in eligible), default=0)/total
                                           if total else None}


def main():
    digest = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    if digest != '70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947':
        raise ValueError('Input changed')
    valid = np.loadtxt(INPUT) != 0
    rows = [coverage(valid, m) for m in (1,3,10,30,50,100,200,300,1000)]
    prior = json.loads((ROOT/'data/derived/cavity-stability-pilot-v1/checks.json').read_text())
    for row, old in zip(rows, prior['rows']):
        if (row['tau_s'], row['complete_windows']) != (old['tau_s'], old['complete_windows']):
            raise ValueError('Coverage differs from original estimator')
    result = {'input_sha256': digest, 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope': 'mask-only coverage; no noise stationarity or physical inference', 'rows': rows}
    out = ROOT/'data/derived/cavity-coverage-audit-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps([{**{k:v for k,v in r.items() if k != 'eligible_runs'},
                       'eligible_run_count':len(r['eligible_runs'])} for r in rows], indent=2))


if __name__ == '__main__':
    main()
