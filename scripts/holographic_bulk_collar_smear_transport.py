"""Weyl covariance transport with a normalized collar-supported radial smear."""
import argparse
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_weyl_normal_transport as formal

OUT = ROOT/'data/derived/holographic-bulk-collar-smear-transport-v1/report.json'


class CollarWeight:
    def __init__(self, epsilon, radius, order):
        self.epsilon, self.radius, self.order = epsilon, radius, order
        self.nodes, self.weights = leggauss(order)
        self.z, self.measure = self.interval(0., radius/2)
        z, measure = self.interval(radius/2, radius)
        self.z = np.concatenate([self.z, z])
        self.measure = np.concatenate([self.measure, measure])
        self.normalization = float(self.measure@self.raw(self.z)[0])

    def interval(self, lower, upper):
        lower, upper = np.asarray(lower), np.asarray(upper)
        width = upper-lower
        return lower[..., None]+(self.nodes+1)*width[..., None]/2, self.weights*width[..., None]/2

    def raw(self, z):
        z = np.asarray(z)
        t = np.clip(2*z/self.radius-1, 0., 1.)
        cutoff = 1-10*t**3+15*t**4-6*t**5
        derivative = (-30*t**2+60*t**3-30*t**4)*2/self.radius
        exponential = np.exp(-z/self.epsilon)/self.epsilon
        return exponential*cutoff, exponential*(derivative-cutoff/self.epsilon)

    def base(self, z):
        w, derivative = self.raw(z)
        return w/self.normalization, derivative/self.normalization

    def values(self, z):
        z = np.asarray(z)
        w, derivative = self.base(z)
        tail = np.zeros_like(z)
        # Split at the cutoff join even in nested triangular integrals.
        for lower, upper in ((z, np.maximum(z, self.radius/2)),
                             (np.maximum(z, self.radius/2), np.full_like(z, self.radius))):
            nodes, weights = self.interval(lower, upper)
            tail += np.sum(weights*nodes*self.base(nodes)[0], axis=-1)
        a = z*derivative-w/2
        d = tail+z*z*w/2
        return np.stack([w, a+w, d], axis=-1)

    def covariance_matrix(self, momentum):
        z, weights = self.z, self.measure
        outer = self.values(z)
        contact = 2*np.pi*(outer.T@(weights[:, None]*outer))
        triangular = np.zeros((3, 3))
        for lower, upper in ((np.zeros_like(z), np.minimum(z, self.radius/2)),
                             (np.minimum(z, self.radius/2), z)):
            t, tw = self.interval(lower, upper)
            inner = np.sum(tw[..., None]*np.exp(-momentum*(z[:, None]-t))[..., None]*
                           self.values(t), axis=1)
            half = outer.T@(weights[:, None]*inner)
            triangular += half+half.T
        laplace = (weights*np.exp(-momentum*z))@outer
        return contact-np.pi*momentum*(triangular+np.outer(laplace, laplace)), contact


def evaluate(epsilon, radius, order, k=(.7, .2), Q=(-.3, .5)):
    weight = CollarWeight(epsilon, radius, order)
    k, Q = np.array(k), np.array(Q)
    q = k+Q
    first, contact = weight.covariance_matrix(np.linalg.norm(k))
    second, _ = weight.covariance_matrix(np.linalg.norm(q))
    value = first[0, 1]+second[0, 1]+np.dot(Q, q)*second[0, 2]-np.dot(Q, k)*first[0, 2]
    uncut = formal.analytic(k, Q, epsilon)[0]
    norm = float(weight.measure@weight.base(weight.z)[0])
    return dict(epsilon=epsilon, radius=radius, order=order, normalization=norm,
                cutoff_mass=weight.normalization, value=float(value), uncut=uncut,
                uncut_relative_difference=float(abs(value/uncut-1)),
                full_covariance=float(first[0, 0]), contact=float(contact[0, 0]),
                finite_covariance=float(first[0, 0]-contact[0, 0]))


def make_report():
    rows = []
    for radius in (.4, .8):
        for epsilon in (.08, .04, .02, .01):
            coarse, fine = evaluate(epsilon, radius, 40), evaluate(epsilon, radius, 64)
            rows.append(dict(coarse=coarse, fine=fine,
                             refinement=abs(coarse['value']/fine['value']-1)))
    gates = dict(refinement=max(r['refinement'] for r in rows)<1e-6,
                 normalization=max(abs(r['fine']['normalization']-1) for r in rows)<1e-12,
                 positive=min(r['fine']['full_covariance'] for r in rows)>0,
                 small_width_agreement=max(r['fine']['uncut_relative_difference'] for r in rows if r['fine']['epsilon']==.01)<1e-6,
                 extension_visible=max(r['fine']['uncut_relative_difference'] for r in rows)>.001)
    paths = ['scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_weyl_normal_transport.py',
             'tests/test_holographic_bulk_collar_smear_transport.py',
             'docs/holographic_bulk_collar_smear_transport_protocol_20261014.md']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Collar-supported local Weyl covariance; fixed momenta, not source-integrated renormalization.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Collar smear gates failed; report retained')
