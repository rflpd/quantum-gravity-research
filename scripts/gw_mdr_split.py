"""Frozen chronological KDE consistency check; no calibrated significance."""
import argparse
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.signal import fftconvolve
from scipy.stats import norm

from gw_mdr_density_audit import audit, RAW
from gw_mdr_baseline import calculate as baseline

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/gw-mdr-v1/split.json'


def summary(x,p):
    c=cumulative_trapezoid(p,x,initial=0)
    assert c[-1]>0
    c/=c[-1]
    return dict(q05_q50_q95=np.interp([.05,.5,.95],c,x).tolist(),
                probability_negative=float(np.interp(0,x,c)))


def density(grids,x):
    logp=np.zeros(len(x))
    for axis,p in grids:
        with np.errstate(divide='ignore'):
            logp+=np.log(np.interp(x,axis,p,left=0,right=0))
    p=np.exp(logp-np.max(logp))
    p/=np.trapezoid(p,x)
    lo=max(a[0] for a,p in grids); hi=min(a[-1] for a,p in grids)
    ids=np.flatnonzero((x>=lo)&(x<=hi))
    edge=max(p[ids[0]],p[ids[-1]])/p.max()
    assert edge<1e-6, 'Subset support may truncate informative density'
    return p,float(edge)


def difference(x,p1,p2):
    dx=x[1]-x[0]
    p=fftconvolve(p2,p1[::-1],mode='full')*dx
    assert p.min()>-1e-12*p.max()
    p=np.maximum(p,0)
    delta=np.arange(-len(x)+1,len(x))*dx
    return summary(delta,p)


def calculate():
    reference=baseline()
    assert reference['reference_match']
    verified=audit()
    fixed=json.loads((ROOT/'data/derived/gw-mdr-v1/density_audit.json').read_text())
    assert verified['chronological_split']==fixed['chronological_split']
    groups={k:[] for k in fixed['chronological_split']}
    with zipfile.ZipFile(RAW/'pdf.zip') as archive:
        for row in verified['rows']:
            a,p=np.loadtxt(io.BytesIO(archive.read(row['member'])))
            key=next(k for k,events in fixed['chronological_split'].items() if row['event'] in events)
            groups[key].append((a/1e-21,p*1e-21))
    limits=[(max(a[0] for a,p in g),min(a[-1] for a,p in g)) for g in groups.values()]
    lo=min(l[0] for l in limits); hi=max(l[1] for l in limits)
    results=[]
    for count in [32769,65537]:
        x=np.linspace(lo,hi,count)
        p1,e1=density(groups['O1O2'],x)
        p2,e2=density(groups['O3'],x)
        allp,_=density(groups['O1O2']+groups['O3'],x)
        recombined=p1*p2; recombined/=np.trapezoid(recombined,x)
        product_error=float(np.max(np.abs(recombined-allp))/allp.max())
        assert product_error<1e-12
        result=dict(O1O2=summary(x,p1),O3=summary(x,p2),
                    delta_O3_minus_O1O2=difference(x,p1,p2),
                    all_events=summary(x,recombined),
                    subset_edge_density_relative_to_peak=[e1,e2],
                    recombination_relative_error=product_error)
        results.append(result)
    qdiff=max(float(np.max(np.abs(np.array(results[0][k]['q05_q50_q95'])-results[1][k]['q05_q50_q95'])))
              for k in ['O1O2','O3','delta_O3_minus_O1O2','all_events'])
    assert qdiff<1e-4
    assert np.max(np.abs(np.array(results[1]['all_events']['q05_q50_q95'])-reference['result']['q05_q50_q95']))<1e-4
    gx=np.linspace(-15,15,65537)
    test=difference(gx,norm.pdf(gx,.5,1),norm.pdf(gx,-.3,1.5))
    analytic=norm.ppf([.05,.5,.95],-.8,np.sqrt(3.25))
    gaussian_error=float(np.max(np.abs(np.array(test['q05_q50_q95'])-analytic)))
    assert gaussian_error<1e-6
    return dict(source_sha256=verified['source_sha256'],unit='1e-21 peV^2',
                split=fixed['chronological_split'],results=results[1],
                maximum_grid_refinement_quantile_change=qdiff,
                gaussian_difference_max_quantile_error=gaussian_error,
                scope='Same published pipeline, fixed-prior descriptive consistency; no p-value or external holdout')


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true')
    args=parser.parse_args(); result=calculate()
    if args.check:
        assert json.loads(OUT.read_text())==result
        print('Exact chronological split replay PASS')
    else:
        OUT.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='split'},indent=2))


if __name__=='__main__':
    main()
