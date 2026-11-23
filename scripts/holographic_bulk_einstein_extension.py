"""Linear finite-conversion extension and sourced Einstein-residual control."""
import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-einstein-extension-v1/report.json'


@lru_cache(maxsize=1)
def algebra():
    z,x,y,C,L = sp.symbols('z x y C L',positive=True)
    F = z**3/(z*z+x*x+y*y)**3
    lapF = sp.diff(F,x,2)+sp.diff(F,y,2)
    normal = -C*(z*z*sp.diff(F,z,2)+z*sp.diff(F,z)-F)/2
    divergence = C*z*z*(z*sp.diff(lapF,z)+lapF)/2
    lapnormal = sp.diff(normal,x,2)+sp.diff(normal,y,2)
    kernel = (5*normal/(96*sp.pi*z**3)+(6*L+7)*divergence/(384*sp.pi*z**3)
              +(2*L-3)*lapnormal/(256*sp.pi*z))
    axial = [sp.simplify(v.subs({x:0,y:0})) for v in (normal,divergence,lapnormal,kernel)]
    en,tr,dtr,div,lap = sp.symbols('en tr dtr div lap')
    original = ((5*(en-tr)+(3*L-7)*(-2*tr))/(96*sp.pi*z**3)
                +(L-sp.Rational(11,6))*(-2*dtr)/(64*sp.pi*z**3)
                +(6*L+7)*div/(384*sp.pi*z**3)+(2*L-3)*lap/(256*sp.pi*z))
    target = ((5*en+(9-6*L)*tr)/(96*sp.pi*z**3)
              -(L-sp.Rational(11,6))*dtr/(32*sp.pi*z**3)
              +(6*L+7)*div/(384*sp.pi*z**3)+(2*L-3)*lap/(256*sp.pi*z))
    expected = [-4*C/z**3,24*C/z**3,144*C/z**5,C*(36*L-35)/(24*sp.pi*z**6)]
    p,omega = sp.symbols('p omega')
    graph_difference = (2*L-3)*z*(-p*p)*(2*p*p*omega)/(512*sp.pi)
    checks = dict(einstein_rewrite=sp.simplify(original-target)==0,
                  vacuum_zero=target.subs({en:0,tr:0,dtr:0,div:0,lap:0})==0,
                  axial_control=all(sp.simplify(a-b)==0 for a,b in zip(axial,expected)),
                  graph_shift=sp.simplify(graph_difference+(2*L-3)*z*p**4*omega/(256*sp.pi))==0)
    value = kernel.subs({C:3/sp.sqrt(2),L:sp.log(2)+sp.EulerGamma/2})
    return checks, [str(a) for a in axial], sp.lambdify((z,x,y),value,'numpy')


def actual(z,order):
    _,_,kernel = algebra()
    bx,eta,w = prepared.source_grid(order,2*order)
    return float(np.dot(w,kernel(z,.1-bx,-eta)+kernel(z,.1-bx,eta)))


def make_report():
    checks, axial, _ = algebra()
    rows = [dict(z=z,coarse=actual(z,32),fine=actual(z,48)) for z in (.08,.16,.32)]
    refinement = max(abs(r['coarse']/r['fine']-1) for r in rows)
    checks.update(source_refinement=refinement<1e-4,
                  sourced_nonzero=max(abs(r['fine']) for r in rows)>1e-8)
    paths = ['scripts/holographic_bulk_einstein_extension.py',
             'tests/test_holographic_bulk_einstein_extension.py',
             'docs/holographic_bulk_einstein_extension_protocol_20261013.md',
             'scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_nonuniform_finite_argument_20261013.md']
    return dict(axial=axial,rows=rows,source_refinement=refinement,
                gates={k:bool(v) for k,v in checks.items()},all_gates_pass=bool(all(checks.values())),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Linear conversion representative diagnostic, not physical scheme selection or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full Einstein extension replay matches')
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
