"""Independent covariance limits at fixed archived GP states."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve_triangular
from scripts.sparc_ddo154_impact import model_terms
from scripts.sparc_ddo154_bin_diagnostic import EDGES


def constant_terms(residual, variance, amplitude):
    r, d = np.asarray(residual), np.asarray(variance)
    if r.shape != d.shape or r.ndim != 1 or not len(r):
        raise ValueError('Expected matching nonempty vectors')
    if not np.isfinite(r).all() or not np.isfinite(d).all() or np.any(d <= 0) or not np.isfinite(amplitude) or amplitude < 0:
        raise ValueError('Invalid variance or residual')
    s = np.sum(1/d)
    mean = np.sum(r/d)/s
    quad = np.sum((r-mean)**2/d)+mean**2*s/(1+amplitude*s)
    logdet = np.log(d).sum()+np.log1p(amplitude*s)
    return dict(quad=float(quad), logdet=float(logdet),
                loglike=float(-.5*(quad+logdet+len(r)*np.log(2*np.pi))))


def dense_loglike(r, covariance):
    factor = np.linalg.cholesky(covariance)
    z = solve_triangular(factor, r, lower=True)
    return float(-.5*(z@z+2*np.log(np.diag(factor)).sum()+len(r)*np.log(2*np.pi)))


def eigen_loglike(r, d, kernel, amplitude):
    sd = np.sqrt(d)
    values, vectors = np.linalg.eigh(np.eye(len(r))+amplitude*kernel/np.outer(sd, sd))
    if np.any(values <= 0):
        raise ValueError('Nonpositive covariance eigenvalue')
    z = vectors.T@(r/sd)
    return float(-.5*(np.sum(z*z/values)+np.log(values).sum()+np.log(d).sum()+len(r)*np.log(2*np.pi)))


def perturbation_bound(r, constant, actual):
    l = np.linalg.cholesky(constant)
    left = solve_triangular(l, actual-constant, lower=True)
    e = solve_triangular(l, left.T, lower=True).T
    eta = float(np.max(np.abs(np.linalg.eigvalsh((e+e.T)/2))))
    z = solve_triangular(l, r, lower=True)
    bound = float(.5*(-len(r)*np.log1p(-eta)+(z@z)*eta/(1-eta))) if eta < 1 else None
    return eta, bound


def select_states(samples, logwt):
    selected = []
    for i, (lo, hi) in enumerate(zip(EDGES[:-1], EDGES[1:])):
        mask = (samples[:, 4] >= lo) & ((samples[:, 4] <= hi) if i == len(EDGES)-2 else (samples[:, 4] < hi))
        indices = np.flatnonzero(mask)
        if not len(indices):
            continue
        chosen = [indices[np.argmin(samples[indices, 3])], indices[np.argmax(samples[indices, 3])],
                  indices[np.argmax(logwt[indices])]]
        selected.extend((i, int(row)) for row in dict.fromkeys(chosen))
    return selected


def check_state(theta, data, model):
    production = model_terms(theta, data, model, True)
    r = data[:, 1]-production['mean']
    d = data[:, 2]**2
    amplitude = 10**theta[3]
    kernel = np.exp(-.5*((data[:, 0, None]-data[None, :, 0])/10**theta[4])**2)
    actual = np.diag(d)+amplitude*kernel
    constant = np.diag(d)+amplitude*np.ones_like(kernel)
    reference = constant_terms(r, d, amplitude)
    tiny = theta.copy()
    tiny[3] = -16.
    long = theta.copy()
    long[4] = 8.
    errors = dict(constant_dense=abs(reference['loglike']-dense_loglike(r, constant)),
        finite_eigen=abs(production['log_likelihood']-eigen_loglike(r, d, kernel, amplitude)),
        zero_variance=abs(model_terms(tiny, data, model, True)['log_likelihood']-constant_terms(r, d, 0)['loglike']),
        long_length=abs(model_terms(long, data, model, True)['log_likelihood']-reference['loglike']))
    delta = production['log_likelihood']-reference['loglike']
    eta, bound = perturbation_bound(r, constant, actual)
    return dict(parameters=theta.tolist(), errors=errors, finite_minus_constant=float(delta),
                eta=eta, bound=bound, bound_pass=bound is None or abs(delta) <= bound+1e-6,
                passed=bool(max(errors.values()) < 1e-6 and (bound is None or abs(delta) <= bound+1e-6)))


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/sparc-ddo154-crossmethod-v1'
    summary = source/'summary.json'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    data = np.array(json.loads(identity.read_text())['data'])
    paths = [Path(__file__), summary, identity, root/'scripts/sparc_ddo154_impact.py',
             root/'scripts/sparc_ddo154_bin_diagnostic.py',
             root/'docs/sparc_ddo154_gp_limits_protocol_20260925.md']
    jobs = []
    for r in json.loads(summary.read_text())['runs']:
        path = source/r['settings']['sample']/(r['name']+'-'+str(r['seed'])+'.npz')
        assert hashlib.sha256(path.read_bytes()).hexdigest() == r['sample_sha256']
        paths.append(path)
        with np.load(path) as archive:
            for b, row in select_states(archive['samples'], archive['logwt']):
                jobs.append((r, b, row, archive['samples'][row].copy()))
    out = root/'data/derived/sparc-ddo154-gp-limits-v1'
    out.mkdir(exist_ok=False)
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, selected=[dict(name=r['name'],
        seed=r['seed'], bin=b, row=row) for r, b, row, t in jobs]), indent=2)+'\n')
    results = [dict(name=r['name'], seed=r['seed'], bin=b, row=row,
                    **check_state(t, data, r['name'])) for r, b, row, t in jobs]
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    aggregate = dict(states=len(results), passed=all(r['passed'] for r in results),
        max_errors={k:max(r['errors'][k] for r in results) for k in results[0]['errors']},
        bounds_available=sum(r['bound'] is not None for r in results),
        max_actual_limit_difference=max(abs(r['finite_minus_constant']) for r in results))
    (out/'results.json').write_text(json.dumps(dict(summary=aggregate, states=results), indent=2, allow_nan=False)+'\n')
    print(json.dumps(aggregate))


if __name__ == '__main__':
    main()
