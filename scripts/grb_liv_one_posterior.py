"""One fixed released posterior versus stable deterministic quadrature."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.interpolate import UnivariateSpline
from grb_liv_likelihood_gate import reference_functions


def main():
    root = Path('data/raw/grb-liv-inputs-v1')
    raw = Path('data/raw/grb-liv-one-posterior-v1/samples.txt').read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest() == '0127b65778f7832ef291d1ddcc20427d2265733c'
    lines = raw.decode().splitlines()
    assert lines[0].strip() == 'log10(E_QG,1)'
    samples = np.loadtxt(lines[1:])
    assert samples.ndim == 1 and np.isfinite(samples).all()
    assert samples.min() >= 0 and samples.max() <= 20
    for r in json.loads((root/'receipts.json').read_text())['files']:
        assert hashlib.sha256((root/r['path']).read_bytes()).hexdigest() == r['sha256']
    e, de, y, dy = np.loadtxt(root/'Data/lag_data/lag_err_fermi_32grbs/GRB080916C.txt').T
    z, e0 = 4.35, 10.
    residual = y-UnivariateSpline(e, y, w=1/dy)(e)
    k = 3.086e19*quad(lambda zz: (1+zz)/np.sqrt(.315*(1+zz)**3+.685),0,z)[0]/(2*67.36)

    def evaluate(x, normalization_only=False):
        variance = dy[None,:]**2 + (2*k*de[None,:]/(10**x[:,None]*1e6))**2
        normal = -.5*np.log(2*np.pi*variance).sum(axis=1)
        return normal if normalization_only else normal-.5*(residual**2/variance).sum(axis=1)

    quantiles = np.array([.05,.5,.95])
    summaries = []
    for count in (4001,8001):
        x = np.linspace(0,20,count)
        ll = evaluate(x)
        pivot = ll.max()
        integral = cumulative_trapezoid(np.exp(ll-pivot),x,initial=0)
        cdf = integral/integral[-1]
        summaries.append(dict(points=count, quantiles=np.interp(quantiles,cdf,x).tolist(),
                              log_evidence=float(pivot+np.log(integral[-1])-np.log(20))))
    sorted_samples = np.sort(samples)
    predicted = np.interp(sorted_samples,x,cdf)
    n = len(samples)
    ecdf_distance = max(np.max(np.arange(1,n+1)/n-predicted),
                        np.max(predicted-np.arange(n)/n))
    reference = reference_functions((root/'Demos/single_burst_inference.py').read_text())
    reference.update(nth=1,data=dict(E=e,E_err=de,t_obs=y,t_err=dy,E_1=e0,redshift=z))
    checks = np.linspace(12,20,161)
    error = max(abs(reference['loglike']([t])-evaluate(np.array([t]))[0]) for t in checks)
    low = np.linspace(0,12,2401)
    # Residual contribution is nonpositive, giving an upper integral envelope.
    low_envelope = np.trapezoid(np.exp(evaluate(low,True)-pivot),low)/integral[-1]
    prior_checks = []
    for upper in (18.,20.,22.):
        grid = np.linspace(0,upper,8801)
        logl = evaluate(grid)
        c = cumulative_trapezoid(np.exp(logl-logl.max()),grid,initial=0)
        c /= c[-1]
        prior_checks.append(dict(upper=upper,quantiles=np.interp(quantiles,c,grid).tolist()))
    report = dict(burst='GRB080916C',order=1,selected_by='alphabetically_first_not_outcome',
        sample_count=n,sample_sha256=hashlib.sha256(raw).hexdigest(),
        quantile_probabilities=quantiles.tolist(),quadrature=summaries,
        deposited_quantiles=np.quantile(samples,quantiles).tolist(),
        ecdf_sup_distance=float(ecdf_distance),ecdf_pvalue=None,
        author_check_interval=[12,20],author_check_points=len(checks),
        author_max_loglike_error=float(error),
        low_scale_normalization_only_integral_ratio=float(low_envelope),
        prior_sensitivity=prior_checks,
        caveat='Conditional code/release comparison; resampled points not assumed independent; not a physical bound')
    assert error < 1e-8
    assert np.max(np.abs(np.array(summaries[0]['quantiles'])-summaries[1]['quantiles'])) < 1e-4
    out = Path('data/derived/grb-liv-one-posterior-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
