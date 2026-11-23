"""Leading cap-state convergence in exponential energy graph norms."""
import argparse
import json

import numpy as np
from scipy.special import roots_genlaguerre,roots_chebyu,log_ndtr,gamma
from numpy.polynomial.legendre import leggauss

from holographic_bulk_heat_preparation import GAP,cap_filter
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-analytic-v1/report.json'


def scaled_leg(b,ell,energy,order=144):
    if b>-GAP or ell<=0 or np.any(np.asarray(energy)<0):
        raise ValueError('Invalid ket cap or heat scale')
    energy = np.asarray(energy)
    nodes,weights = leggauss(order)
    u = -GAP+(nodes+1)*GAP/4
    weights = weights*GAP/4
    log_full = energy*(b+GAP/2)+energy**2*ell**2/2+log_ndtr((-GAP-b-energy*ell**2)/ell)
    plateau = np.exp(log_full)
    transition = np.exp(-(u[:,None]-b)**2/(2*ell**2)+energy[None,:]*(u[:,None]+GAP/2))
    return plateau+(weights*cap_filter(u))@transition/(np.sqrt(2*np.pi)*ell)


def norms(b,ell,m,alpha,order=96,momentum=72,transition=144):
    delta = GAP-2*alpha
    if delta<=0 or m<0:
        raise ValueError('Require positive analytic margin')
    x,w = roots_genlaguerre(order,2*m+2)
    E = x/delta
    v,kv = roots_chebyu(momentum)
    f = scaled_leg(b,ell,E,transition)
    original = np.exp(E*(b+GAP/2))
    regulated = f[:,None]*np.exp(-ell**2*(E[:,None]*v[None,:])**2/2)
    difference = regulated-original[:,None]
    factor = 1/(np.pi*delta**(2*m+3))
    return dict(norm2=float(factor*np.dot(w,(regulated**2)@kv)),
                difference2=float(factor*np.dot(w,(difference**2)@kv)),
                bound=float(gamma(2*m+3)/(2*delta**(2*m+3))))


def make_report():
    rows = []
    for m in (0,1):
        for alpha in (GAP/8,GAP/4):
            for b in (-GAP,-1.5*GAP):
                samples = []
                for ell in (.02,.01,.005):
                    fine = norms(b,ell,m,alpha)
                    coarse = norms(b,ell,m,alpha,64,48,96)
                    samples.append(dict(ell=ell,**fine,
                                        refinement=abs(coarse['difference2']/fine['difference2']-1),
                                        norm_over_ell2=float(np.sqrt(fine['difference2'])/ell**2)))
                rows.append(dict(m=m,alpha=alpha,b=b,samples=samples,
                                 last_ratio=float(np.sqrt(samples[-1]['difference2']/samples[-2]['difference2']))))
    gates = dict(analytic_bound=all(s['norm2']<=s['bound'] for r in rows for s in r['samples']),
                 quadrature_refinement=max(s['refinement'] for r in rows for s in r['samples'])<1e-5,
                 quadratic_rate=max(r['last_ratio'] for r in rows)<.4,
                 finite_positive=all(np.isfinite(s['difference2']) and s['difference2']>0
                                     for r in rows for s in r['samples']))
    paths = ['scripts/holographic_bulk_cap_analytic.py','tests/test_holographic_bulk_cap_analytic.py',
             'docs/holographic_bulk_cap_analytic_protocol_20261013.md',
             'scripts/holographic_bulk_heat_preparation.py']
    return dict(rows=rows,gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Leading free cap-state energy analytic norms; not modular endpoint or gravity-order control.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap analytic replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
