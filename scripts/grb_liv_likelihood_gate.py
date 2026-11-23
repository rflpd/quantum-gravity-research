"""Decompose the pinned spline likelihood; no posterior or physical limit."""
import ast
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import UnivariateSpline


def reference_functions(source):
    names = {'flatuniverse', 'k_factor_function', 'fit_int_spline', 'LIV_lag', 'loglike'}
    parsed = ast.parse(source)
    nodes = [n for n in parsed.body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert {n.name for n in nodes} == names
    namespace = dict(np=np, quad=quad, UnivariateSpline=UnivariateSpline,
                     H0=67.36, OmegaM=0.315, OmegaLambda=0.685, sn=-1)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), '<reviewed-functions>', 'exec'), namespace)
    return namespace


def terms(residual, variance):
    return (-0.5*np.sum(residual**2/variance), -0.5*np.log(2*np.pi*variance).sum())


def main():
    root = Path('data/raw/grb-liv-inputs-v1')
    receipts = json.loads((root/'receipts.json').read_text())
    for row in receipts['files']:
        assert hashlib.sha256((root/row['path']).read_bytes()).hexdigest() == row['sha256']
    source = root/'Demos/single_burst_inference.py'
    reference = reference_functions(source.read_text())
    with (root/'Data/lag_data/GRBPARAM.csv').open() as handle:
        table = [r for r in csv.reader(handle) if r]
    rows = []
    for j, burst in enumerate(table[0][1:], 1):
        e0, z = float(table[1][j]), float(table[3][j])
        e, de, y, dy = np.loadtxt(root/f'Data/lag_data/lag_err_fermi_32grbs/{burst}.txt').T
        base = UnivariateSpline(e, y, w=1/dy)
        residual0 = y-base(e)
        loglike0 = sum(terms(residual0, dy**2))
        total0 = sum(terms(residual0, dy**2+(base.derivative()(e)*de)**2))
        for n, grid in ((1, (14., 16., 18., 20.)), (2, (6., 8., 10., 12.))):
            integral = quad(lambda zz: (1+zz)**n/np.sqrt(.315*(1+zz)**3+.685), 0, z)[0]
            k = 3.086e19*integral/(2*67.36)
            for scale in grid:
                coefficient = -(1+n)*k/(10**scale*1e6)**n
                lag = coefficient*(e**n-e0**n)
                derivative = coefficient*n*e**(n-1)
                spline = UnivariateSpline(e, y-lag, w=1/dy)
                residual = y-spline(e)-lag
                variance = dy**2+(derivative*de)**2
                residual_term, normalization = terms(residual, variance)
                ll = residual_term+normalization
                reference.update(nth=n, data=dict(E=e, E_err=de, t_obs=y, t_err=dy,
                                                  E_1=e0, redshift=z))
                author = reference['loglike']([scale])
                assert np.isfinite(author) and np.isfinite(ll)
                np.testing.assert_allclose(ll, author, rtol=1e-10, atol=1e-8)
                fixed_residual_ll = sum(terms(residual0, variance))
                total_derivative = spline.derivative()(e)+derivative
                total_ll = sum(terms(residual, dy**2+(total_derivative*de)**2))
                rows.append(dict(burst=burst, order=n, log10_energy_GeV=scale,
                    author_loglike=float(author), independent_loglike=float(ll),
                    residual_term=float(residual_term), normalization_term=float(normalization),
                    delta_loglike=float(ll-loglike0),
                    fixed_residual_loglike_difference=float(ll-fixed_residual_ll),
                    no_energy_error_delta_loglike=float(sum(terms(residual, dy**2))-loglike0),
                    total_derivative_delta_loglike=float(total_ll-total0),
                    max_normalized_residual_change=float(np.max(abs(residual-residual0)/dy))))
    summary = dict(evaluations=len(rows),
        author_max_absolute_difference=max(abs(r['author_loglike']-r['independent_loglike']) for r in rows),
        fixed_residual_max_difference=max(abs(r['fixed_residual_loglike_difference']) for r in rows),
        no_energy_error_max_delta=max(abs(r['no_energy_error_delta_loglike']) for r in rows),
        total_derivative_max_delta=max(abs(r['total_derivative_delta_loglike']) for r in rows),
        actual_delta_loglike_range=[min(r['delta_loglike'] for r in rows),max(r['delta_loglike'] for r in rows)],
        source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope='fixed-grid likelihood diagnostic; not posterior reproduction or a new limit')
    out = Path('data/derived/grb-liv-likelihood-gate-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(dict(summary=summary, rows=rows), indent=2)+'\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
