"""Conditional spatial-EVPA recovery using actual UV sampling and shared noise."""
from contextlib import redirect_stdout
import argparse
import hashlib
import io
import itertools
import json
from pathlib import Path
import warnings

import numpy as np
import ehtim
from scipy.linalg import solve
from scipy.stats import binomtest, norm

try:
    from scripts.eht_closure_noise_gate import adjoint, product, trace
except ModuleNotFoundError:
    from eht_closure_noise_gate import adjoint, product, trace


def sky(phase, amplitude=0.0, global_rotation=0.0, components=32):
    """Positive Gaussian annulus with locally admissible 20% polarization."""
    model = ehtim.model.Model()
    phi = np.arange(components)*2*np.pi/components
    flux = (1+0.5*np.cos(phi))/components*0.6
    for p, f in zip(phi, flux):
        model = model.add_gauss(F0=float(f), FWHM_maj=5*ehtim.RADPERUAS,
            FWHM_min=5*ehtim.RADPERUAS,
            x0=21*ehtim.RADPERUAS*np.cos(p), y0=21*ehtim.RADPERUAS*np.sin(p),
            pol_frac=0.2, pol_evpa=float(p+amplitude*np.cos(p+phase)+global_rotation))
    return model


def sample(model, u, v, pol):
    # ehtim 1.3.2 uses np.sum(generator), rejected by NumPy 2.5.
    return sum(ehtim.model.sample_1model_uv(u,v,kind,params,pol=pol)
               for kind,params in zip(model.models,model.params))


def matrices(model, u, v):
    corr = [sample(model,u,v,p) for p in ('RR','RL','LR','LL')]
    return np.stack(corr,axis=-1).reshape(-1,2,2)


def bounded_features(values):
    # A fixed bounded transform reduces sensitivity to inverse-matrix tails.
    z = values-1
    z = z/(1+np.abs(z))
    return np.concatenate([z.real,z.imag],axis=-1)


def simulated_features(means, sigmas, cycle_specs, rng, draws, observable='product'):
    chunks = []
    for mean, sigma, specs in zip(means,sigmas,cycle_specs):
        shape = (draws,)+mean.shape
        # One baseline realization reused by every cycle and both traces.
        noisy = mean[None]+sigma[None]*(rng.normal(size=shape)+1j*rng.normal(size=shape))
        vals = []
        for indices, flips in specs:
            args = [adjoint(noisy[:,idx]) if flip else noisy[:,idx]
                    for idx,flip in zip(indices,flips)]
            if observable == 'product':
                vals.append(product(*args))
            elif observable == 'traces':
                vals.extend([trace(*args),trace(*args[::-1])])
            else:
                raise ValueError(observable)
        chunks.append(bounded_features(np.stack(vals,axis=-1)))
    result = np.concatenate(chunks,axis=-1)
    assert np.isfinite(result).all()
    return result


def rate(scores, threshold):
    count = int((scores>threshold).sum())
    ci = binomtest(count,len(scores)).proportion_ci()
    return dict(exceedances=count, trials=len(scores), fraction=count/len(scores),
                exact_binomial_95=[float(ci.low),float(ci.high)])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--observable', choices=['product','traces'], default='product')
    parser.add_argument('--output', default='data/derived/eht-spatial-injection-v2')
    args = parser.parse_args()
    observable = args.observable
    out = Path(args.output)
    out.mkdir(exist_ok=False)
    path = Path('data/raw/eht-visibilities-v1/05.uvfits')
    source = next(s for s in json.loads((path.parent/'receipts.json').read_text())['sources']
                  if s['name']==path.name)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
    log = io.StringIO()
    with redirect_stdout(log), warnings.catch_warnings(record=True) as caught:
        obs = ehtim.obsdata.load_uvfits(str(path),polrep='circ')
    (out/'reader.log').write_text(log.getvalue()+'\n'+'\n'.join(str(w.message) for w in caught))
    d = obs.data
    eligible = []
    for t in np.unique(d['time']):
        rows = d[d['time']==t]
        weights = np.column_stack([rows[p+'sigma'] for p in ('rr','ll','rl','lr')])
        rows = rows[np.isfinite(weights).all(axis=1)&(weights>0).all(axis=1)]
        edges = {tuple(sorted((r['t1'],r['t2']))):i for i,r in enumerate(rows)}
        assert len(edges)==len(rows)
        vertices = sorted(set(itertools.chain.from_iterable(edges)))
        specs = []
        for a,b,c,e in itertools.combinations(vertices,4):
            for order in [(a,b,c,e),(a,b,e,c),(a,c,b,e)]:
                a1,b1,c1,d1 = order
                pairs = [(a1,b1),(c1,b1),(c1,d1),(a1,d1)]
                if all(tuple(sorted(p)) in edges for p in pairs):
                    indices = [edges[tuple(sorted(p))] for p in pairs]
                    flips = [rows[i]['t1']!=p[0] for p,i in zip(pairs,indices)]
                    specs.append((indices,flips))
        if specs:
            eligible.append((float(t),rows,specs[:6]))
    selected = [eligible[i] for i in np.linspace(0,len(eligible)-1,12,dtype=int)]
    midpoint = (selected[0][0]+selected[-1][0])/2
    hypotheses = {'null': [],'injected': [],'stationary_spatial': [],'global_rotation': []}
    sigmas,cycle_specs,geometry = [],[],[]
    for t, rows, specs in selected:
        phase = 2*np.pi*(t-midpoint)/(4.8*24)
        params = {'null':(phase,0.,0.),'injected':(phase,0.3,0.),
                  'stationary_spatial':(0.,0.3,0.),'global_rotation':(phase,0.,0.3)}
        for key, args in params.items():
            hypotheses[key].append(matrices(sky(*args),rows['u'],rows['v']))
        sigmas.append(np.stack([rows[p+'sigma'] for p in ('rr','rl','lr','ll')],axis=-1).reshape(-1,2,2))
        cycle_specs.append(specs)
        geometry.append(dict(utc_hours_since_mjd=t,baseline_count=len(rows),cycles=len(specs),
                             phase_radians=phase))
    oracle = {}
    for alternative in ('null','stationary_spatial'):
        distance = float(np.sqrt(sum(np.sum(np.abs(signal-other)**2/sigma**2)
            for signal,other,sigma in zip(hypotheses['injected'],hypotheses[alternative],sigmas))))
        oracle[alternative] = dict(known_mean_mahalanobis_distance=distance,
            optimal_simple_vs_simple_power_at_5pct=float(norm.sf(norm.isf(.05)-distance)))
    # No real-data residual, amplitude, phase or period optimization is performed.
    rng = np.random.default_rng(20260926)
    samples = {name:simulated_features(hypotheses[name],sigmas,cycle_specs,rng,512,observable)
               for name in ('null','injected')}
    delta = samples['injected'].mean(axis=0)-samples['null'].mean(axis=0)
    centered = np.concatenate([a-a.mean(axis=0) for a in samples.values()])
    cov = centered.T@centered/len(centered)
    cov = 0.9*cov+0.1*np.diag(np.diag(cov))+np.eye(len(delta))*1e-10
    direction = solve(cov,delta,assume_a='pos')
    calibration = simulated_features(hypotheses['null'],sigmas,cycle_specs,rng,1024,observable)@direction
    threshold = float(np.quantile(calibration,.95,method='higher'))
    results = {}
    for name in hypotheses:
        scores = simulated_features(hypotheses[name],sigmas,cycle_specs,rng,1024,observable)@direction
        results[name] = rate(scores,threshold)
        np.save(out/(name+'-scores.npy'),scores)
    # Noiseless controls isolate algebra from Monte Carlo sampling fluctuation.
    zero = [np.zeros_like(s) for s in sigmas]
    clean = {name:simulated_features(hypotheses[name],zero,cycle_specs,rng,1,observable)[0]
             for name in hypotheses}
    report = dict(results=results, threshold=threshold, geometry=geometry,observable=observable,
        perfectly_calibrated_visibility_oracle=oracle,
        dimensions=len(delta), noiseless_global_null_max_difference=float(
            np.max(np.abs(clean['null']-clean['global_rotation']))),
        noiseless_spatial_null_l2=float(np.linalg.norm(clean['injected']-clean['null'])),
        noiseless_spatial_stationary_l2=float(np.linalg.norm(clean['injected']-clean['stationary_spatial'])),
        setup=dict(flux_jy=.6,diameter_uas=42,component_width_uas=5,components=32,
                   local_polarization_fraction=.2,evpa_amplitude_rad=.3,period_days=4.8,
                   time_groups=12,max_cycles_per_group=6,train_draws_per_class=512,
                   calibration_draws=1024,test_draws_per_class=1024,seed=20260926),
        limitations=['Synthetic known sky, not fitted to observed amplitudes.',
                     'Sparse diagnostic subset, not full-release sensitivity.',
                     'Independent circular thermal visibility noise with supplied sigmas.',
                     'No residual gains/leakages or astrophysical nuisance fitting.',
                     'Detector and threshold learned only from synthetic training/calibration.',
                     'Axion-inspired pattern, not mass/coupling constraint or discovery.',
                     'An unrestricted plasma EVPA model can reproduce the same pattern.'],
        raw_sha256=source['sha256'],runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    np.savez(out/'detector.npz',direction=direction,threshold=threshold,calibration_scores=calibration)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    main()
