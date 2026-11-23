"""Frozen six-branch NumPyro pilot with independent chains and failure retention."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import importlib.metadata
import json
import multiprocessing
import os
from pathlib import Path
import platform
import time
import numpy as np


def select_starts(rows,gp):
    rows = sorted([r for r in rows if r['success']],key=lambda r:-r['log_posterior'])
    candidates = np.array([r['parameters'] for r in rows])
    widths = np.array([6,3,5]+([9,5] if gp else []))
    chosen = [0]
    while len(chosen)<4:
        distances = np.min(np.sum(((candidates[:,None,:]-candidates[chosen][None,:,:])/widths)**2,axis=2),axis=1)
        distances[chosen] = -1
        chosen.append(int(np.argmax(distances)))
    starts = candidates[chosen].copy()
    for i,(lo,hi) in enumerate([(8,14),(0,3),(-np.inf,np.inf)]+([(-4,5),(-2,3)] if gp else [])):
        if np.isfinite(lo):
            starts[:,i] = np.clip(starts[:,i],lo+1e-4*(hi-lo),hi-1e-4*(hi-lo))
    return starts


def worker(job, target_accept=.95):
    name,model_name,gp,starts,data,cpus,seed,out = job
    started = time.monotonic()
    try:
        os.sched_setaffinity(0,cpus)
        os.environ['XLA_FLAGS'] = '--xla_force_host_platform_device_count=4 --xla_cpu_multi_thread_eigen=false'
        import jax
        jax.config.update('jax_enable_x64',True)
        import jax.numpy as jnp
        import numpyro
        import numpyro.distributions as dist
        from numpyro.infer import MCMC,NUTS
        import tinygp
        from scripts.sparc_ddo154_impact import model_terms,G,H
        data_j = jnp.array(data)
        r,y,e,gas,disk = (data_j[:,i] for i in (0,1,2,3,4))
        names = ['log_mh','log_c','log_mld']+(['log_amp','log_scl'] if gp else [])
        bounds = [(8.,14.),(0.,3.),None]+([(-4.,5.),(-2.,3.)] if gp else [])

        def prediction(p):
            mass,c = 10**p[0],10**p[1]
            rv = (G*mass/(100*H**2))**(1/3)
            x = c*r/rv
            if model_name=='nfw':
                f = lambda t:jnp.log1p(t)-t/(1+t)
                ratio = rv/r*f(x)/f(c)
            else:
                f = lambda t:jnp.where(t<1e-3,t*t/3-t**4/5+t**6/7,1-jnp.arctan(t)/t)
                ratio = f(x)/f(c)
                if model_name=='iso_literal':
                    ratio *= rv/r
            mean = jnp.sqrt(G*mass/rv*ratio+gas**2+10**p[2]*disk**2)
            cov = jnp.diag(e**2)
            if gp:
                cov += 10**p[3]*jnp.exp(-.5*((r[:,None]-r[None,:])/10**p[4])**2)
            return mean,cov

        def model():
            p = [numpyro.sample(n,dist.Normal(-.3,.2) if b is None else dist.Uniform(*b))
                 for n,b in zip(names,bounds)]
            mean,cov = prediction(p)
            numpyro.sample('y',dist.MultivariateNormal(mean,covariance_matrix=cov),obs=y)
            residual = jax.scipy.linalg.solve_triangular(jnp.linalg.cholesky(cov),y-mean,lower=True)
            numpyro.deterministic('chi2',jnp.sum(residual**2))

        checks = []
        for p in ([10.,1.,-.3]+([1.,0.] if gp else []),
                  [11.,.5,-.6]+([2.,1.] if gp else [])):
            mean,cov = prediction(p)
            reference = model_terms(p,data,model_name,gp)
            likelihood = float(dist.MultivariateNormal(mean,covariance_matrix=cov).log_prob(y))
            prior = float(sum((dist.Normal(-.3,.2) if b is None else dist.Uniform(*b)).log_prob(v)
                              for v,b in zip(p,bounds)))
            check = dict(loglike_difference=abs(likelihood-reference['log_likelihood']),
                         logprior_difference=abs(prior-reference['log_prior']))
            if gp:
                kernel = 10**p[3]*tinygp.kernels.ExpSquared(10**p[4])
                process = tinygp.GaussianProcess(kernel,r,diag=e**2,mean=0.)
                check['tinygp_difference'] = abs(float(process.log_probability(y-mean))-likelihood)
            assert max(check.values())<1e-7
            checks.append(check)
        initial = {}
        for i,(n,b) in enumerate(zip(names,bounds)):
            values = starts[:,i]
            if b is not None:
                fraction = (values-b[0])/(b[1]-b[0])
                values = np.log(fraction/(1-fraction))
            initial[n] = jnp.array(values)
        sampler = MCMC(NUTS(model,dense_mass=True,target_accept_prob=target_accept,max_tree_depth=10),
            num_warmup=1000,num_samples=2000,num_chains=4,chain_method='parallel',progress_bar=False)
        sampler.run(jax.random.PRNGKey(seed),init_params=initial,
                    extra_fields=('diverging','num_steps','energy','accept_prob'))
        samples = {k:np.asarray(v) for k,v in sampler.get_samples(group_by_chain=True).items()}
        extras = {k:np.asarray(v) for k,v in sampler.get_extra_fields(group_by_chain=True).items()}
        path = Path(out)/(name+'.npz')
        np.savez_compressed(path,**samples,**{'extra_'+k:v for k,v in extras.items()})
        adaptation = sampler.last_state.adapt_state
        inverse_mass = adaptation.inverse_mass_matrix
        mass_record = ({'|'.join(k):np.asarray(v).tolist() for k,v in inverse_mass.items()}
                       if isinstance(inverse_mass,dict) else np.asarray(inverse_mass).tolist())
        return dict(name=name,completed=True,checks=checks,parameters=names,cpus=cpus,
            target_accept=target_accept,final_step_sizes=np.asarray(adaptation.step_size).tolist(),
            final_inverse_mass_matrix=mass_record,
            devices=len(jax.local_devices()),elapsed_seconds=time.monotonic()-started,
            sample_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    except Exception as error:
        import traceback
        return dict(name=name,completed=False,error=repr(error),traceback=traceback.format_exc(),
                    elapsed_seconds=time.monotonic()-started)


def diagnose(result,out):
    if not result['completed']:
        return result
    import arviz as az
    with np.load(out/(result['name']+'.npz')) as data:
        posterior = {k:data[k] for k in result['parameters']}
        inference = az.from_dict(posterior=posterior)
        rhats = az.rhat(inference,method='rank').to_array().values
        bulk = az.ess(inference,method='bulk').to_array().values
        tail = az.ess(inference,method='tail').to_array().values
        bfmi = az.bfmi(data['extra_energy'])
        divergences = int(data['extra_diverging'].sum())
        depth_fraction = float(np.mean(data['extra_num_steps']>=1023))
        diagnostics = dict(max_rhat=float(rhats.max()),min_bulk_ess=float(bulk.min()),
            min_tail_ess=float(tail.min()),bfmi=bfmi.tolist(),divergences=divergences,
            tree_depth_fraction=depth_fraction)
        finite = all(np.isfinite(a).all() for a in (rhats,bulk,tail,bfmi))
        qualified = bool(finite and rhats.max()<1.01 and min(bulk.min(),tail.min())>=400
                         and bfmi.min()>=.3 and divergences==0 and depth_fraction<.01)
        if 'log_scl' in data:
            diagnostics['length_upper_occupancy_per_chain'] = np.mean(data['log_scl']>2.9,axis=1).tolist()
        result.update(diagnostics=diagnostics,qualified=qualified)
        if qualified:
            result['posterior_quantiles_16_50_84'] = {k:np.quantile(data[k],[.16,.5,.84]).tolist()
                                                     for k in result['parameters']+['chi2']}
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(var)=='1'
    cpus = sorted(os.sched_getaffinity(0))
    assert len(cpus)>=24
    source = root/'data/derived/sparc-ddo154-impact-v1'
    rows = [json.loads(p.read_text()) for p in source.glob('*.json') if p.name not in ('design.json','summary.json')]
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    data = np.array(json.loads(identity.read_text())['data'])
    out = root/'data/derived/sparc-ddo154-posterior-v1'
    out.mkdir(exist_ok=False)
    jobs = []
    for model in ('nfw','iso_literal','iso_density'):
        for gp in (False,True):
            index = len(jobs)
            starts = select_starts([r for r in rows if r['model']==model and r['gp']==gp],gp)
            jobs.append((model+'-'+str(gp),model,gp,starts,data,cpus[4*index:4*index+4],9801+index,str(out)))
    paths = list(source.glob('*.json'))+[identity,Path(__file__),root/'scripts/sparc_ddo154_impact.py',
                                         root/'docs/sparc_ddo154_posterior_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    design = dict(hashes=hashes,python=platform.python_version(),
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()},
        jobs=[dict(name=j[0],starts=j[3].tolist(),cpus=j[5],seed=j[6]) for j in jobs])
    (out/'design.json').write_text(json.dumps(design,indent=2)+'\n')
    results = []
    with ProcessPoolExecutor(max_workers=6,mp_context=multiprocessing.get_context('spawn')) as pool:
        for future in as_completed([pool.submit(worker,j) for j in jobs]):
            result = diagnose(future.result(),out)
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            results.append(result)
            print(json.dumps(result),flush=True)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
