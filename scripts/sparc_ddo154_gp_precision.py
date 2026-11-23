"""High-precision diagnosis of every failed frozen GP-limit state."""
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.special import logsumexp
from scripts.sparc_ddo154_impact import model_terms
from scripts.sparc_ddo154_gp_limits import constant_terms, dense_loglike


def reference(residual, variance, radii, amplitude, length, digits):
    with mp.workdps(digits):
        r, d, x = [list(map(mp.mpf, values.tolist())) for values in (residual, variance, radii)]
        a = mp.mpf(float(amplitude))
        ell = mp.mpf(float(length)) if length is not None else None
        n = len(r)
        c = mp.matrix(n)
        for i in range(n):
            for j in range(n):
                k = mp.exp(-((x[i]-x[j])/ell)**2/2) if ell is not None else mp.mpf(1)
                c[i, j] = a*k+(d[i] if i == j else 0)
        l = mp.cholesky(c)
        z = mp.lu_solve(l, mp.matrix(r))
        ll = -(mp.fsum(v*v for v in z)+2*mp.fsum(mp.log(l[i, i]) for i in range(n))+n*mp.log(2*mp.pi))/2
        return mp.nstr(ll, digits)


def main():
    root = Path(__file__).resolve().parents[1]
    failed_source = root/'data/derived/sparc-ddo154-gp-limits-v1/results.json'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    source = root/'data/derived/sparc-ddo154-crossmethod-v1'
    summary = source/'summary.json'
    records = json.loads(summary.read_text())['runs']
    failures = [s for s in json.loads(failed_source.read_text())['states'] if not s['passed']]
    paths = [Path(__file__), failed_source, identity, summary,
             root/'scripts/sparc_ddo154_impact.py', root/'scripts/sparc_ddo154_gp_limits.py']
    jobs = []
    for f in failures:
        record = next(r for r in records if r['name'] == f['name'] and r['seed'] == f['seed'])
        path = source/record['settings']['sample']/(record['name']+'-'+str(record['seed'])+'.npz')
        assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sample_sha256']
        paths.append(path)
        with np.load(path) as archive:
            theta = archive['samples'][f['row']].copy()
            assert np.array_equal(theta, f['parameters'])
            logweight = float(archive['logwt'][f['row']]-logsumexp(archive['logwt']))
        jobs.append((f, theta, logweight))
    out = root/'data/derived/sparc-ddo154-gp-precision-v1'
    out.mkdir(exist_ok=False)
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, digits=[60, 90],
        mpmath=mp.__version__, selection='All failed states; frozen double-precision residual/variance/parameters'), indent=2)+'\n')
    data = np.array(json.loads(identity.read_text())['data'])
    results = []
    for f, theta, logweight in jobs:
        production = model_terms(theta, data, f['name'], True)
        residual, d = data[:, 1]-production['mean'], data[:, 2]**2
        a, ell = 10**theta[3], 10**theta[4]
        cases = dict(actual=(a, ell), constant=(a, None), long=(a, 1e8), tiny=(1e-16, ell), diagonal=(0., None))
        refs = {key:[reference(residual, d, data[:, 0], amp, length, digits) for digits in (60, 90)]
                for key, (amp, length) in cases.items()}
        with mp.workdps(90):
            stability = {k:float(abs(mp.mpf(v[0])-mp.mpf(v[1]))) for k, v in refs.items()}
            assert max(stability.values()) < 1e-35
            exact = {k:mp.mpf(v[1]) for k, v in refs.items()}
            tiny, long = theta.copy(), theta.copy()
            tiny[3], long[4] = -16., 8.
            values = dict(actual=production['log_likelihood'],
                constant=constant_terms(residual, d, a)['loglike'],
                long=model_terms(long, data, f['name'], True)['log_likelihood'],
                tiny=model_terms(tiny, data, f['name'], True)['log_likelihood'],
                diagonal=constant_terms(residual, d, 0.)['loglike'])
            errors = {k:float(mp.mpf(v)-exact[k]) for k, v in values.items()}
            dense = dense_loglike(residual, np.diag(d)+a*np.ones((len(d), len(d))))
            errors['constant_dense'] = float(mp.mpf(dense)-exact['constant'])
            limits = dict(long_minus_constant=float(exact['long']-exact['constant']),
                          tiny_minus_diagonal=float(exact['tiny']-exact['diagonal']))
        results.append(dict(name=f['name'], seed=f['seed'], row=f['row'],
            normalized_logweight=logweight, reference_strings=refs, precision_differences=stability,
            double_minus_reference=errors, finite_limit_differences=limits))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    aggregate = dict(states=len(results),
        max_abs_numerical_errors={k:max(abs(r['double_minus_reference'][k]) for r in results) for k in results[0]['double_minus_reference']},
        max_actual_normalized_logweight=max(r['normalized_logweight'] for r in results),
        max_finite_limit_differences={k:max(abs(r['finite_limit_differences'][k]) for r in results) for k in results[0]['finite_limit_differences']})
    (out/'results.json').write_text(json.dumps(dict(summary=aggregate, states=results), indent=2, allow_nan=False)+'\n')
    print(json.dumps(aggregate))


if __name__ == '__main__':
    main()
