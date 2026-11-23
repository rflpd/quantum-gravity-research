"""Action-derived collar boundary relation and independent action probes."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_cap_loop import CapWeight
from holographic_bulk_cap_radial import Mode
from holographic_bulk_cap_dirichlet import coefficients
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-collar-v1/report.json'


def contraction(a,b):
    return np.trace(a,axis1=-2,axis2=-1)*np.trace(b,axis1=-2,axis2=-1)-np.einsum('...ij,...ji->...',a,b)


def action_probe(epsilon,order):
    w = .08
    a = np.array([[.02,.003],[.003,-.01]])
    b = np.array([[.04,-.006],[-.006,.03]])
    q1 = np.array([[.2,.03],[.03,-.1]])
    q3 = np.array([[.1,-.02],[-.02,.3]])
    def R(z):
        return z[...,None,None]*q1+z[...,None,None]**3*q3/3
    def Rp(z):
        return q1+z[...,None,None]**2*q3
    nodes,weights = leggauss(order)
    z = (epsilon+w)/2+(w-epsilon)*nodes/2
    weights = weights*(w-epsilon)/2
    force = -q1/z[:,None,None]+z[:,None,None]*q3
    def action(boundary):
        B = (boundary-a-R(np.array(w))+R(np.array(epsilon)))/(w*w-epsilon*epsilon)
        A = a-R(np.array(epsilon))-epsilon*epsilon*B
        q = R(z)+A+z[:,None,None]**2*B
        qp = Rp(z)+2*z[:,None,None]*B
        return float(-np.dot(weights,(contraction(qp,qp)+2*contraction(q,force))/z)/(64*np.pi))
    slope = 2*w*(b-a-R(np.array(w))+R(np.array(epsilon)))/(w*w-epsilon*epsilon)+Rp(np.array(w))
    rows = []
    for probe in (np.eye(2),np.diag([1.,-1.]),np.array([[0.,1.],[1.,0.]])):
        step = 1e-5
        measured = (action(b+step*probe)-action(b-step*probe))/(2*step)
        predicted = -float(contraction(probe,slope))/(32*np.pi*w)
        rows.append(dict(measured=measured,predicted=predicted,
                         relative=float(abs(measured-predicted)/max(abs(predicted),1e-12))))
    return dict(epsilon=epsilon,order=order,probes=rows)


def actual_modes():
    P = np.array([1.,.7])
    u = np.array([[.3,.6],[.8,-.4],[1.1,.9]])
    weights = CapWeight(P,.16,source=32).values(u)
    errors = []
    for momentum,W in zip(u,weights):
        m = Mode(np.linalg.norm(P),momentum,W,.08)
        c2,c0 = coefficients(m)
        w = .08
        b = w*w*c2+c0+m.remainder(w)
        slope = 2*w*c2+m.remainder_prime(w)
        collar = 2*b/w+m.remainder_prime(w)-2*(m.remainder(w)-m.remainder(0.))/w
        errors.append(float(np.linalg.norm(slope-collar)/max(np.linalg.norm(slope),1e-30)))
    return errors


def make_report():
    probes = [action_probe(e,n) for e in (.02,.01) for n in (64,96)]
    modes = actual_modes()
    gates = dict(action_derivative=max(p['relative'] for r in probes for p in r['probes'])<1e-7,
                 actual_mode_relation=max(modes)<1e-10)
    paths = ['scripts/holographic_bulk_cap_collar.py','tests/test_holographic_bulk_cap_collar.py',
             'docs/holographic_bulk_cap_collar_protocol_20261014.md',
             'scripts/holographic_bulk_cap_dirichlet.py','scripts/holographic_bulk_cap_radial.py',
             'scripts/holographic_bulk_cap_loop.py']
    return dict(probes=probes,mode_errors=modes,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full collar action replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
