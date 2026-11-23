"""Challenge uniqueness of the particular finite vertical contour extension."""
import argparse
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_vertical_edge as edge

OUT=ROOT/'data/derived/holographic-bulk-vertical-prescription-v1/report.json'
ARCHIVE='data/derived/holographic-bulk-vertical-edge-v1/test_holographic_bulk_vertical_edge.pre-fix.py'


def alternate(Y,alpha,rho,order=24):
    y,b,w=edge.source_nodes(96,192)
    A=2*np.cosh(Y-y)
    x,weights=np.polynomial.legendre.leggauss(order)
    integral=np.zeros_like(b)
    for t,weight in zip((x+1)*rho/2,weights*rho/2):
        # g(A*t)*A dt = -2pi*b*t^3/(1-b*t)^2 dt.
        integral+=weight*(-2*np.pi*b*t**3/(1-b*t)**2)*alpha**4*np.exp(-alpha*A*t)
    target=np.dot(w,-6*np.pi*edge.C*b/A**4)
    result=target-edge.C*np.dot(w,integral)/2
    a=A*rho
    g=-2*np.pi*b*a**3/(A**2*(A-b*a)**2)
    gp=-2*np.pi*b*a*a*(3*A-b*a)/(A*A*(A-b*a)**3)
    difference=edge.C/2*np.dot(w,(gp*alpha**2+g*alpha**3)*np.exp(-alpha*a))
    return complex(result),complex(difference)


def make_report():
    fresh=edge.make_report()
    old=json.loads(edge.OUT.read_text())
    old_test=old['provenance']['tests/test_holographic_bulk_vertical_edge.py']
    old_archive_ok=sha(ROOT/ARCHIVE)==old_test
    # Compare every old result; only the corrected test's input hash changed.
    comparable=json.loads(json.dumps(fresh))
    comparable['provenance']['tests/test_holographic_bulk_vertical_edge.py']=old_test
    verify(old,comparable)
    p,A,b=sp.symbols('p A b',nonzero=True)
    g=-2*sp.pi*b*p**3/(A**2*(A-b*p)**2)
    f=-6*sp.pi*b*p/(A-b*p)**4
    symbolic=sp.simplify(sp.diff(g,p,2)/2-f)==0
    rows=[]
    for base in fresh['rows']:
        Y,alpha=base['Y'],base['alpha']
        target=complex(*base['target'])
        samples=[]
        for original in base['samples']:
            rho=original['rho']
            value,difference=alternate(Y,alpha,rho)
            first=complex(*original['values']['full'])
            samples.append(dict(rho=rho,value=edge.pair(value),
                finite_difference=edge.pair(value-first),edge_difference=edge.pair(difference),
                limit_error=float(abs(value-target)/abs(target)),
                difference_error=float(abs(value-first-difference)/abs(target)),
                relative_difference=float(abs(value-first)/abs(target))))
        low,_=alternate(Y,alpha,.0125,16)
        fine=complex(*samples[-1]['value'])
        rows.append(dict(Y=Y,alpha=alpha,samples=samples,refinement=float(abs(low-fine)/abs(target))))
    gates=dict(original_gates=all(fresh['gates'].values()),original_results_unchanged=True,
        archived_input_hash=old_archive_ok,symbolic_primitive=symbolic,
        independent_edge_difference=max(s['difference_error'] for r in rows for s in r['samples'])<1e-9,
        common_limit=max(r['samples'][-1]['limit_error'] for r in rows)<1e-4,
        fourth_order=all(b['limit_error']<a['limit_error']/8 or max(a['limit_error'],b['limit_error'])<1e-12
            for r in rows for a,b in zip(r['samples'][:-1],r['samples'][1:])),
        distinct_at_finite_cutoff=max(r['samples'][0]['relative_difference'] for r in rows)>1e-6,
        quadrature=max(r['refinement'] for r in rows)<1e-9)
    paths=['docs/holographic_bulk_vertical_prescription_protocol_20261013.md',
        'scripts/holographic_bulk_vertical_prescription.py','tests/test_holographic_bulk_vertical_prescription.py',
        ARCHIVE,'data/derived/holographic-bulk-vertical-edge-v1/report.json']
    return dict(original=fresh,rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Two declared extensions; shared horizon limit does not select the physical prescription.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full prescription challenge replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload+'\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__=='__main__':
    main()
