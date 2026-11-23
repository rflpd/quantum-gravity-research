#!/usr/bin/env python3
"""Challenge a finite-matrix Schatten-resolvent entropy remainder estimate."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad

import entropy_remainder_bounds as previous
import holographic_moving_entropy as moving

ROOT = previous.ROOT
OUT = ROOT/'data/derived/quantum-cubic-remainder-v1/report.json'
PROTOCOL = ROOT/'docs/quantum_cubic_remainder_protocol_20260930.md'


def spectral_pair(sigma, delta):
    if not np.allclose(sigma,sigma.conj().T) or not np.allclose(delta,delta.conj().T):
        raise ValueError('Hermitian matrices required')
    p, vectors = np.linalg.eigh(sigma)
    if p.min()<=0:
        raise ValueError('Faithful reference required')
    return p, vectors.conj().T@delta@vectors


def hessian(sigma, delta):
    p, d = spectral_pair(sigma,delta)
    total = 0.
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            weight = 1/y if abs(x-y)<1e-12*max(x,y) else (np.log(x)-np.log(y))/(x-y)
            total += abs(d[i,j])**2*weight
    return float(total)


def j_factor(a):
    if not 0<=a<=1:
        raise ValueError('Require 0<=a<=1')
    if a==1:
        return 1.
    return quad(lambda t:((1-t)/(1-a*t))**2,0,1,epsabs=1e-13,epsrel=1e-13)[0]


def cubic_integrals(sigma, delta, tolerance=1e-9):
    p,d = spectral_pair(sigma,delta)
    lo,hi = np.log(p.min())-28,np.log(p.max())+28
    def integrand(y, absolute):
        s = np.exp(y)
        weights = 1/np.sqrt(p+s)
        b = d*weights[:,None]*weights[None,:]
        eigen = np.linalg.eigvalsh(b)
        return float(s*np.sum(np.abs(eigen)**3 if absolute else eigen**3))
    points = np.linspace(lo,hi,max(3,int((hi-lo)/4)+1))
    totals,errors = [],[]
    for absolute in (True,False):
        pieces = [quad(lambda y:integrand(y,absolute),left,right,epsabs=1e-30,
                       epsrel=tolerance,limit=150) for left,right in zip(points[:-1],points[1:])]
        totals.append(sum(x[0] for x in pieces))
        errors.append(sum(x[1] for x in pieces))
    weighted = d/np.sqrt(p[:,None]*p[None,:])
    low = np.exp(lo)*np.sum(np.abs(np.linalg.eigvalsh(weighted))**3)
    high = np.sum(np.abs(np.linalg.eigvalsh(d))**3)/(2*np.exp(2*hi))
    return dict(M3=float(totals[0]),signed=float(totals[1]),
                quadrature_error=float(errors[0]),signed_error=float(errors[1]),
                low_tail=float(low),high_tail=float(high))


def direct_entropy(sigma, rho):
    values = np.linalg.eigvalsh(rho)
    if values.min()<-1e-14:
        raise ValueError('Nonpositive state exceeds roundoff tolerance')
    positive = values[values>0]
    entropy = np.sum(positive*np.log(positive))-np.trace(rho@previous.matrix_log(sigma)).real
    return float(entropy),float(values.min())


def control_case(dimension, mixture):
    rng = np.random.default_rng(904+dimension)
    sigma = np.diag(np.arange(1,dimension+1,dtype=float))
    sigma /= np.trace(sigma)
    raw = rng.normal(size=(dimension,dimension))+1j*rng.normal(size=(dimension,dimension))
    tau = raw@raw.conj().T
    tau /= np.trace(tau)
    delta = mixture*(tau-sigma)
    result = cubic_integrals(sigma,delta)
    tighter = cubic_integrals(sigma,delta,1e-11)
    D, smallest = direct_entropy(sigma,sigma+delta)
    d2 = hessian(sigma,delta)/2
    step = 1e-4
    derivative = (hessian(sigma+step*delta,delta)-hessian(sigma-step*delta,delta))/(2*step)
    predicted = -2*result['signed']
    return dict(dimension=dimension,mixture=mixture,D=D,D2=d2,
                remainder=abs(D-d2),bound=j_factor(mixture)*(result['M3']+result['low_tail']+result['high_tail']),
                smallest_eigenvalue=smallest,third_derivative=derivative,predicted_third=predicted,
                derivative_relative_error=abs(derivative/predicted-1),
                refinement=abs(tighter['M3']/result['M3']-1),integral=result)


def scalar_algebra_case(radius, occupancy):
    param = moving.parameters(.5,.7,radius)
    w,k,F = np.array([.7,1.1]),np.array([.3,-.4]),np.array([.3,.2])
    q = np.exp(-2*np.pi*w)
    L = param['average']*w+param['tilt']*k
    chi = -((k-w)*param['hp'].real+(k+w)*param['hm'].real)
    phi = 1.5*np.angle(param['qp']*param['qm'])
    amplitude = (np.sin(2*param['hp'].imag)*np.sin(-2*param['hm'].imag))**.75
    alpha = amplitude*F*np.exp(L+1j*(chi+phi))
    beta = -amplitude*F*np.exp(-L+1j*(chi-phi))
    u,v = (1-q)*alpha.conj(),(1-1/q)*beta
    lowering = np.diag(np.sqrt(np.arange(1,occupancy)),1)
    ops = [np.kron(lowering,np.eye(occupancy)),np.kron(np.eye(occupancy),lowering)]
    energy = (w[0]*np.arange(occupancy)[:,None]+w[1]*np.arange(occupancy)[None,:]).ravel()
    p = np.exp(-2*np.pi*energy)
    p /= p.sum()
    sigma = np.diag(p)
    X = sum(u[i]*op.T+v[i]*op for i,op in enumerate(ops))
    excited = (X*p[None,:])@X.conj().T
    norm = float(np.trace(excited).real)
    if not 0<norm<1:
        raise ValueError('No positive thermal complement for this control')
    delta = excited-norm*sigma
    rho = sigma+delta
    integral = cubic_integrals(sigma,delta)
    tighter = cubic_integrals(sigma,delta,1e-11)
    D,smallest = direct_entropy(sigma,rho)
    d2 = hessian(sigma,delta)/2
    relative = delta/np.sqrt(p[:,None]*p[None,:])
    return dict(radius=radius,occupancy=occupancy,amplitude=float(amplitude),excitation_norm=norm,
                trace_error=float(abs(np.trace(rho)-1)),hermiticity_error=float(np.linalg.norm(rho-rho.conj().T)),
                smallest_eigenvalue=smallest,relative_operator_norm=float(np.max(np.abs(np.linalg.eigvalsh(relative)))),
                D=D,D2=d2,remainder=abs(D-d2),resolved=bool(abs(D-d2)>1e-13),
                bound=j_factor(norm)*(integral['M3']+integral['low_tail']+integral['high_tail']),
                M3_over_radius9=integral['M3']/radius**9,
                refinement=abs(tighter['M3']/integral['M3']-1),integral=integral)


def calculate():
    controls = [control_case(d,x) for d in (2,3,5) for x in (.1,.5,.9)]
    scalar = [scalar_algebra_case(r,n) for n in (4,6,8) for r in (.08,.04,.02)]
    sigma,delta = np.diag([.3,.7]),np.diag([.02,-.02])
    commuting = cubic_integrals(sigma,delta)['M3']
    expected = .02**3/2*(1/.3**2+1/.7**2)
    endpoint_sigma = np.eye(2)/2
    pure = np.array([[.5,.5j],[-.5j,.5]])
    endpoint_delta = pure-endpoint_sigma
    endpoint_D,_ = direct_entropy(endpoint_sigma,pure)
    endpoint_D2 = hessian(endpoint_sigma,endpoint_delta)/2
    endpoint_M3 = cubic_integrals(endpoint_sigma,endpoint_delta)['M3']
    checks = dict(
        commuting_formula=abs(commuting/expected-1)<1e-9,
        matrix_enclosures=all(r['remainder']<=r['bound']+2e-11 for r in controls),
        third_derivative_identity=all(r['derivative_relative_error']<2e-6 for r in controls),
        quadrature_refinement=all(r['refinement']<2e-6 for r in controls+scalar),
        scalar_states=all(r['trace_error']<1e-12 and r['hermiticity_error']<1e-12 and
                          r['smallest_eigenvalue']>=-1e-14 for r in scalar),
        scalar_enclosures=all(r['remainder']<=r['bound']+2e-11 for r in scalar),
        scalar_remainders_resolved=all(r['resolved'] for r in scalar),
        singular_endpoint=abs(endpoint_D-endpoint_D2)<=endpoint_M3+1e-12,
    )
    dependencies = [Path(__file__),PROTOCOL,Path(previous.__file__),Path(moving.__file__),
                    ROOT/'data/derived/entropy-remainder-bounds-v1/report.json',
                    ROOT/'data/derived/holographic-moving-entropy-v1/report.json']
    return dict(hashes={str(p.relative_to(ROOT)):previous.sha(p) for p in dependencies},
                checks={k:bool(v) for k,v in checks.items()},all_checks_pass=bool(all(checks.values())),
                controls=controls,scalar_algebra_controls=scalar,
                commuting=dict(numerical=commuting,exact=expected),
                singular_endpoint=dict(D=endpoint_D,D2=endpoint_D2,M3=endpoint_M3),
                continuum_bound_proved=False,physical_frequency_discretization=False,novelty_established=False,
                limitations=['Working finite-matrix proof uses standard tools; not externally reviewed.',
                             'Scalar controls preserve mode algebra but arbitrary F are not wave packets.',
                             'Adaptive errors are estimates, not rigorous intervals; endpoint tails are analytic.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen report already exists')
    report = calculate()
    serialized = json.dumps(report,indent=2,allow_nan=False)+'\n'
    if args.verify:
        if OUT.read_text()!=serialized:
            raise AssertionError('Cubic remainder replay differs')
        print('Exact cubic remainder replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(json.dumps(report['checks'],indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
