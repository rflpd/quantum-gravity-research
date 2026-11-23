#!/usr/bin/env python3
"""Independent connection-variation and Fourier-density radial controls."""
from pathlib import Path
import hashlib
import math
import time
import itertools
import numpy as np
import sympy as s
from scipy.integrate import quad
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-radial-control-v1'
NAMES=['scripts/holographic_bulk_radial_control.py',
       'scripts/holographic_json_records.py',
       'docs/holographic_bulk_radial_control_protocol_20261024.md',
       'docs/holographic_bulk_radial_hilbert_next_20261024.md',
       'docs/holographic_bulk_fg_einstein_reduction_20261024.md']
z,p,a=s.symbols('z p a',positive=True)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    return {n:sha(ROOT/n) for n in NAMES}


def einstein(H):
    """E_ab=delta(G_ab-g_ab), for a covariant h=z^-2 H exp(ipx)."""
    g=s.eye(3)/z**2
    gi=s.eye(3)*z**2
    h=H/z**2
    def back_der(q,i):
        return s.diff(q,z) if i==0 else s.S.Zero
    def der(q,i):
        return s.diff(q,z) if i==0 else (s.I*p*q if i==1 else s.S.Zero)
    gamma=[[[sum(gi[c,d]*(back_der(g[d,j],i)+back_der(g[d,i],j)-back_der(g[i,j],d))/2
                  for d in range(3)) for j in range(3)] for i in range(3)] for c in range(3)]
    cov=[[[der(h[i,j],k)-sum(gamma[d][k][i]*h[d,j]+gamma[d][k][j]*h[i,d]
                            for d in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
    dg=[[[s.simplify(sum(gi[c,d]*(cov[i][d][j]+cov[j][d][i]-cov[d][i][j])/2
                         for d in range(3))) for j in range(3)] for i in range(3)] for c in range(3)]
    dr=s.zeros(3)
    for i in range(3):
        for j in range(3):
            value=sum(der(dg[c][i][j],c)-der(dg[c][i][c],j) for c in range(3))
            value+=sum(dg[c][c][d]*gamma[d][i][j]+gamma[c][c][d]*dg[d][i][j]
                       -dg[c][j][d]*gamma[d][i][c]-gamma[c][j][d]*dg[d][i][c]
                       for c in range(3) for d in range(3))
            dr[i,j]=s.simplify(value)
    scalar=s.trace(gi*dr)+2*s.trace(gi*h)
    return (dr-g*scalar/2+2*h).applyfunc(s.simplify)


def fields():
    psi=z**2*s.exp(-a*z)
    pp=s.diff(psi,z)
    ppp=s.diff(psi,z,2)
    kT=s.Matrix([[-p*p*psi-2*pp/z-2*psi/z**2,-s.I*p*(pp+psi/z),0],
                  [-s.I*p*(pp+psi/z),ppp-2*psi/z**2,0],
                  [0,0,ppp-p*p*psi-2*psi/z**2]])
    ii=s.exp(-a*z)*(z/a+1/a**2)
    jj=s.exp(-a*z)*(z*z/a**2+3*z/a**3+3/a**4)
    R=s.diag(0,2*(psi-ii)-2*p*p*jj,2*(psi-ii))
    Q=s.diag(0,-2/a**2-6*p*p/a**4,-2/a**2)
    sigma=-1/a**2
    epsilon=-3*s.I*p/a**4
    corrections=[]
    for order in (2,3):
        chi=s.exp(-p*z)*sum((p*z)**j/s.factorial(j) for j in range(order+1))
        cp=s.diff(chi,z)
        H=s.zeros(3)
        H[0,0]=2*z*sigma*cp
        H[0,1]=H[1,0]=cp*(epsilon-z*z*s.I*p*sigma/2)
        H[1,1]=chi*(-Q[1,1]+z*z*p*p*sigma)
        H[2,2]=-chi*Q[2,2]
        corrections.append(H.applyfunc(s.simplify))
    return kT,2*psi*s.eye(3),R,Q,corrections


def error(x,y):
    return abs(x-y)/(1+abs(x)+abs(y))


def main():
    start=time.monotonic()
    before=inputs()
    OUT.mkdir(parents=True,exist_ok=False)
    kT,H0,R,Q,corr=fields()
    residuals={'conformal':einstein(H0)-kT,'radial':einstein(R)-kT,
               'gauge_m2':einstein(corr[0]),'gauge_m3':einstein(corr[1])}
    residuals={k:v.applyfunc(s.simplify) for k,v in residuals.items()}
    tangent=corr[0].copy()
    for i in range(3):
        tangent[0,i]=tangent[i,0]=0
    wrong={'boundary_subtraction_only':einstein(R-Q)-kT,
           'normal_cutoff_components_omitted':einstein(tangent)}
    wrong={k:v.applyfunc(s.simplify) for k,v in wrong.items()}
    symbolic={'residuals':{k:[str(x) for x in v] for k,v in residuals.items()},
              'wrong_controls':{k:[str(x) for x in v] for k,v in wrong.items()},
              'all_correct_zero':all(all(x==0 for x in v) for v in residuals.values()),
              'all_wrong_nonzero':all(any(x!=0 for x in v) for v in wrong.values())}
    write(OUT/'symbolic.json',symbolic)
    print('Full connection-variation symbolic checks complete.',flush=True)
    stress=s.lambdify((z,a,p),kT/(8*s.pi),'numpy',cse=True)
    matrices={'conformal':H0,'radial':R,'cutoff_m2':R+corr[0],
              'cutoff_m3':R+corr[1],'gauge_m2':corr[0],'gauge_m3':corr[1]}
    functions={name:s.lambdify((z,a,p),mat,'numpy',cse=True) for name,mat in matrices.items()}
    rows=[]
    for aa,bb,pp in itertools.product((.7,1.3,2.1),(.7,1.3,2.1),(.2,1.,2.4)):
        target=-12/(8*math.pi)*(aa*aa+4*aa*bb+bb*bb+2*pp*pp)/(aa+bb)**4
        boundary=-12/(8*math.pi*bb*bb)-18*pp*pp/(8*math.pi*bb**4)
        values={}
        for name,fun in functions.items():
            def integrand(zz):
                return float(np.sum(np.conjugate(stress(zz,aa,pp))*fun(zz,bb,pp)).real/zz)
            val,est=quad(integrand,0,np.inf,epsabs=2e-11,epsrel=2e-11,limit=250)
            values[name]={'value':val,'quad_estimate':est,
                          'target_error':error(val,boundary if name.startswith('gauge') else target)}
        values['radial_completed']={'value':values['radial']['value']+boundary,
                                     'target_error':error(values['radial']['value']+boundary,target)}
        rows.append({'a':aa,'b':bb,'p':pp,'target':target,'boundary':boundary,
                     'values':values,
                     'profile_difference':error(values['cutoff_m2']['value'],values['cutoff_m3']['value'])})
    lookup={(r['a'],r['b'],r['p']):r for r in rows}
    for r in rows:
        swap=lookup[r['b'],r['a'],r['p']]
        r['reciprocity_error']=max(error(r['values'][n]['value'],swap['values'][n]['value'])
                                  for n in ('radial_completed','cutoff_m2','cutoff_m3'))
    checks={n:max(r['values'][n]['target_error'] for r in rows)<2e-9
            for n in ('conformal','radial_completed','cutoff_m2','cutoff_m3','gauge_m2','gauge_m3')}
    checks.update(symbolic_correct=symbolic['all_correct_zero'],wrong_metric_controls=symbolic['all_wrong_nonzero'],
                  reciprocity=max(r['reciprocity_error'] for r in rows)<2e-9,
                  profile_independence=max(r['profile_difference'] for r in rows)<2e-9,
                  bare_radial_fails=any(r['values']['radial']['target_error']>1e-3 for r in rows),
                  frozen_inputs=inputs()==before)
    write(OUT/'cases.json',rows)
    report={'inputs':before,'checks':checks,'all_pass':all(checks.values()),'cases':len(rows),
            'max_target_errors':{n:max(r['values'][n]['target_error'] for r in rows) for n in functions},
            'max_radial_completed_error':max(r['values']['radial_completed']['target_error'] for r in rows),
            'max_reciprocity_error':max(r['reciprocity_error'] for r in rows),
            'max_profile_difference':max(r['profile_difference'] for r in rows),
            'seconds':time.monotonic()-start,'workers':1,
            'artifacts':{f.name:sha(f) for f in sorted(OUT.glob('*.json'))},
            'scope':'Complex Fourier amplitude controls; not globally L2 plane sources',
            'actual_source_response_evaluated':False,'hilbert_domain_proved_by_numerics':False,
            'modular_volume_surface_complete':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
