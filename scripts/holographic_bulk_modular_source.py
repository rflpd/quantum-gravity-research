#!/usr/bin/env python3
"""Actual cylinder-preparation modular smearing, with explicit sign controls."""

import argparse
from functools import lru_cache
import json

import numpy as np

import holographic_bulk_cap_exhaustion as cap
import holographic_bulk_state_dictionary as states
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-modular-source-v1/report.json'


def source(tau,y):
    tau,y = np.broadcast_arrays(np.asarray(tau,float),np.asarray(y,float))
    if np.any(~np.isfinite(tau)) or np.any(~np.isfinite(y)):
        raise ValueError('Require finite source coordinates')
    a = cap.join.prepared.BALL
    A,B = a+1j,a-1j
    q = np.exp(y+1j*tau)
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        z = (B-q*A)/(q*B-A)
        s = abs(np.log(abs(z)))-.5
    result = np.zeros(tau.shape)
    mask = np.isfinite(s)&(s>0)&(s<2)
    zm,sm = z[mask],s[mask]
    scale = abs(4j*a*zm/((A*zm+B)*(B*zm+A)))
    result[mask] = scale*np.exp(-sm-1/sm-1/(2-sm))/(2*np.pi)
    return result


@lru_cache(maxsize=12)
def tau_rule(order):
    bounds = cap.support_bounds()
    edges = sorted([0.,np.pi,2*np.pi]+bounds['bra_tau']+bounds['ket_tau'])
    return cap.join.composite_nodes(order,edges)


def kernel(u,tau):
    u,tau = np.broadcast_arrays(np.asarray(u,float),np.asarray(tau,float))
    if np.any(~np.isfinite(u)) or np.any(~np.isfinite(tau)) or np.any((tau<=0)|(tau>=2*np.pi)):
        raise ValueError('Require real u and 0<tau<2pi')
    # Equivalent banks avoid overflow for large positive or negative u.
    z = np.exp(-abs(u)+1j*np.where(u>=0,-tau,tau))
    return z/(1-z)**2


def modular_weight(u,y,order=128):
    tau,w = tau_rule(order)
    return np.sum(kernel(np.asarray(u)[...,None],tau)*w*source(tau,y),axis=-1)


def fourier(omega,tau):
    omega,tau = np.broadcast_arrays(np.asarray(omega,float),np.asarray(tau,float))
    gap = 2*np.pi*omega
    factor = np.ones(gap.shape)
    mask = abs(gap)>1e-12
    factor[mask] = gap[mask]/np.expm1(gap[mask])
    return -factor*np.exp(omega*tau)


def source_measure(order):
    tau,tw = tau_rule(128)
    y,yw = cap.ward.legendre(order,(-cap.support_bounds()['spatial_limit'],cap.support_bounds()['spatial_limit']))
    return float(np.sum(yw[:,None]*tw*source(tau[None,:],y[:,None])))


def cylinder_measure():
    b,eta,w = cap.join.prepared.source_grid(64,128)
    a = cap.join.prepared.BALL
    plane = b+1j*eta
    q = (a+plane)/(a-plane)
    y,tau = np.log(abs(q)),np.mod(np.angle(q),2*np.pi)
    omega = a/(np.cosh(y)+np.cos(tau))
    z = (1j+plane)/(1j-plane)
    reconstructed = ((a-1j)-q*(a+1j))/(q*(a-1j)-(a+1j))
    return dict(integral=float(2*np.sum(w/omega**3)),
        inverse_map_error=float(np.max(abs(z-reconstructed))),
        reflection_error=float(np.max(abs(source(tau,y)-source(2*np.pi-tau,y)))))


def sum_rule(y,order):
    tau,tw = tau_rule(128)
    weights = tw*source(tau,y)
    mass = float(np.sum(weights))
    u,uw = cap.ward.legendre(order,(-12,12))
    interior = np.dot(uw,modular_weight(u,y))
    zminus,zplus = np.exp(-12-1j*tau),np.exp(-12+1j*tau)
    tail = np.sum(weights*(zminus/(1-zminus)+zplus/(1-zplus)))
    return dict(y=y,order=order,mass=mass,interior=pair(interior),tail=pair(tail),
        absolute_tail_bound=float(2*mass/np.expm1(12)),
        relative_error=float(abs(interior+tail+mass)/mass))


def pair(value):
    return [float(np.real(value)),float(np.imag(value))]


def log_matrix(matrix):
    eigenvectors = np.linalg.eigh(matrix)
    values,vectors = eigenvectors
    if np.min(values)<=0:
        raise ValueError('Require positive density matrix')
    return (vectors*np.log(values))@vectors.T.conj()


def matrix_control():
    p = np.array([.2,.3,.5])
    operator = np.array([[.5,.3,-.2],[.3,-.4,.25],[-.2,.25,.1]])
    operator -= np.eye(3)*np.dot(p,np.diag(operator))
    tau,w = tau_rule(128)
    weights = w*source(tau,0.)
    k = -np.log(p)
    frequency = (k[:,None]-k[None,:])/(2*np.pi)
    euclidean = np.sum(weights*np.exp(frequency[...,None]*tau),axis=-1)
    tangent = -p[:,None]*operator*euclidean
    dlog = np.empty((3,3))
    for i in range(3):
        for j in range(3):
            dlog[i,j] = 1/p[i] if i==j else (np.log(p[i])-np.log(p[j]))/(p[i]-p[j])
    derivative = -dlog*tangent
    spectral = -operator*np.sum(weights*fourier(frequency[...,None],tau),axis=-1)
    numerical = []
    for step in (.002,.001):
        delta = -(log_matrix(np.diag(p)+step*tangent)-log_matrix(np.diag(p)-step*tangent))/(2*step)
        numerical.append(dict(step=step,derivative=delta.tolist(),relative_error=relative(delta,derivative)))
    coefficient = states.bkm_coefficient(p,tangent)
    second = float(-np.trace(tangent@derivative))
    return dict(probabilities=p.tolist(),operator=operator.tolist(),tangent=tangent.tolist(),
        derivative=derivative.tolist(),spectral=spectral.tolist(),numerical=numerical,
        hermiticity=float(np.linalg.norm(tangent-tangent.T)),trace=float(abs(np.trace(tangent))),
        spectral_error=relative(spectral,derivative),wrong_sign_error=relative(-spectral,derivative),
        lambda_squared_coefficient=coefficient,second_derivative=second,
        factor_two_error=float(abs(second-2*coefficient)/abs(second)))


def relative(a,b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(b),1e-20))


def make_report():
    rows = []
    for y in (0.,.3,.8):
        for u in (0.,.5,2.,6.,12.):
            values = [modular_weight(u,y,order) for order in (48,80,128)]
            reflected = modular_weight(-u,y)
            rows.append(dict(y=y,u=u,values=[pair(v) for v in values],
                refinement=relative(values[1],values[2]),
                reality=float(abs(values[2].imag)/max(abs(values[2]),1e-20)),
                evenness=relative(reflected,values[2])))
    measures = [source_measure(n) for n in (128,192)]
    cylinder = cylinder_measure()
    sums = [sum_rule(y,n) for y in (0.,.3,.8) for n in (128,192)]
    transforms = []
    for tau in (1.2,2.1,4.5):
        for omega in (-.7,0.,.4):
            target = fourier(omega,tau)
            for n in (256,384):
                u,w = cap.ward.legendre(n,(-30,30))
                value = np.dot(w,kernel(u,tau)*np.exp(1j*omega*u))
                transforms.append(dict(tau=tau,omega=omega,order=n,value=pair(value),target=float(target),
                    relative_error=float(abs(value-target)/abs(target)),tail_bound=float(2/np.expm1(30))))
    matrix = matrix_control()
    gates = dict(source_refinement=max(r['refinement'] for r in rows)<1e-5,
        real_even=max(max(r['reality'],r['evenness']) for r in rows)<1e-10,
        conformal_measure=relative(measures[-1],cylinder['integral'])<1e-5 and relative(measures[0],measures[1])<1e-5,
        source_map=max(cylinder['inverse_map_error'],cylinder['reflection_error'])<1e-12,
        noncompact=all(abs(complex(*r['values'][-1]))>1e-12 for r in rows if r['u']==12),
        sum_rule=max(r['relative_error'] for r in sums if r['order']==192)<1e-9,
        fourier=max(r['relative_error'] for r in transforms if r['order']==384)<1e-8,
        matrix_sign=matrix['spectral_error']<1e-10 and matrix['wrong_sign_error']>1,
        matrix_controls=max(matrix['hermiticity'],matrix['trace'],matrix['factor_two_error'])<1e-12,
        matrix_log=matrix['numerical'][-1]['relative_error']<1e-6)
    paths = ['scripts/holographic_bulk_modular_source.py','tests/test_holographic_bulk_modular_source.py',
        'docs/holographic_bulk_modular_source_protocol_20261009.md',
        'scripts/holographic_bulk_cap_exhaustion.py','scripts/holographic_bulk_metric.py',
        'scripts/holographic_bulk_state_dictionary.py','scripts/holographic_report_replay.py',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-modular-source-v1',source_rows=rows,measures=measures,
        cylinder=cylinder,sum_rules=sums,fourier=transforms,matrix=matrix,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(actual_preparation=True,leading_dimension=3,action_source_sign='delta_K=-integral_m_O',
            noncompact_modular_time=True,bulk_contraction=False,qes_surface=False,
            interacting_state_map=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full modular-source replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
