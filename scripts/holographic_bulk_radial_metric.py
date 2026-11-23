#!/usr/bin/env python3
"""Local radial-gauge metric for the actual finite-wall scalar stress."""

import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

import holographic_bulk_wall_constraints as wall_source
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-radial-metric-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_radial_metric_protocol_20261012.md'


@lru_cache(maxsize=1)
def symbolic_checks():
    z,x,y = c = sp.symbols('z x y',positive=True)
    q = sp.Matrix([[sp.Function('a')(*c),sp.Function('b')(*c)],
                   [sp.Function('b')(*c),sp.Function('d')(*c)]])
    g = sp.eye(3)/z**2
    h = sp.zeros(3)
    h[1:3,1:3] = q/z**2
    base = [[[sp.simplify(z**2*(sp.diff(g[k,j],c[i])+sp.diff(g[k,i],c[j])-sp.diff(g[i,j],c[k]))/2)
              for j in range(3)] for i in range(3)] for k in range(3)]
    change = [[[sp.simplify(z**2*(sp.diff(h[k,j],c[i])+sp.diff(h[k,i],c[j])-sp.diff(h[i,j],c[k]))/2
                  -z**2*sum(h[k,l]*base[l][i][j] for l in range(3)))
                for j in range(3)] for i in range(3)] for k in range(3)]
    ric = sp.zeros(3)
    for a in range(3):
        for b in range(3):
            ric[a,b] = sp.simplify(sum(sp.diff(change[k][a][b],c[k])-sp.diff(change[k][a][k],c[b])
                +sum(change[k][k][l]*base[l][a][b]+base[k][k][l]*change[l][a][b]
                     -change[k][b][l]*base[l][a][k]-base[k][b][l]*change[l][a][k] for l in range(3))
                for k in range(3)))
    scalar = z**2*sp.trace(ric)+2*sp.trace(q)
    actual = ric-g*scalar/2+2*h
    trace = sp.trace(q)
    d = sum(sp.diff(q[i,j],c[i+1],c[j+1]) for i in range(2) for j in range(2))-sum(sp.diff(trace,v,2) for v in (x,y))
    expected = sp.zeros(3)
    expected[0,0] = -sp.diff(trace,z)/(2*z)-d/2
    for i in range(2):
        expected[0,i+1] = expected[i+1,0] = (sum(sp.diff(q[i,j],z,c[j+1]) for j in range(2))-sp.diff(trace,z,c[i+1]))/2
        for j in range(2):
            expected[i+1,j+1] = ((sp.diff(trace,z,2)-sp.diff(trace,z)/z)*int(i==j)
                                  -sp.diff(q[i,j],z,2)+sp.diff(q[i,j],z)/z)/2
    checks = {f'einstein_{i}{j}':sp.simplify(actual[i,j]-expected[i,j])==0 for i in range(3) for j in range(i,3)}
    t = sp.Matrix(3,3,lambda i,j:sp.Function(f'T{min(i,j)}{max(i,j)}')(*c))
    divergence = [sum(z*z*(sp.diff(t[a,b],c[a])-sum(base[k][a][a]*t[k,b]+base[k][a][b]*t[a,k] for k in range(3))) for a in range(3)) for b in range(3)]
    formula = [z*z*sum(sp.diff(t[a,b],c[a]) for a in range(3))
               +(z*(t[1,1]+t[2,2]) if b==0 else -z*t[0,b]) for b in range(3)]
    checks.update({f'divergence_{b}':sp.simplify(divergence[b]-formula[b])==0 for b in range(3)})
    checks['bianchi_z'] = sp.simplify(z*z*sum(sp.diff(expected[a,0],c[a]) for a in range(3))+z*(expected[1,1]+expected[2,2]))==0
    for i in (1,2):
        checks[f'bianchi_{i}'] = sp.simplify(z*z*sum(sp.diff(expected[a,i],c[a]) for a in range(3))-z*expected[0,i])==0
    checks['poisson'] = sp.simplify(sp.diff((x*x+y*y)**-2,x,2)+sp.diff((x*x+y*y)**-2,y,2)-16*(x*x+y*y)**-3)==0
    u = sp.symbols('u',positive=True)
    kernel = (z*z-u*u)/(2*u)
    checks['radial_kernel'] = sp.diff(kernel,z,2)-sp.diff(kernel,z)/z==0 and sp.diff(kernel,z).subs(u,z)==1 and kernel.subs(u,z)==0
    return checks


def initial_data(x,y,wall,ns,nphi):
    b,eta,w = wall_source.prepared.source_grid(ns,nphi)
    result = np.zeros((2,2))
    for sign in (-1,1):
        r = np.array([x-b,y-sign*eta])
        rho2 = np.sum(r*r,axis=0)
        result += -4*np.eye(2)*np.dot(w,rho2**-3)+24*np.einsum('in,jn,n->ij',r,r,w/rho2**4)
    return wall**2*result/(2*np.sqrt(2))


@lru_cache(maxsize=512)
def metric_jets(z,x,y,wall=.04,ns=96,nphi=192,order=24,omit_initial=False):
    # This constructor is deliberately restricted to a source-free open strip.
    if not np.all(np.isfinite([z,x,y,wall])) or wall<=0 or z<wall or abs(y)>=np.tanh(.25):
        raise ValueError('Require z>=wall>0 and observation in the source-free strip')
    p = initial_data(x,y,wall,ns,nphi)
    if omit_initial:
        p = np.zeros_like(p)
    nodes,weights = np.polynomial.legendre.leggauss(order)
    u = wall+(z-wall)*(nodes+1)/2
    weights = weights*(z-wall)/2
    sources = []
    for radius in u:
        t = wall_source.source_stress((radius,x,y),wall,ns,nphi)[1:,1:]
        sources.append(16*np.pi*(np.eye(2)*np.trace(t)-t))
    sources = np.asarray(sources)
    q = (z*z-wall*wall)*p/(2*wall)+np.einsum('n,nij->ij',weights*(z*z-u*u)/(2*u),sources)
    first = z*p/wall+np.einsum('n,nij->ij',weights*z/u,sources)
    t = wall_source.source_stress((z,x,y),wall,ns,nphi)[1:,1:]
    second = first/z+16*np.pi*(np.eye(2)*np.trace(t)-t)
    return np.array([q,first,second])


def residual(point,step,omit_initial=False):
    z,x,y = point
    def jets(dx=0,dy=0):
        return metric_jets(z,x+dx,y+dy,omit_initial=omit_initial)
    q,first,second = jets()
    offsets = (-2,-1,1,2)
    weights = (1,-8,8,-1)
    first_xy = [sum(w*jets(k*step if axis==0 else 0,k*step if axis==1 else 0)[1]
                    for k,w in zip(offsets,weights))/(12*step) for axis in range(2)]
    second_xy = [(-jets(-2*step if axis==0 else 0,-2*step if axis==1 else 0)[0]
                  +16*jets(-step if axis==0 else 0,-step if axis==1 else 0)[0]-30*q
                  +16*jets(step if axis==0 else 0,step if axis==1 else 0)[0]
                  -jets(2*step if axis==0 else 0,2*step if axis==1 else 0)[0])/(12*step**2) for axis in range(2)]
    mixed = sum(a*b*jets(i*step,j*step)[0] for i,a in zip(offsets,weights) for j,b in zip(offsets,weights))/(144*step**2)
    d = 2*mixed[0,1]-second_xy[0][1,1]-second_xy[1][0,0]
    e = np.zeros((3,3))
    e[0,0] = -np.trace(first)/(2*z)-d/2
    for i in range(2):
        e[0,i+1] = e[i+1,0] = (sum(first_xy[j][i,j] for j in range(2))-np.trace(first_xy[i]))/2
    evolution = second-first/z
    e[1:,1:] = (np.eye(2)*np.trace(evolution)-evolution)/2
    target = 8*np.pi*wall_source.source_stress(point,.04,96,192)
    return dict(einstein=e.tolist(),target=target.tolist(),relative_error=float(np.linalg.norm(e-target)/np.linalg.norm(target)))


def make_report():
    symbolic = symbolic_checks()
    rows = []
    for point in ((.08,.2,.03),(.2,-.15,.06)):
        fine = metric_jets(*point)
        source = metric_jets(*point,ns=64,nphi=128)
        radial = metric_jets(*point,order=16)
        wall = metric_jets(.04,*point[1:])
        tzz = wall_source.source_stress((.04,*point[1:]),.04,96,192)[0,0]
        expected_trace = -16*np.pi*.04*tzz
        rows.append(dict(point=point,metric_jets=fine.tolist(),
            source_refinement=float(np.linalg.norm(fine-source)/np.linalg.norm(fine)),
            radial_refinement=float(np.linalg.norm(fine-radial)/np.linalg.norm(fine)),
            wall_value=float(np.linalg.norm(wall[0])),
            wall_trace_error=float(abs(np.trace(wall[1])/expected_trace-1)),
            residuals=[residual(point,step) for step in (.001,.0005)],
            omit_initial=residual(point,.0005,True)))
    gates = dict(symbolic=all(symbolic.values()),
        source_quadrature=max(r['source_refinement'] for r in rows)<1e-7,
        radial_quadrature=max(r['radial_refinement'] for r in rows)<1e-7,
        full_einstein=all(r['residuals'][1]['relative_error']<1e-6 and
            (r['residuals'][1]['relative_error']<r['residuals'][0]['relative_error'] or
             max(a['relative_error'] for a in r['residuals'])<1e-8) for r in rows),
        initial_data_required=all(r['omit_initial']['relative_error']>1e-3 for r in rows),
        wall_data=all(r['wall_value']==0 and r['wall_trace_error']<1e-11 for r in rows))
    paths = [PROTOCOL,'scripts/holographic_bulk_radial_metric.py','tests/test_holographic_bulk_radial_metric.py',
             'scripts/holographic_bulk_wall_constraints.py','scripts/holographic_bulk_metric.py',
             'scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py']
    return dict(symbolic=symbolic,rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Local source-free strip metric with chosen wall data; not a global or physically selected response, quantum Ward identity or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full local radial-metric replay matches')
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
