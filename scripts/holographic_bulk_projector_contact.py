#!/usr/bin/env python3
"""Independent algebra and actual-stress check of the lower York contact."""

import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-projector-contact-v1/report.json'


@lru_cache(maxsize=1)
def symbolic():
    t, omega, mu = sp.symbols('t omega mu', positive=True)
    rho, div = sp.symbols('rho div', real=True)
    c0 = sp.sin(omega*t)/omega
    cm = sp.sin(sp.sqrt(omega*omega+mu)*t)/sp.sqrt(omega*omega+mu)
    f = rho*sp.diff(c0-cm, t)-div*(c0-cm)
    jets = [sp.simplify(sp.diff(f, t, n).subs(t, 0)) for n in range(3)]
    j1, j2 = sp.symbols('j1 j2', real=True)
    g = sp.diag(-1, 1, 1)
    n, normal = sp.Matrix([-1, 0, 0]), sp.Matrix([rho, j1, j2])
    direct_vector = n*normal.T
    scalar_vector = rho*n*n.T
    scalar_tensor = (3*n*n.T+g)*rho/2
    q = direct_vector+scalar_vector
    p = (q+q.T-scalar_tensor).applyfunc(sp.simplify)
    expected = sp.Matrix([[-rho,-j1,-j2],[-j1,-rho/2,0],[-j2,0,-rho/2]])
    return dict(scalar_jet_residuals=[str(sp.simplify(a-b)) for a,b in zip(jets,(0,0,mu*rho))],
        contact_residuals=[str(v) for v in (p-expected).applyfunc(sp.simplify)],
        contact_trace=str(sp.simplify(sp.trace(g*p))),
        missing_direct_vector=[str(v) for v in (2*scalar_vector-scalar_tensor)[0,:]],
        missing_longitudinal_scalar=[str(v) for v in (direct_vector+direct_vector.T-scalar_tensor)[0,:]],
        normal_contact=[str(v) for v in p[0,:]])


@lru_cache(maxsize=1)
def intertwiner():
    t, z, x = coords = sp.symbols('t z x', real=True)
    g = sp.diag(-1, 1, 1)/z**2
    inv = g.inv()
    gamma = [[[sp.simplify(sum(inv[a,d]*(sp.diff(g[d,c],coords[b])+sp.diff(g[d,b],coords[c])
        -sp.diff(g[b,c],coords[d])) for d in range(3))/2) for c in range(3)]
        for b in range(3)] for a in range(3)]
    rows = []
    for f in (z*z*(1+t*x+t*t), z**3+t*z+x**4):
        grad = [sp.diff(f,c) for c in coords]
        first = [[sp.simplify(sp.diff(grad[b],coords[a])-sum(gamma[d][a][b]*grad[d]
            for d in range(3))) for b in range(3)] for a in range(3)]
        scalar_box = sp.simplify(sum(inv[a,a]*first[a][a] for a in range(3)))
        vector_box = [sp.simplify(sum(inv[a,a]*(sp.diff(first[a][b],coords[a])
            -sum(gamma[d][a][a]*first[d][b]+gamma[d][a][b]*first[a][d]
                 for d in range(3))) for a in range(3))) for b in range(3)]
        rows.append(dict(field=str(f), residuals=[str(sp.simplify(-vector_box[b]+2*grad[b]
            -sp.diff(-scalar_box+4*f,coords[b]))) for b in range(3)]))
    return rows


def contact(tau):
    g, n = np.diag([-1.,1.,1.]), np.array([-1.,0.,0.])
    normal = tau[0]
    return np.outer(n,normal)+np.outer(normal,n)+(np.outer(n,n)-g)*tau[0,0]/2


def actual(rho,y,order):
    _, _, h = probe.rindler_jet((0.,rho,y),order)
    a = rho*rho-1
    tetrad = np.array([1/np.sqrt(a),np.sqrt(a),1/rho])
    tau = 3*h*np.outer(tetrad,tetrad)/(16*np.pi*np.sqrt(2))
    p = contact(tau)
    return dict(rho=rho,y=y,order=order,stress=tau.tolist(),contact=p.tolist(),
        advanced_normal_source=(-p[0]).tolist(),normal_residual=float(np.linalg.norm(-p[0]-tau[0])),
        trace=float(-p[0,0]+p[1,1]+p[2,2]),
        stress_trace=float(-tau[0,0]+tau[1,1]+tau[2,2]))


def make_report():
    algebra, curved = symbolic(), intertwiner()
    rows, refinements = [], []
    for rho,y in ((1.8,.4),(1.95,.5),(2.1,.6)):
        coarse,fine = actual(rho,y,512),actual(rho,y,768)
        rows.append(fine)
        refinements.append(float(np.linalg.norm(np.array(coarse['stress'])-fine['stress'])
                                 /np.linalg.norm(fine['stress'])))
    gates = dict(scalar_jets=algebra['scalar_jet_residuals']==['0']*3,
        vector_intertwiner=all(r['residuals']==['0']*3 for r in curved),
        contact_tensor=algebra['contact_residuals']==['0']*9 and algebra['contact_trace']=='0',
        essential_vector=algebra['missing_direct_vector']!=algebra['normal_contact'],
        essential_longitudinal_scalar=algebra['missing_longitudinal_scalar']!=algebra['normal_contact'],
        actual_normal_block=all(r['normal_residual']<1e-12 and abs(r['trace'])<1e-12 for r in rows),
        source_refinement=max(refinements)<1e-7)
    paths=['scripts/holographic_bulk_projector_contact.py','tests/test_holographic_bulk_projector_contact.py',
        'docs/holographic_bulk_projector_contact_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py','scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-causal-projector-v1/report.json']
    return dict(schema='holographic-bulk-projector-contact-v1',algebra=algebra,curved_intertwiner=curved,
        actual=rows,refinements=refinements,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},scope=dict(conditional_common_causal_domain=True,
            isolated_lower_contact=True,actual_free_probe_stress=True,full_time_window=False,
            paper_vertex_sign_fixed=False,complete_physical_kernel=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    serialized=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full lower projector contact replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
