"""Reproduce the published signed alpha0 KDE product, no new signal fit."""
import argparse
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.stats import norm

from gw_mdr_density_audit import audit, RAW

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/gw-mdr-v1/baseline.json'


def combine(grids, x):
    logp=np.zeros(len(x))
    for axis,p in grids:
        assert x[0]>=axis[0] and x[-1]<=axis[-1]
        values=np.interp(x,axis,p)
        with np.errstate(divide='ignore'):
            logp+=np.log(values)
    assert np.isfinite(logp).any()
    p=np.exp(logp-np.max(logp))
    cdf=cumulative_trapezoid(p,x,initial=0)
    assert cdf[-1]>0
    p/=cdf[-1]; cdf/=cdf[-1]
    return dict(q05_q50_q95=np.interp([.05,.5,.95],cdf,x).tolist(),
                probability_negative=float(np.interp(0,x,cdf)),
                edge_density_relative_to_peak=[float(p[0]/p.max()),float(p[-1]/p.max())])


def controls():
    x=np.linspace(-10,10,40001)
    grids=[(x,norm.pdf(x,1,2)),(x,norm.pdf(x,-.5,1))]
    result=combine(grids,x)
    mean=(1/4-.5)/(1/4+1)
    sigma=1/np.sqrt(1/4+1)
    error=float(np.max(np.abs(np.array(result['q05_q50_q95'])-norm.ppf([.05,.5,.95],mean,sigma))))
    assert error<1e-6
    altered=combine([(a,p*c) for (a,p),c in zip(grids[::-1],[7.,.03])],x)
    assert np.max(np.abs(np.array(altered['q05_q50_q95'])-result['q05_q50_q95']))<1e-12
    return error


def calculate():
    gaussian_error=controls()
    audited=audit()
    with zipfile.ZipFile(RAW/'pdf.zip') as archive:
        grids=[]
        for row in audited['rows']:
            x,p=np.loadtxt(io.BytesIO(archive.read(row['member'])))
            grids.append((x/1e-21,p*1e-21))
    lower=max(x[0] for x,p in grids)
    upper=min(x[-1] for x,p in grids)
    assert lower<0<upper
    knots=np.unique(np.concatenate([x[(x>=lower)&(x<=upper)] for x,p in grids]+[np.array([lower,0,upper])]))
    coarse=combine(grids,knots)
    refined=np.sort(np.concatenate([knots,(knots[1:]+knots[:-1])/2]))
    fine=combine(grids,refined)
    dq=float(np.max(np.abs(np.array(fine['q05_q50_q95'])-coarse['q05_q50_q95'])))
    dc=abs(fine['probability_negative']-coarse['probability_negative'])
    assert dq<1e-4 and dc<1e-5
    assert max(fine['edge_density_relative_to_peak'])<1e-6
    errors=dict(q05=fine['q05_q50_q95'][0]+1.63,
                q95=fine['q05_q50_q95'][2]-.41,
                probability_negative=fine['probability_negative']-.841)
    matched=abs(errors['q05'])<.02 and abs(errors['q95'])<.02 and abs(errors['probability_negative'])<.005
    return dict(source_sha256=audited['source_sha256'],events=len(grids),
                A0_unit='1e-21 peV^2', common_support=[float(lower),float(upper)],
                knots=len(knots), refined_knots=len(refined), result=fine,
                refinement_max_quantile_change=dq,refinement_CDF_change=dc,
                analytic_gaussian_max_quantile_error=gaussian_error,
                published_reference_errors=errors,reference_match=bool(matched),
                status='BASELINE_REPRODUCED' if matched else 'BASELINE_MISMATCH_NO_SPLIT_INFERENCE',
                scope='Released posterior KDE combination, not independent GR validation')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=calculate()
    if args.check:
        assert json.loads(OUT.read_text())==result
        print('Exact baseline replay PASS; status:',result['status'])
    else:
        OUT.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
