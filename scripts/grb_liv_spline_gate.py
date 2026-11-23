"""Validate released lag tables and test polynomial-shift identifiability."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import UnivariateSpline


def main():
    root = Path('data/raw/grb-liv-inputs-v1')
    receipts = json.loads((root/'receipts.json').read_text())
    for row in receipts['files']:
        assert 'error' not in row
        assert hashlib.sha256((root/row['path']).read_bytes()).hexdigest() == row['sha256']
    with (root/'Data/lag_data/GRBPARAM.csv').open(newline='') as handle:
        rows = [row for row in csv.reader(handle) if row]
    assert rows[0][0] == 'GRB' and len(rows) == 4
    names = rows[0][1:]
    params = {row[0]: np.array(row[1:], dtype=float) for row in rows[1:]}
    paths = sorted((root/'Data/lag_data/lag_err_fermi_32grbs').glob('*.txt'))
    assert len(paths) == len(names) == 32 and set(names) == {p.stem for p in paths}
    results = []
    for path in paths:
        a = np.loadtxt(path)
        assert a.ndim == 2 and a.shape[1] == 4 and np.isfinite(a).all()
        x, dx, y, dy = a.T
        assert np.all(np.diff(x) > 0) and np.all(dx > 0) and np.all(dy > 0)
        fit = UnivariateSpline(x, y, w=1/dy)
        residual = y-fit(x)
        for n in (1, 2):
            # A 1-second polynomial shift has the same energy shape as LIV,
            # without assuming cosmology, a sign convention or a fitted scale.
            shift = (x/x.max())**n
            alternative = UnivariateSpline(x, y-shift, w=1/dy)
            changed_residual = y-(alternative(x)+shift)
            results.append(dict(burst=path.stem, rows=len(x), order=n,
                normalized_residual_change=float(np.max(np.abs(changed_residual-residual)/dy)),
                original_knots=fit.get_knots().tolist(),
                shifted_knots=alternative.get_knots().tolist()))
    report = dict(commit=receipts['commit'], verified_files=len(receipts['files']),
        bursts=len(paths), total_lag_rows=sum(np.loadtxt(p).shape[0] for p in paths),
        redshift_range=[float(params['redshift'].min()), float(params['redshift'].max())],
        max_normalized_residual_change=max(r['normalized_residual_change'] for r in results),
        controls=results,
        caveat='Polynomial-shift diagnostic only; not a physical fit, limit or complete paper audit')
    out = Path('data/derived/grb-liv-spline-gate-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k != 'controls'}, indent=2))


if __name__ == '__main__':
    main()
