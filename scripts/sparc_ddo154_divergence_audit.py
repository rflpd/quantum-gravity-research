"""Audit saved transition-associated states; not reconstruction of divergent paths."""
import ast
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import numpy as np


def run(job):
    model_name,cpus,root_string = job
    os.sched_setaffinity(0,cpus)
    os.environ['XLA_FLAGS'] = '--xla_cpu_multi_thread_eigen=false'
    import jax
    jax.config.update('jax_enable_x64',True)
    import jax.numpy as jnp
    import numpyro.distributions as dist
    from scipy.special import expit
    from scripts.sparc_ddo154_impact import G,H,model_terms
    root = Path(root_string)
    source = root/'data/derived/sparc-ddo154-posterior-v1'
    name = model_name+'-True'
    with np.load(source/(name+'.npz')) as saved:
        keys = ['log_mh','log_c','log_mld','log_amp','log_scl']
        parameters = np.stack([saved[k] for k in keys],axis=-1).reshape(-1,5)
        diverging = saved['extra_diverging'].reshape(-1)
        accept = saved['extra_accept_prob'].reshape(-1)
        energies = saved['extra_energy'].reshape(-1)
    data = np.array(json.loads((root/'data/raw/sparc-cds-identity-v1/identity.json').read_text())['data'])
    r,y,e,gas,disk = (jnp.array(data[:,i]) for i in (0,1,2,3,4))
    # Execute the exact reviewed prediction body, avoiding a second autodiff implementation.
    tree = ast.parse((root/'scripts/sparc_ddo154_posterior.py').read_text())
    worker = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='worker')
    prediction = next(n for n in ast.walk(worker) if isinstance(n,ast.FunctionDef) and n.name=='prediction')
    scope = dict(jnp=jnp,G=G,H=H,r=r,y=y,e=e,gas=gas,disk=disk,model_name=model_name,gp=True)
    exec(compile(ast.Module(body=[prediction],type_ignores=[]),'audited_prediction','exec'),scope)
    predict = scope['prediction']
    bounded = np.array([0,1,3,4])
    low = np.array([8.,0.,-4.,-2.])
    width = np.array([6.,3.,9.,5.])

    def potential(z):
        z = jnp.asarray(z)
        p = z.at[bounded].set(jnp.array(low)+jnp.array(width)*jax.nn.sigmoid(z[bounded]))
        mean,cov = predict(p)
        loglike = dist.MultivariateNormal(mean,covariance_matrix=cov).log_prob(y)
        logprior = dist.Normal(-.3,.2).log_prob(p[2])-jnp.log(jnp.array(width)).sum()
        logjac = jnp.sum(jnp.log(jnp.array(width))-jax.nn.softplus(-z[bounded])-jax.nn.softplus(z[bounded]))
        return -loglike-logprior-logjac

    autodiff = jax.jit(jax.value_and_grad(potential))

    def reference(z):
        p = z.copy()
        p[bounded] = low+width*expit(z[bounded])
        logjac = np.sum(np.log(width)-np.logaddexp(0,-z[bounded])-np.logaddexp(0,z[bounded]))
        return -model_terms(p,data,model_name,True)['log_posterior']-logjac

    controls = np.flatnonzero(~diverging)
    chosen_controls = controls[np.linspace(0,len(controls)-1,32,dtype=int)]
    selected = np.concatenate([np.flatnonzero(diverging),chosen_controls])
    rows = []
    for index in selected:
        p = parameters[index]
        z = p.copy()
        fraction = (p[bounded]-low)/width
        z[bounded] = np.log(fraction/(1-fraction))
        value,gradient = autodiff(z)
        gradient = np.asarray(gradient)
        fd = []
        for step in (1e-4,3e-5,1e-5):
            estimate = np.array([(reference(z+np.eye(5)[i]*step)-reference(z-np.eye(5)[i]*step))/(2*step) for i in range(5)])
            fd.append(estimate)
        errors = [float(np.max(np.abs(g-gradient)/(1+np.abs(gradient)))) for g in fd]
        _,cov = predict(jnp.array(p))
        rows.append(dict(flat_index=int(index),chain=int(index//2000),draw=int(index%2000),
            divergence_associated=bool(diverging[index]),parameters=p.tolist(),
            energy=float(energies[index]),acceptance=float(accept[index]),
            potential_difference=abs(float(value)-reference(z)),
            autodiff_gradient=gradient.tolist(),finite_difference_gradients=[g.tolist() for g in fd],
            scaled_gradient_errors=errors,covariance_condition=float(np.linalg.cond(np.asarray(cov)))))
    summaries = {}
    for label,mask in [('divergence_associated',diverging),('other_retained',~diverging)]:
        summaries[label] = dict(count=int(mask.sum()),
            parameter_quantiles_10_50_90={k:np.quantile(parameters[mask,i],[.1,.5,.9]).tolist() for i,k in enumerate(keys)},
            acceptance_quantiles=np.quantile(accept[mask],[.1,.5,.9]).tolist())
    return dict(name=name,states=rows,locations=summaries,
        max_potential_difference=max(r['potential_difference'] for r in rows),
        max_scaled_gradient_error=max(max(r['scaled_gradient_errors']) for r in rows),
        max_covariance_condition=max(r['covariance_condition'] for r in rows),
        pointwise_gate=all(r['potential_difference']<1e-7 and max(r['scaled_gradient_errors'])<1e-4 for r in rows),
        limit='Retained states associated with divergent transitions, not internal divergent trajectory points; no posterior qualification')


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/sparc-ddo154-posterior-v1'
    design = json.loads((source/'design.json').read_text())
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in design['hashes'].items())
    out = root/'data/derived/sparc-ddo154-divergence-audit-v1'
    out.mkdir(exist_ok=False)
    cpus = sorted(os.sched_getaffinity(0))
    paths = list(source.glob('*.npz'))+[source/'design.json',Path(__file__)]
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,
        selection='All divergence-associated retained states plus32 evenly indexed nondivergent states perGPbranch',
        finite_difference_steps=[1e-4,3e-5,1e-5],gates=dict(potential=1e-7,scaled_gradient=1e-4),
        coordinate='Unconstrained Uniform-logit coordinates including log-Jacobian; Normal remains identity'),indent=2)+'\n')
    jobs = [(m,cpus[i*4:(i+1)*4],str(root)) for i,m in enumerate(('nfw','iso_literal','iso_density'))]
    with ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('spawn')) as pool:
        results = list(pool.map(run,jobs))
    for r in results:
        (out/(r['name']+'.json')).write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
        print(json.dumps({k:v for k,v in r.items() if k not in ('states','locations')}))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())


if __name__=='__main__':
    main()
