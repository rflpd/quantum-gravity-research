"""Forward-model ridge geometry and nominal region-error propagation."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve_triangular
from scripts.sparc_ddo154_impact import G, H, halo_velocity, model_terms


def core_functions(x):
    x = np.asarray(x, dtype=float)
    if np.any(x <= 0):
        raise ValueError('Positive radius ratio required')
    small = x < 1e-3
    f = np.where(small, x*x/3-x**4/5+x**6/7, 1-np.arctan(x)/x)
    numerator = np.where(small, 2*x*x/3-4*x**4/5+6*x**6/7,
                         np.arctan(x)/x-1/(1+x*x))
    return f, numerator/f


def mean_jacobian(theta, data, model):
    c = 10**theta[1]
    rvir = (G*10**theta[0]/(100*H**2))**(1/3)
    x = data[:,0]*c/rvir
    _, kx = core_functions(x)
    _, kc = core_functions(c)
    if model == 'iso_density':
        mass = (2-kx)/3
    elif model == 'iso_literal':
        mass = 1-kx/3
    else:
        raise ValueError('pISO model required')
    v2 = halo_velocity(data[:,0], theta[0], theta[1], model)**2
    total = np.sqrt(v2+data[:,3]**2+10**theta[2]*data[:,4]**2)
    return np.log(10)*v2[:,None]/(2*total[:,None])*np.column_stack([mass, kx-kc])


def asymptotic_velocity_squared(radius, logmass, logc, model):
    c, mass = 10**logc, 10**logmass
    f, _ = core_functions(c)
    if model == 'iso_density':
        return 100*H**2*c*c*np.asarray(radius)**2/(3*f)
    if model == 'iso_literal':
        rvir = (G*mass/(100*H**2))**(1/3)
        return G*mass*c*c*np.asarray(radius)/(3*rvir*rvir*f)
    raise ValueError('pISO model required')


def probability_covariance(p, errors):
    p, errors = np.asarray(p), np.asarray(errors)
    if p.shape != errors.shape or p.ndim != 1 or not np.isclose(p.sum(),1) or np.any(p<0) or np.any(errors<0):
        raise ValueError('Normalized probabilities and nonnegative errors required')
    j = np.diag(p)-np.outer(p,p)
    return (j*errors**2)@j.T


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/sparc-ddo154-partition-v1/summary.json'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    prior = json.loads(source.read_text())
    data = np.array(json.loads(identity.read_text())['data'])
    paths = [Path(__file__), source, identity, root/'scripts/sparc_ddo154_impact.py',
             root/'docs/sparc_ddo154_geometry_protocol_20260925.md']
    jobs = []
    for record in prior['combined']:
        path = Path(record['archive'])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == record['archive_sha256']
        paths.append(path)
        with np.load(path) as a:
            order = np.argsort(a['samples'][:,0])
            cdf = np.cumsum(np.exp(a['normalized_logwt'][order]))
            cdf[-1] = 1.
            rows = list(dict.fromkeys([int(order[np.searchsorted(cdf,q)]) for q in (.16,.5,.84)]+[int(np.argmax(a['normalized_logwt']))]))
            jobs.extend((record['name'],record['seed'],row,a['samples'][row].copy()) for row in rows)
    out = root/'data/derived/sparc-ddo154-geometry-v1'
    out.mkdir(exist_ok=False)
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, states=[dict(name=m,seed=s,row=i) for m,s,i,t in jobs]),indent=2)+'\n')
    results = []
    for model, seed, row, theta in jobs:
        j = mean_jacobian(theta,data,model)
        checks = []
        for h in (1e-4,5e-5):
            fd = []
            for i in (0,1):
                a,b = theta.copy(),theta.copy()
                a[i]+=h
                b[i]-=h
                fd.append((np.array(model_terms(a,data,model,True)['mean'])-model_terms(b,data,model,True)['mean'])/(2*h))
            checks.append(float(np.max(np.abs(np.array(fd).T-j)/(1+np.abs(j)))))
        diagonal = np.diag(data[:,2]**2)
        delta = (data[:,0,None]-data[None,:,0])/10**theta[4]
        covariance = diagonal+10**theta[3]*np.exp(-.5*delta**2)
        geometry = {}
        for label,cov in (('diagonal',diagonal),('fixed_gp',covariance)):
            w = solve_triangular(np.linalg.cholesky(cov),j,lower=True)
            _,sv,vh = np.linalg.svd(w,full_matrices=False)
            geometry[label] = dict(singular_values=sv.tolist(),weak_direction=vh[-1].tolist(),ratio=float(sv[-1]/sv[0]))
        rvir = (G*10**theta[0]/(100*H**2))**(1/3)
        vmax = float(data[:,0].max()*10**theta[1]/rvir)
        approx = asymptotic_velocity_squared(data[:,0],theta[0],theta[1],model)
        actual = halo_velocity(data[:,0],theta[0],theta[1],model)**2
        results.append(dict(name=model,seed=seed,row=row,parameters=theta.tolist(),xmax=vmax,
            asymptotic_relative_error=float(np.max(np.abs(approx/actual-1))),
            derivative_errors=checks,derivative_pass=max(checks)<1e-4,geometry=geometry))
    fixtures = []
    for c in (3.,10.,30.):
        for xmax in (.1,.01,.001):
            rvir = data[:,0].max()*c/xmax
            logmass = float(np.log10(100*H**2*rvir**3/G))
            for model in ('iso_literal','iso_density'):
                a = asymptotic_velocity_squared(data[:,0],logmass,np.log10(c),model)
                v2 = halo_velocity(data[:,0],logmass,np.log10(c),model)**2
                error = float(np.max(np.abs(a/v2-1)))
                fixtures.append(dict(name=model,c=c,xmax=xmax,logmass=logmass,error=error,
                                     passed=error <= .61*xmax*xmax+1e-7))
    propagated = []
    for model in ('iso_literal','iso_density'):
        rows = [r for r in prior['combined'] if r['name']==model]
        covariances = []
        for r in rows:
            errors = [next(a['logz_error'] for a in prior['runs'] if a['name']==model and a['base_seed']==r['seed'] and a['region']==i) for i in range(4)]
            covariances.append(probability_covariance(r['region_probabilities'],errors))
        diff = np.array(rows[0]['region_probabilities'])-rows[1]['region_probabilities']
        se = np.sqrt(np.diag(covariances[0]+covariances[1]))
        propagated.append(dict(name=model,covariances=[c.tolist() for c in covariances],
            difference=diff.tolist(),nominal_combined_error=se.tolist(),nominal_standardized_difference=(diff/se).tolist()))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    summary = dict(states=len(results),all_derivatives_pass=all(r['derivative_pass'] for r in results),
        max_derivative_error=max(max(r['derivative_errors']) for r in results),
        all_asymptotic_fixtures_pass=all(r['passed'] for r in fixtures))
    (out/'results.json').write_text(json.dumps(dict(summary=summary,states=results,fixtures=fixtures,propagated=propagated),indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(summary=summary,propagated=propagated)))


if __name__=='__main__':
    main()
