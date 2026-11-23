"""Linear gravitational boundary charge and a heat-variation support test."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm,expm_frechet
import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_heat_preparation import GAP
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-boundary-charge-v1/report.json'


def gravity_checks():
    z,e,G = s.symbols('z e G',positive=True)
    tt,tx,xx = [s.Function(n)(z) for n in ('tt','tx','xx')]
    eta = s.diag(-1,1)
    q = s.Matrix([[tt,tx],[tx,xx]])
    gamma = (eta+e*q)/z**2
    K = -z*gamma.diff(z)/2
    trace = s.trace(gamma.inv()*K)
    tau = (trace*gamma-K-gamma)/(8*s.pi*G)
    vacuum = tau.subs(e,0)
    linear = tau.diff(e).subs(e,0).applyfunc(s.simplify)
    expected = (q.diff(z)-eta*s.trace(eta*q.diff(z)))/(16*s.pi*G*z)
    # BK22: h_xx-(r/2)*partial_r h_xx; r=1/z, h_xx=q_xx/z^2.
    hxx = xx/z**2
    bk = hxx+z*s.diff(hxx,z)/2
    return dict(vacuum_stress=all(v==0 for v in vacuum),
                full_tensor=all(s.simplify(v)==0 for v in linear-expected),
                energy_flux=s.simplify(linear[0,0]-s.diff(xx,z)/(16*s.pi*G*z))==0,
                primary_translation=s.simplify(bk-s.diff(xx,z)/(2*z))==0)


def gap_heat_variation(order):
    ell = .16
    time = ell*ell/2
    b = -GAP
    nodes,weights = leggauss(order)
    u,uw = (nodes+1)*time/2,weights*time/2
    y,yw = nodes*GAP/4,weights*GAP/4
    sigma = np.exp(-1/(1-(4*y/GAP)**2))
    r = y-b
    u,v = u[:,None],time-u[:,None]
    first = np.exp(-r*r/(4*u))/np.sqrt(4*np.pi*u)
    second = np.exp(-r*r/(4*v))/np.sqrt(4*np.pi*v)
    integrand = -sigma*first*second*(r*r/(4*u*u)-1/(2*u)+r*r/(4*v*v)-1/(2*v))
    response = float(uw@integrand@yw)
    return dict(response=response,relative_to_heat=response*np.sqrt(4*np.pi*time),
                minimum_distance_squared=float((3*GAP/4)**2),two_heat_time=time*2)


def matrix_control():
    n,length = 81,2.
    dx = length/n
    y = (np.arange(n)-n//2)*dx
    eye = np.eye(n)
    lap = (np.roll(eye,1,axis=0)+np.roll(eye,-1,axis=0)-2*eye)/dx**2
    mask = np.abs(y)<GAP/4
    sigma = np.zeros(n)
    sigma[mask] = np.exp(-1/(1-(4*y[mask]/GAP)**2))
    delta = -sigma[:,None]*lap-lap*sigma[None,:]
    time,step = .16**2/2,1e-5
    analytic = expm_frechet(time*lap,time*delta,compute_expm=False)
    values = []
    for sign in (-1,1):
        factor = np.exp(-sign*step*sigma)
        values.append(expm(time*factor[:,None]*lap*factor[None,:]))
    fd = (values[1]-values[0])/(2*step)
    index = int(np.argmin(abs(y+GAP)))
    return dict(relative_error=float(np.linalg.norm(fd-analytic)/np.linalg.norm(analytic)),
                cap_diagonal=float(analytic[index,index]),endpoint=float(y[index]))


def make_report():
    coarse,fine = gap_heat_variation(64),gap_heat_variation(96)
    difference = abs(coarse['response']/fine['response']-1)
    matrix = matrix_control()
    gates = gravity_checks()
    gates.update(gap_response=fine['response']<0 and fine['minimum_distance_squared']>fine['two_heat_time'],
                 heat_quadrature=difference<1e-5,
                 metric_finite_difference=matrix['relative_error']<2e-6)
    paths = ['scripts/holographic_bulk_boundary_charge.py','scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_boundary_charge_protocol_20261013.md',
             'tests/test_holographic_bulk_boundary_charge.py',
             'data/raw/holographic-bulk-boundary-charge-v1/source.json',
             'data/raw/holographic-bulk-boundary-charge-v1/hep-th-9902121v5.pdf',
             'data/derived/holographic-bulk-boundary-charge-v1/hep-th-9902121v5.txt']
    return dict(coarse=coarse,fine=fine,heat_relative_difference=difference,matrix=matrix,
                gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
                scope='Gravity charge dictionary and nonlocal preparation-variation counterexample; not full prepared boundary energy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full boundary-charge replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
