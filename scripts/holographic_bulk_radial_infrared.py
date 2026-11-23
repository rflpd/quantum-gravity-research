#!/usr/bin/env python3
"""Singular-gauge Fourier and global Gaussian-packet response controls."""
from pathlib import Path
import time
import math
import numpy as np
import sympy as s
from scipy.integrate import quad
from holographic_bulk_radial_control import einstein,z,p,a,sha
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-radial-infrared-v1'
NAMES=('scripts/holographic_bulk_radial_infrared.py','scripts/holographic_bulk_radial_control.py',
       'scripts/holographic_json_records.py','docs/holographic_bulk_radial_infrared_protocol_20261024.md',
       'docs/holographic_bulk_radial_hilbert_next_20261024.md')


def error(x,y):
    return abs(x-y)/(1+abs(x)+abs(y))


def main():
    start=time.monotonic()
    before={n:sha(ROOT/n) for n in NAMES}
    OUT.mkdir(parents=True,exist_ok=False)
    C,S=s.symbols('C S',real=True)
    q=(1+a*z)*s.exp(-a*z)
    qp=s.diff(q,z)
    Q=s.Matrix([[0,0,0],[0,C,-S],[0,-S,-C]])
    R=q*Q
    kT=s.Matrix([[p*p*C*q/2,s.I*p*C*qp/2,-s.I*p*S*qp/2],
                  [s.I*p*C*qp/2,-C*a**3*z*s.exp(-a*z)/2,S*a**3*z*s.exp(-a*z)/2],
                  [-s.I*p*S*qp/2,S*a**3*z*s.exp(-a*z)/2,C*a**3*z*s.exp(-a*z)/2]])
    sigma=-C/2
    eps=(s.I*C/p,-s.I*S/p)
    corrections=[]
    for order in (2,3):
        chi=s.exp(-p*z)*sum((p*z)**j/s.factorial(j) for j in range(order+1))
        cp=s.diff(chi,z)
        H=-chi*Q
        H[0,0]=2*z*sigma*cp
        H[0,1]=H[1,0]=cp*(eps[0]-z*z*s.I*p*sigma/2)
        H[0,2]=H[2,0]=cp*eps[1]
        H[1,1]+=chi*z*z*p*p*sigma
        corrections.append(H.applyfunc(s.simplify))
    residuals=[(einstein(R)-kT).applyfunc(s.simplify)]
    residuals += [einstein(h).applyfunc(s.simplify) for h in corrections]
    symbolic={'source_and_gauge_residuals':[[str(v) for v in r] for r in residuals],
              'all_zero':all(all(x==0 for x in r) for r in residuals)}
    write(OUT/'symbolic.json',symbolic)
    stress=s.lambdify((z,a,p,C,S),kT/(8*s.pi),'numpy',cse=True)
    mats={'bare':R,'m2':R+corrections[0],'m3':R+corrections[1],
          'gauge_m2':corrections[0],'gauge_m3':corrections[1]}
    funcs={n:s.lambdify((z,a,p,C,S),m,'numpy',cse=True) for n,m in mats.items()}
    aa,bb,kappa=1.,1.7,8*math.pi
    rows=[]
    for pp in (.002,.02,.2,1.):
        for theta in (0.,math.pi/8,math.pi/4):
            cc,ss=math.cos(2*theta),math.sin(2*theta)
            bare=-aa**3*(aa+2*bb)/(kappa*(aa+bb)**2)
            boundary=(aa*aa+pp*pp*cc*cc/2)/kappa
            target=(aa*aa*bb*bb/(aa+bb)**2+pp*pp*cc*cc/2)/kappa
            vals={}
            for name,f in funcs.items():
                def integrand(zz):
                    return float(np.sum(np.conjugate(stress(zz,aa,pp,cc,ss))*f(zz,bb,pp,cc,ss)).real/zz)
                val,est=quad(integrand,0,np.inf,epsabs=2e-11,epsrel=2e-11,limit=250)
                expected=bare if name=='bare' else (boundary if name.startswith('gauge') else target)
                vals[name]={'value':val,'quad_estimate':est,'error':error(val,expected)}
            rows.append({'p':pp,'theta':theta,'epsilon_norm':1/pp,'target':target,
                         'boundary':boundary,'bare':bare,'values':vals,
                         'profile_error':error(vals['m2']['value'],vals['m3']['value'])})
    packets=[]
    for w1,w2 in ((.7,1.2),(.3,.4)):
        beta=(w1*w1+w2*w2)/2
        def radial(pp):
            angular=quad(lambda angle:(aa*aa*bb*bb/(aa+bb)**2+pp*pp*math.cos(2*angle)**2/2)/kappa,
                         0,2*math.pi,epsabs=2e-11,epsrel=2e-11,limit=250)[0]
            return pp*math.exp(-beta*pp*pp)*angular/(2*math.pi)**2
        val,est=quad(radial,0,np.inf,epsabs=2e-11,epsrel=2e-11,limit=250)
        expected=(aa*aa*bb*bb/(aa+bb)**2/(4*math.pi*beta)+1/(16*math.pi*beta*beta))/kappa
        packets.append({'w1':w1,'w2':w2,'value':val,'closed':expected,'error':error(val,expected),'quad_estimate':est})
    gates={'symbolic':symbolic['all_zero'],
           'mode_pairings':max(v['error'] for r in rows for v in r['values'].values())<2e-9,
           'profile_independence':max(r['profile_error'] for r in rows)<2e-9,
           'packet_normalization':max(r['error'] for r in packets)<2e-10,
           'singular_vector_exercised':abs(rows[0]['epsilon_norm']/rows[3]['epsilon_norm']-10)<1e-12,
           'finite_observables':all(np.isfinite(v['value']) for r in rows for v in r['values'].values()),
           'inputs_unchanged':before=={n:sha(ROOT/n) for n in NAMES}}
    write(OUT/'cases.json',{'modes':rows,'packets':packets})
    report={'inputs':before,'gates':gates,'all_pass':all(gates.values()),'mode_cases':len(rows),
            'packet_cases':len(packets),'seconds':time.monotonic()-start,'workers':1,
            'maximum_pairing_error':max(v['error'] for r in rows for v in r['values'].values()),
            'maximum_packet_error':max(r['error'] for r in packets),
            'artifacts':{f.name:sha(f) for f in sorted(OUT.glob('*.json'))},
            'scope':'Manufactured conserved anisotropic sources; Gaussian packet normalization',
            'actual_scalar_source':False,'domain_proved_by_numerics':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
