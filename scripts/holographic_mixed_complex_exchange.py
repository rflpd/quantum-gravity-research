#!/usr/bin/env python3
"""Branch-preserving adapter to existing tree exchange; six source probes."""
import argparse
import cmath
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time
import traceback

import numpy as np
import holographic_mellin_inverse as old

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-mixed-complex-exchange-v1'
D=1.5
R=math.tan(math.pi/8)
TUPLES=(((.2,.1),(.7,1.2),(1.1,2.4),(1.6,4.0)),
        ((.4,.8),(.9,3.1),(1.3,5.2),(1.8,2.0)))
GRIDS={'base':dict(count=512,step=.04,cutoff=10.,contour=.25),
       'refined':dict(count=1024,step=.03,cutoff=12.,contour=.25),
       'shifted':dict(count=512,step=.04,cutoff=10.,contour=.30)}
THREAD_KEYS=('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS')


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def pair(z): return [float(complex(z).real),float(complex(z).imag)]
def zvalue(p): return complex(*p)
def relative(a,b): return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-300))


def dump(p,data):
    with p.open('x') as f:
        json.dump(data,f,indent=2,allow_nan=False)
        f.write('\n')


def inputs():
    prior=ROOT/'data/derived/holographic-moving-interaction-v2/report.json'
    for p,s in json.loads(prior.read_text())['hashes'].items():
        if sha(ROOT/p)!=s: raise ValueError('Historical source changed: '+p)
    names=['scripts/holographic_mixed_complex_exchange.py',
           'docs/holographic_mixed_complex_exchange_protocol_20261024.md',
           'docs/holographic_mixed_interacting_contour_review_20261024.md',
           'docs/holographic_mixed_global_module_20261024.md',
           'scripts/holographic_mellin_inverse.py',
           'data/derived/holographic-mellin-inverse-v1/report.json',
           str(prior.relative_to(ROOT))]
    return {p:sha(ROOT/p) for p in names}


def log_domain(lu,lv):
    if not all(math.isfinite(v) for z in (lu,lv) for v in (complex(z).real,complex(z).imag)):
        raise ValueError('Finite continued logarithms required')
    if max(abs(complex(z).imag) for z in (lu,lv,lu-lv))>=2*math.pi:
        raise ValueError('Outside the reviewed Mellin log-phase tube')


def pole(L):
    if abs(L)<1e-3:
        return 2*D*D*(L**2/6-L**4/360+L**6/15120-L**8/604800)
    return 2*D*D*(L/cmath.tanh(L/2)-2)


def seed(lu,lv,settings,scalar=False):
    log_domain(lu,lv)
    freq,base=old.kernel(**settings)
    left=np.exp(1j*freq*lu)
    right=np.exp(1j*freq*(lu-lv))
    if scalar:
        terms=(base*left[:,None]*right[None,:]).ravel()
        integral=complex(math.fsum(float(v.real) for v in terms),
                         math.fsum(float(v.imag) for v in terms))
    else:
        integral=np.einsum('i,ij,j->',left,base,right)
    return complex(cmath.exp(settings['contour']*(2*lu-lv))*integral+pole(lv))


def full(lu,lv,settings,scalar=False):
    log_domain(lu,lv)
    vals=np.asarray([seed(lu,lv,settings,scalar),
        cmath.exp(D*(lu-lv))*seed(lv,lu,settings,scalar),
        cmath.exp(D*lu)*seed(-lu,lv-lu,settings,scalar)],dtype=complex)
    return vals,complex(np.sum(vals))


def geometry(index,s):
    zeta=np.asarray([cmath.exp(-1-t+1j*phi) for t,phi in TUPLES[index]])
    w=1j*(zeta-1)/(zeta+1)
    eta=(R+w)/(R-w)
    u=np.log(abs(eta)); theta=-np.angle(eta)
    ang=np.asarray([math.pi+theta[0],math.pi-theta[1],theta[2],-theta[3]])
    flow=np.asarray([1.,1.,0.,0.]); sigma=2*math.pi*s
    x0=np.exp(u+1j*ang); y0=np.exp(u-1j*ang)
    x=x0*np.exp(sigma*flow); y=y0*np.exp(-sigma*flow)
    thermal=ang-1j*sigma*flow
    pairs=((0,1),(2,3),(0,2),(1,3),(0,3),(1,2))
    den=np.asarray([2*(np.cosh(u[a]-u[b])-np.cos(thermal[a]-thermal[b])) for a,b in pairs])
    chiral=np.asarray([(x[a]-x[b])*(y[a]-y[b])/math.exp(u[a]+u[b]) for a,b in pairs])
    ell=np.log(den)
    S=ell[0]+ell[1]; A=ell[2]+ell[3]; B=ell[4]+ell[5]
    lu,lv=complex(S-A),complex(B-A)
    cross=lambda q:(q[0]-q[1])*(q[2]-q[3])/((q[0]-q[2])*(q[1]-q[3]))
    zp,zm=cross(x),cross(y)
    inv=np.asarray([zp*zm,(1-zp)*(1-zm)])
    via=np.asarray([cmath.exp(lu),cmath.exp(lv)])
    wick=cmath.exp(-D*S)+cmath.exp(-D*A)+cmath.exp(-D*B)
    norm=cmath.exp(-D*S)*(1+cmath.exp(D*lu)+cmath.exp(D*(lu-lv)))
    m=math.tanh(.5)
    delta=math.atan(m*(m*m-R*R)/(2*R))
    epsilon=math.atan(2*R*m/(m**-2-R*R))
    ustar=math.log((R+1/m)/m)
    astar=math.pi-2*delta-2*epsilon; bstar=math.pi-2*delta
    phase_gap=2*math.pi-max(abs(lu.imag),abs(lv.imag),abs((lu-lv).imag))
    log_domain(lu,lv)
    flow_error=max(relative(x/x0,np.exp(sigma*flow)),relative(y/y0,np.exp(-sigma*flow)))
    wrong=relative(np.exp(sigma*flow),np.exp(-sigma*flow)) if s else None
    bounds_ok=bool(np.all(theta>=math.pi/2+delta) and np.all(theta<=math.pi-epsilon)
        and np.all(abs(u)<=ustar) and abs(A.imag)<=astar+1e-13 and abs(B.imag)<=bstar+1e-13
        and np.all(abs(den[:2])>=4*math.sin(epsilon)**2) and np.all(abs(den[2:4])>=2)
        and np.all(abs(den[4:])>=4*math.sin(delta)**2) and phase_gap>=4*delta+2*epsilon-1e-13)
    row={'tuple':index,'s':s,'flow_error':flow_error,'cross_ratio_error':relative(inv,via),
         'denominator_error':relative(den,chiral),'wick_error':relative(wick,norm),
         'support_and_phase_bounds':bounds_ok,'wrong_flow_error':wrong,'phase_gap':phase_gap}
    arrays={'u':u,'theta':theta,'x':x,'x_tilde':y,'denominators':den,
            'individual_logs':ell,'logs':np.asarray([lu,lv]),'cross_ratios':np.asarray([zp,zm]),
            'prefactor':np.asarray(cmath.exp(-D*S))}
    return row,arrays


def case(job):
    i,s,label=job
    row,arrays=geometry(i,s)
    settings=GRIDS[label]
    lu,lv=arrays['logs']
    channels,value=full(lu,lv,settings)
    _,crossed=full(lv,lu,settings)
    row.update(grid=label,F1=pair(value),prefactored_F1=pair(complex(arrays['prefactor'])*value),
        crossing_error=abs(value-cmath.exp(D*(lu-lv))*crossed))
    if s==0:
        U,V=cmath.exp(lu),cmath.exp(lv)
        if max(abs(U.imag),abs(V.imag))>1e-12: raise ValueError('Euclidean invariants unexpectedly complex')
        U,V=U.real,V.real
        real=(old.single_exchange(U,V,**settings)['total']+(U/V)**D*old.single_exchange(V,U,**settings)['total']
              +U**D*old.single_exchange(1/U,V/U,**settings)['total'])
        row['old_real_error']=abs(value-real)
    arrays['channels']=channels
    return row,arrays


def run(directory,workers):
    if not 1<=workers<=32 or any(os.environ.get(k)!='1' for k in THREAD_KEYS):
        raise ValueError('Use1..32workers, six numerical-library thread variables1')
    frozen=inputs(); directory.mkdir(parents=True,exist_ok=False); start=time.monotonic()
    try:
        pre=[geometry(i,s)[0] for i in range(2) for s in (0.,.3,-.3)]
        gg={'raw_flow':max(r['flow_error'] for r in pre)<1e-12,
            'cross_ratios':max(r['cross_ratio_error'] for r in pre)<1e-11,
            'denominators':max(r['denominator_error'] for r in pre)<1e-11,
            'wick_prefactors':max(r['wick_error'] for r in pre)<1e-11,
            'bounds':all(r['support_and_phase_bounds'] for r in pre),
            'wrong_flow_rejected':all(r['wrong_flow_error']>1e-3 for r in pre if r['s'])}
        dump(directory/'geometry.json',{'rows':pre,'gates':gg,'all_pass':all(gg.values())})
        if not all(gg.values()): raise ValueError('Geometry gate failed before interacting calculation')
        jobs=[(i,s,label) for i in range(2) for s in (0.,.3,-.3) for label in GRIDS]
        rows=[]
        with ProcessPoolExecutor(max_workers=min(workers,len(jobs)),mp_context=multiprocessing.get_context('spawn')) as pool:
            for row,arrays in pool.map(case,jobs):
                p=directory/f"tuple{row['tuple']}-s{row['s']}-{row['grid']}.npz"
                np.savez_compressed(p,**arrays); row.update(file=p.name,sha256=sha(p)); rows.append(row)
        look={(r['tuple'],r['s'],r['grid']):r for r in rows}
        changes=[abs(zvalue(look[i,s,'base']['F1'])-zvalue(look[i,s,g]['F1']))
                 for i in range(2) for s in (0.,.3,-.3) for g in ('refined','shifted')]
        conjugacy=[abs(zvalue(look[i,.3,g]['F1']).conjugate()-zvalue(look[i,-.3,g]['F1'])) for i in range(2) for g in GRIDS]
        z=.3
        _,primary=full(complex(math.log(z*z)),complex(math.log((1-z)**2)),GRIDS['base'])
        prior=json.loads((ROOT/'data/derived/holographic-mellin-inverse-v1/report.json').read_text())
        target=next(r['total'] for r in prior['rows'] if r['z']==z)
        rejection=False
        try: full(2j*math.pi,0j,GRIDS['base'])
        except ValueError: rejection=True
        gates={**gg,'grid_and_contour':max(changes)<1e-8,'conjugacy':max(conjugacy)<1e-10,
            'Euclidean_reality':max(abs(zvalue(r['F1']).imag) for r in rows if r['s']==0)<1e-10,
            'old_positive_seed':max(r.get('old_real_error',0.) for r in rows)<2e-9,
            'crossing':max(r['crossing_error'] for r in rows)<1e-8,
            'nonzero_imaginary_retained':max(abs(zvalue(r['F1']).imag) for r in rows if r['s'])>1e-5,
            'primary_regression':abs(primary-target)<2e-9,'invalid_phase_rejected':rejection,
            'inputs_unchanged':inputs()==frozen}
        report={'schema':1,'scope':'Six actual four-leg pointwise tree F1 probes, not a smeared entropy',
            'inputs':frozen,'workers':min(workers,len(jobs)),'grids':GRIDS,'cases':rows,
            'max_grid_or_contour_change':max(changes),'max_conjugacy_error':max(conjugacy),
            'primary_regression_error':abs(primary-target),'gates':gates,'all_pass':all(gates.values()),
            'seconds':time.monotonic()-start,'complex_error_certified':False,
            'smeared_Q1_computed':False,'independent_bulk_entropy_computed':False}
        dump(directory/'report.json',report)
        print(json.dumps({k:report[k] for k in ('all_pass','gates','seconds','max_grid_or_contour_change','max_conjugacy_error')}))
        print(json.dumps([{'tuple':r['tuple'],'s':r['s'],'F1':r['F1']} for r in rows if r['grid']=='refined']))
        return 0 if report['all_pass'] else 2
    except Exception:
        (directory/'failure.txt').write_text(traceback.format_exc()); raise


def replay(directory):
    p=directory/'report.json'; report=json.loads(p.read_text())
    row=next(r for r in report['cases'] if r['tuple']==0 and r['s']==.3 and r['grid']=='base')
    with np.load(directory/row['file']) as a:
        channels,_=full(*a['logs'],GRIDS['base'],scalar=True)
        error=float(np.max(abs(channels-a['channels'])))
    gates={'scalar_complex_inverse':error<5e-12,'inputs_unchanged':inputs()==report['inputs'],
           'case_hashes':all(sha(directory/r['file'])==r['sha256'] for r in report['cases'])}
    receipt={'report_sha256':sha(p),'max_channel_error':error,'gates':gates,'all_pass':all(gates.values())}
    dump(directory/'replay.json',receipt); print(json.dumps(receipt))
    return 0 if receipt['all_pass'] else 2


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=OUT); p.add_argument('--workers',type=int,default=32)
    p.add_argument('--replay',action='store_true'); a=p.parse_args()
    raise SystemExit(replay(a.output) if a.replay else run(a.output,a.workers))
