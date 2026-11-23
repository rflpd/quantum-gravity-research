"""Conditional raw-visibility closure noise diagnostics, not a physical fit."""
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np
from astropy.io import fits
from scipy.stats import kurtosis


def adjoint(x):
    return np.swapaxes(x.conj(), -1, -2)


def right_solve(a, b):
    return np.swapaxes(np.linalg.solve(np.swapaxes(b, -1, -2),
                                      np.swapaxes(a, -1, -2)), -1, -2)


def trace(ab, cb, cd, ad):
    return np.trace(right_solve(right_solve(ab, cb) @ cd, ad), axis1=-2, axis2=-1)/2


def product(ab, cb, cd, ad):
    return trace(ab, cb, cd, ad)*trace(ad, cd, cb, ab)


def main():
    out = Path('data/derived/eht-closure-noise-v1')
    out.mkdir(exist_ok=False)
    root = Path('data/raw/eht-visibilities-v1')
    source = next(s for s in json.loads((root/'receipts.json').read_text())['sources']
                  if s['name'] == '05.uvfits')
    path = root/source['name']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256']
    with fits.open(path) as hdus:
        d = hdus[0].data
        x = d.data.reshape(len(d), 4, 3).astype(float)
        good = np.isfinite(x).all(axis=(1, 2)) & (x[:,:,2]>0).all(axis=1)
        x = x[good]
        vis = (x[:,:,0]+1j*x[:,:,1])[:, [0,2,3,1]].reshape(-1,2,2)
        sig = (1/np.sqrt(x[:,:,2]))[:, [0,2,3,1]].reshape(-1,2,2)
        t = d.par('DATE')[good]
        names = dict(zip(hdus['AIPS AN'].data['NOSTA'], hdus['AIPS AN'].data['ANNAME']))
        bl = d.par('BASELINE')[good].astype(int)
    sv = np.linalg.svd(vis, compute_uv=False)
    rms_noise = np.sqrt(2*np.sum(sig**2, axis=(1,2)))
    rho = sv[:,-1]/rms_noise
    groups = {}
    for index, (time, baseline) in enumerate(zip(t,bl)):
        a,b = names[baseline//256],names[baseline%256]
        key = (a,b) if a<b else (b,a)
        if a>b:
            vis[index],sig[index] = adjoint(vis[index]),sig[index].T
        group = groups.setdefault(float(time), {})
        assert key not in group
        group[key] = index
    candidates = []
    for time, edges in sorted(groups.items()):
        stations = sorted(set(itertools.chain.from_iterable(edges)))
        for a,b,c,d in itertools.combinations(stations,4):
            for order in [(a,b,c,d),(a,b,d,c),(a,c,b,d)]:
                aa,bb,cc,dd = order
                pairs = [(aa,bb),(cc,bb),(cc,dd),(aa,dd)]
                if all(tuple(sorted(p)) in edges for p in pairs):
                    candidates.append((time,order,pairs,edges))
    # Evenly cover the deterministic time/station-sorted cycle list, not signal-ranked.
    chosen = np.linspace(0,len(candidates)-1,64,dtype=int)
    rng = np.random.default_rng(20260925)
    rows = []
    for selected in chosen:
        time,order,pairs,edges = candidates[selected]
        mats,sigmas,indices = [],[],[]
        for a,b in pairs:
            idx = edges[tuple(sorted((a,b)))]
            indices.append(idx)
            mats.append(vis[idx] if a<b else adjoint(vis[idx]))
            sigmas.append(sig[idx] if a<b else sig[idx].T)
        mats,sigmas = np.array(mats),np.array(sigmas)
        noisy = mats[None] + sigmas[None]*(rng.normal(size=(2048,4,2,2))+
                                                    1j*rng.normal(size=(2048,4,2,2)))
        base = product(*mats)
        values = product(*(noisy[:,i] for i in range(4)))
        assert np.isfinite(values).all()
        rows.append(dict(jd=time,stations=order,cycle_list_index=int(selected),
            minimum_rho=float(rho[indices].min()), nominal=[float(base.real),float(base.imag)],
            component_excess_kurtosis=[float(kurtosis(values.real)),float(kurtosis(values.imag))],
            component_std=[float(np.std(values.real)),float(np.std(values.imag))],
            component_central68_halfwidth=[float(np.diff(np.quantile(v,[.16,.84]))[0]/2)
                                           for v in (values.real,values.imag)],
            abs_deviation_quantiles=np.quantile(np.abs(values-base),[.5,.9,.99,.999]).tolist()))
    report = dict(source=source, baseline_rows=len(vis), cycles=len(candidates),
        singular_value_to_noise_rms_quantiles=np.quantile(rho,[0,.1,.5,.9,1]).tolist(),
        baselines_rho_above_3=int((rho>3).sum()), sampled_cycles=rows,
        seed=20260925, draws_per_cycle=2048,
        assumptions=['Independent circular complex thermal noise per visibility element.',
                     'Sigma is standard deviation of each real/imaginary component.',
                     'Observed visibilities used as plug-in means, not estimated true sky.',
                     'Two traces reuse identical noise realizations within each cycle.',
                     'Separate cycles not jointly simulated; no combined likelihood permitted.',
                     'rho is coordinate/calibration dependent, not a physical observable.',
                     'No axion model, plasma nuisance fit, averaging, or sensitivity bound.'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('source','sampled_cycles')},indent=2))
    print('Sampled cycles with component excess kurtosis > 10:',
          sum(max(r['component_excess_kurtosis'])>10 for r in rows))


if __name__ == '__main__':
    main()
