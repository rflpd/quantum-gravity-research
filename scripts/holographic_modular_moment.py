#!/usr/bin/env python3
"""Physical scalar modular fourth moment, with continuum-transfer scope gate."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import numpy as np

import holographic_modular_moment_sources as source
import holographic_moving_entropy as moving
import quantum_cubic_remainder as cubic

ROOT=source.ROOT
OUT=source.DERIVED/'report.json'
PROTOCOL=ROOT/'docs/holographic_modular_moment_protocol_20260930.md'
GRIDS=((192,384,40.,60.),(256,512,48.,72.))


def admissible():
    return [p for p in moving.relative.pairings(list(range(8))) if all(i//2!=j//2 for i,j in p)]


def contraction(tau, difference, plus, minus):
    angles=np.array([np.pi*tau-difference*plus/2,np.pi*tau-difference*minus/2])
    if np.any(angles<=0) or np.any(angles>=np.pi):
        raise ValueError('Outside Fourier-Laplace convergence strip')
    return float(np.prod(np.sin(angles))**-1.5)


def wick_sum(covariance):
    total=0.
    for pairs in admissible():
        term=1.
        for i,j in pairs:
            eta_i,eta_j=1-2*(i%2),1-2*(j%2)
            term*=covariance((j//2-i//2)/4,eta_j-eta_i)
        total+=term
    return float(total)


@lru_cache(maxsize=2)
def grid_data(grid):
    nw,nk,wmax,kmax=grid
    u,uw=np.polynomial.legendre.leggauss(nw)
    v,vw=np.polynomial.legendre.leggauss(nk)
    w,ww,k,kw=wmax*(u+1)/2,wmax*uw/2,kmax*v,kmax*vw
    density=moving.relative.spectral_density(1.5,w[:,None],k[None,:])
    return w,k,ww[:,None]*kw[None,:]*density


def spectral_contraction(tau,difference,plus,minus,grid):
    contraction(tau,difference,plus,minus)
    w,k,weighted=grid_data(grid)
    average,tilt=(plus+minus)/2,(minus-plus)/2
    exponent=(np.pi*(1-2*tau)+difference*average)*w[:,None]+difference*tilt*k[None,:]
    return float(2**2/(4*np.pi**2)*np.sum(weighted*2*np.cosh(exponent)))


def physical_row(time,center,radius):
    p=moving.parameters(time,center,radius)
    amplitude=(np.sin(p['plus'])*np.sin(p['minus']))**.75
    S4=wick_sum(lambda tau,e:contraction(tau,e,p['plus'],p['minus']))
    K4=amplitude**8*S4
    envelope=.5*K4**.75
    maximum=moving.parameters(time,center,.08)
    sstar=max(maximum['plus'],maximum['minus'])
    if sstar>=np.pi/4:
        raise ValueError('Uniform envelope domain fails')
    dp,dm=(center+time)**2+1,(center-time)**2+1
    constant=.5*60**.75*(4/((dp-.08**2)*(dm-.08**2)))**4.5/np.sin(np.pi/4-sstar)**9
    D2=moving.bulk(time,center,radius)
    return dict(time=time,center=center,radius=radius,plus=p['plus'],minus=p['minus'],
                S4=S4,K4=K4,remainder_envelope=envelope,uniform_constant=constant,
                uniform_envelope=constant*radius**9,D2=D2,conditional_relative_envelope=envelope/D2)


def oscillator_control(occupancy):
    radius=.08
    param=moving.parameters(.5,.7,radius)
    w,k,F=np.array([.7,1.1]),np.array([.3,-.4]),np.array([.3,.2])
    q=np.exp(-2*np.pi*w)
    L=param['average']*w+param['tilt']*k
    amplitude=(np.sin(param['plus'])*np.sin(param['minus']))**.75
    g=amplitude*F*(1-q)/np.sqrt(q)
    def covariance(tau,e):
        return float(np.sum(g*g/(1-q)*(np.exp(e*L)*q**tau+np.exp(-e*L)*q**(1-tau))))
    wick=wick_sum(covariance)
    lowering=np.diag(np.sqrt(np.arange(1,occupancy)),1)
    ops=[np.kron(lowering,np.eye(occupancy)),np.kron(np.eye(occupancy),lowering)]
    energy=(w[0]*np.arange(occupancy)[:,None]+w[1]*np.arange(occupancy)[None,:]).ravel()
    p=np.exp(-2*np.pi*energy)
    p/=p.sum()
    Y=sum(g[i]*(np.exp(L[i])*op.T+np.exp(-L[i])*op) for i,op in enumerate(ops))
    A=Y@Y.T
    A-=np.dot(p,np.diag(A))*np.eye(len(p))
    W4=A*p[:,None]**.125*p[None,:]**.125
    square=W4@W4
    direct=float(np.sum(square*square.T))
    W3=A*p[:,None]**(1/6)*p[None,:]**(1/6)
    cubic_norm=float(np.sum(np.abs(np.linalg.eigvalsh(W3))**3))
    delta=A*np.sqrt(p[:,None]*p[None,:])
    integral=cubic.cubic_integrals(np.diag(p),delta)
    return dict(occupancy=occupancy,direct_K4=direct,wick_K4=wick,
                relative_error=abs(direct/wick-1),M3=integral['M3'],
                sandwiched_bound=.5*cubic_norm,fourth_moment_bound=.5*direct**.75)


def calculate():
    param=moving.parameters(.5,.7,.08)
    controls=[]
    for tau in (.25,.5,.75):
        for difference in (-2,0,2):
            expected=contraction(tau,difference,param['plus'],param['minus'])
            values=[spectral_contraction(tau,difference,param['plus'],param['minus'],g) for g in GRIDS]
            controls.append(dict(tau=tau,difference=difference,closed=expected,quadratures=values,
                                 relative_error=max(abs(v/expected-1) for v in values)))
    oscillators=[oscillator_control(n) for n in (8,12)]
    rows=[physical_row(t,c,r) for t,c in moving.SETTINGS for r in (.08,.04,.02)]
    limiting=wick_sum(lambda tau,e:contraction(tau,e,0.,0.))
    amplitude=(np.sin(param['plus'])*np.sin(param['minus']))**.75
    normalization=amplitude**2*contraction(0.,-2,param['plus'],param['minus'])
    checks=dict(pairing_count=len(admissible())==60,zero_angle_topology=abs(limiting-1796)<1e-9,
                physical_spectral_integrals=all(r['relative_error']<1e-7 for r in controls),
                exact_normalization=abs(normalization-1)<1e-12,
                wick_matrix_agreement=all(r['relative_error']<1e-6 for r in oscillators),
                occupation_refinement=abs(oscillators[0]['direct_K4']/oscillators[1]['direct_K4']-1)<1e-6,
                finite_matrix_bound_chain=all(r['M3']<=r['sandwiched_bound']*(1+1e-9) and
                                              r['sandwiched_bound']<=r['fourth_moment_bound']*(1+1e-9) for r in oscillators),
                uniform_radius_envelope=all(r['remainder_envelope']<=r['uniform_envelope'] for r in rows))
    paths=[Path(__file__),Path(source.__file__),PROTOCOL,Path(moving.__file__),Path(cubic.__file__),
           ROOT/'data/derived/holographic-moving-entropy-v1/report.json',
           ROOT/'data/derived/quantum-cubic-remainder-v1/report.json']
    return dict(hashes={str(p.relative_to(ROOT)):source.sha(p) for p in paths},sources=source.sources(),
                checks={k:bool(v) for k,v in checks.items()},all_checks_pass=bool(all(checks.values())),
                pairing_count=len(admissible()),zero_angle_S4=limiting,normalization=normalization,
                spectral_controls=controls,oscillator_controls=oscillators,rows=rows,
                continuum_entropy_transfer_proved=False,novelty_established=False,
                limitations=['Physical continuum modular contractions, not yet a continuum entropy certificate.',
                             'A compatible regulator/state net or algebraic inequality extension remains required.',
                             'Finite matrix trace and Wick routes are by the same agent, not external replication.'])


def compare(a,b,path=''):
    if type(a)!=type(b):
        raise AssertionError('Type changed at '+path)
    if isinstance(a,dict):
        if a.keys()!=b.keys():
            raise AssertionError('Keys changed at '+path)
        for k in a:
            compare(a[k],b[k],path+'/'+k)
    elif isinstance(a,list):
        if len(a)!=len(b):
            raise AssertionError('Length changed at '+path)
        for i,(x,y) in enumerate(zip(a,b)):
            compare(x,y,path+'/'+str(i))
    elif isinstance(a,float):
        allowance=1e-9 if path.endswith('/relative_error') else 1e-24+2e-10*max(abs(a),abs(b))
        if abs(a-b)>allowance:
            raise AssertionError('Numeric drift at '+path)
    elif a!=b:
        raise AssertionError('Value changed at '+path)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen modular moment report exists')
    report=calculate()
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Modular moment numerical replay passed (not a bitwise assertion)')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(report['checks'],indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
