"""Local coherent oscillation information versus per-night spatial drift."""
from contextlib import redirect_stdout
import argparse
import hashlib
import io
import json
from pathlib import Path
import warnings
import numpy as np
import ehtim
try:
    from scripts.eht_calibration_tangent_gate import design, whiten, project
    from scripts.eht_spatial_injection_gate import sky, matrices
except ModuleNotFoundError:
    from eht_calibration_tangent_gate import design, whiten, project
    from eht_spatial_injection_gate import sky, matrices


def residualize(signals, nuisance):
    if nuisance.shape[1] == 0:
        return signals.copy()
    u,s,_ = np.linalg.svd(nuisance,full_matrices=False)
    rank = int((s>1e-10*s[0]).sum())
    return signals-u[:,:rank]@(u[:,:rank].T@signals)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--all-times',action='store_true')
    parser.add_argument('--output',default='data/derived/eht-two-night-identifiability-v1')
    args=parser.parse_args()
    out=Path(args.output)
    out.mkdir(exist_ok=False)
    root=Path('data/raw/eht-visibilities-v1')
    receipts=json.loads((root/'receipts.json').read_text())['sources']
    previous=json.loads(Path('data/derived/eht-spatial-injection-v2/report.json').read_text())
    groups=[]
    logs=[]
    for night,name in enumerate(('02.uvfits','05.uvfits')):
        src=next(s for s in receipts if s['name']==name)
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==src['sha256']
        log=io.StringIO()
        with redirect_stdout(log),warnings.catch_warnings(record=True) as caught:
            obs=ehtim.obsdata.load_uvfits(str(root/name),polrep='circ')
        logs.append(log.getvalue()+'\n'+'\n'.join(str(w.message) for w in caught))
        d=obs.data
        sigma=np.stack([d[p+'sigma'] for p in ('rr','rl','lr','ll')],axis=-1).reshape(-1,2,2)
        good=np.isfinite(sigma).all(axis=(1,2))&(sigma>0).all(axis=(1,2))
        d,sigma=d[good],sigma[good]
        times,counts=np.unique(d['time'],return_counts=True)
        eligible=times[counts>=6]
        if args.all_times:
            selected=eligible
        elif night==1:
            selected=[g['utc_hours_since_mjd'] for g in previous['geometry']]
        else:
            selected=eligible[np.linspace(0,len(eligible)-1,12,dtype=int)]
        center=(selected[0]+selected[-1])/2
        all_means=matrices(sky(0),d['u'],d['v'])
        eps=1e-4
        all_derivatives=[(matrices(sky(p,eps),d['u'],d['v'])-
                          matrices(sky(p,-eps),d['u'],d['v']))/(2*eps)
                         for p in (0.,-np.pi/2)]
        for t in selected:
            mask=d['time']==t
            rows,sig=d[mask],sigma[mask]
            mean=all_means[mask]
            jac=design(mean,sig,rows['t1'],rows['t2'])
            spatial=[]
            for derivative in all_derivatives:
                dv=derivative[mask]
                v,rank=project(whiten(dv,sig),jac)
                spatial.append(v)
            groups.append(dict(night=night,file=name,mjd=float(obs.mjd+t/24),
                               centered_hours=float(t-center),baselines=len(rows),
                               jones_rank=rank,c=spatial[0],s=spatial[1]))
    epoch=next(g['mjd'] for g in groups if g['night']==1)
    period=4.8
    signals=[]
    nuisances={label:[] for label in ('none','shared_static','nightly_static','nightly_linear')}
    for g in groups:
        phase=2*np.pi*(g['mjd']-epoch)/period
        c,s=g['c'],g['s']
        signals.append(np.column_stack([c*np.cos(phase)-s*np.sin(phase),
                                       -c*np.sin(phase)-s*np.cos(phase)]))
        nuisances['none'].append(np.empty((len(c),0)))
        nuisances['shared_static'].append(np.column_stack([c,s]))
        static=np.zeros((len(c),4))
        static[:,2*g['night']:2*g['night']+2]=np.column_stack([c,s])
        nuisances['nightly_static'].append(static)
        nuisances['nightly_linear'].append(np.column_stack([static,static*g['centered_hours']]))
    signal=np.concatenate(signals)
    results={}
    for label,blocks in nuisances.items():
        nuisance=np.concatenate(blocks)
        residual=residualize(signal,nuisance)
        f=residual.T@residual
        eig=np.linalg.eigvalsh(f)
        results[label]=dict(information_matrix=f.tolist(),eigenvalues=eig.tolist(),
                           local_point3rad_distance_range=(.3*np.sqrt(np.maximum(eig,0))).tolist(),
                           nuisance_columns=nuisance.shape[1])
    bynight={}
    for night in (0,1):
        sig=np.concatenate([signals[i] for i,g in enumerate(groups) if g['night']==night])
        stat=np.concatenate([np.column_stack([g['c'],g['s']]) for g in groups if g['night']==night])
        r=residualize(sig,stat)
        bynight[str(night)]=(r.T@r).tolist()
    np.testing.assert_allclose(np.array(bynight['0'])+np.array(bynight['1']),
                               results['nightly_static']['information_matrix'],rtol=1e-10,atol=1e-10)
    report=dict(period_days=period,epoch_mjd=epoch,results=results,all_eligible_times=args.all_times,
        per_night_static_profiled_information=bynight,
        groups=[{k:v for k,v in g.items() if k not in ('c','s')} for g in groups],
        assumptions=['Illustrative same unmodulated sky geometry on both nights, not an empirical fit.',
                     'Coherent two-quadrature sinusoid across the two 2021 nights assumed.',
                     'Free station Jones matrices at each sampled time; fixed thermal covariance.',
                     'Local derivative, no finite-amplitude recovery or detection; sampling mode recorded.',
                     'Nightly linear nuisance includes independent cos(phi)/sin(phi) drift per night.'],
        sources=[s for s in receipts if s['name'] in ('02.uvfits','05.uvfits')],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    (out/'reader.log').write_text('\n'.join(logs))
    np.savez(out/'projected_design.npz',signal=signal,
             **{k:np.concatenate(v) for k,v in nuisances.items()})
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
