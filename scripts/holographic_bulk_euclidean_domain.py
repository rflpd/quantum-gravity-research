#!/usr/bin/env python3
"""Euclidean TT domain, boundary identity and source asymptotic controls."""

import argparse
from functools import lru_cache
import json

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-euclidean-domain-v1/report.json'


def zero(value):
    return sp.simplify(value) == 0


@lru_cache(maxsize=1)
def mode_geometry():
    z = sp.Symbol('z',positive=True)
    x,y,p = sp.symbols('x y p',real=True)
    coords = (z,x,y)
    gamma = [[[(-int(a==b)*int(c==0)-int(a==c)*int(b==0)
        +int(b==c)*int(a==0))/z for c in range(3)] for b in range(3)] for a in range(3)]
    b = sp.diag(0,z**p,-z**p)
    db = [[[sp.diff(b[j,k],coords[i])-sum(gamma[a][i][j]*b[a,k]
        +gamma[a][i][k]*b[j,a] for a in range(3))
        for k in range(3)] for j in range(3)] for i in range(3)]
    lap = sp.Matrix(3,3,lambda j,k: sp.simplify(z*z*sum(
        sp.diff(db[i][j][k],coords[i])-sum(gamma[a][i][i]*db[a][j][k]
        +gamma[a][i][j]*db[i][a][k]+gamma[a][i][k]*db[i][j][a]
        for a in range(3)) for i in range(3))))
    lb = -lap-2*b
    codazzi = [[[sp.simplify(db[i][j][k]-db[j][i][k])
        for k in range(3)] for j in range(3)] for i in range(3)]
    norm = sp.simplify(z**4*sum(v*v for v in b))
    cnorm = sp.simplify(z**6*sum(codazzi[i][j][k]**2
        for i in range(3) for j in range(3) for k in range(3)))
    contraction = sp.simplify(z**4*sum(b[j,k]*lb[j,k]
        for j in range(3) for k in range(3)))
    # Upper face has n_z=1/z and induced area z^-2 d^2x.
    face = sp.simplify(-z**3*sum(b[j,k]*codazzi[0][j][k]
        for j in range(3) for k in range(3)))
    identities = dict(traceless=zero(sp.trace(b)),
        transverse=all(zero(sum(z*z*db[i][i][k] for i in range(3))) for k in range(3)),
        operator=all(zero(lb[j,k]+p*(p+2)*b[j,k]) for j in range(3) for k in range(3)),
        norm=zero(norm-2*z**(2*p+4)),
        codazzi_norm=zero(cnorm-4*(p+1)**2*z**(2*p+4)),
        face=zero(face+2*(p+1)*z**(2*p+2)))
    rows = []
    for exponent in (-2,-1,0,sp.Rational(1,2)):
        bulk = sp.integrate(((contraction-cnorm/2-norm)/z**3).subs(p,exponent),(z,1,2))
        boundary = (face.subs(z,2)-face.subs(z,1)).subs(p,exponent)
        rows.append(dict(p=str(exponent),bulk=str(sp.simplify(bulk)),
            boundary=str(sp.simplify(boundary)),exact=zero(bulk-boundary)))
    return dict(identities=identities,slabs=rows,
        operator_eigenvalue=str(-p*(p+2)),norm_density=str(sp.simplify(norm/z**3)),
        outward_top_face=str(face))


def curvature_check():
    a,b,c,d,e = sp.symbols('a b c d e')
    tensor = sp.Matrix([[a,c,d],[c,b,e],[d,e,-a-b]])
    def riemann(up,down,i,j):
        return -int(up==i)*int(down==j)+int(up==j)*int(down==i)
    residuals = [sp.expand(sum(riemann(i,l,i,j)*tensor[l,k]
        +riemann(k,l,i,j)*tensor[i,l] for i in range(3) for l in range(3))
        +3*tensor[j,k]) for j in range(3) for k in range(3)]
    return dict(residuals=[str(v) for v in residuals],exact=all(zero(v) for v in residuals))


@lru_cache(maxsize=1)
def source_expansion():
    z = sp.Symbol('z',positive=True)
    x,y = sp.symbols('x y',real=True)
    j = sp.Function('J')(x,y)
    lap = lambda f: sp.diff(f,x,2)+sp.diff(f,y,2)
    f = sp.pi*j/(2*z)+sp.pi*z*lap(j)/8-sp.pi*z**3*sp.log(z)*lap(lap(j))/32
    residual = sp.expand(z*z*(sp.diff(f,z,2)+lap(f))-z*sp.diff(f,z)-3*f)
    expected = -sp.pi*z**5*sp.log(z)*lap(lap(lap(j)))/32
    tangential = sp.Matrix(2,2,lambda i,k: sp.diff(f,(x,y)[i],(x,y)[k])
        -int(i==k)*(sp.diff(f,z)/z+f/z**2))
    # Treat boundary jets as z-independent coefficients during radial limits.
    jets = {v:sp.Dummy() for v in tangential.atoms(sp.Derivative)}
    inverse_jets = {v:k for k,v in jets.items()}
    leading = tangential.applyfunc(lambda v: sp.simplify(
        sp.limit((z*v).xreplace(jets),z,0).xreplace(inverse_jets)))
    target = sp.Matrix(2,2,lambda i,k: sp.pi/2*(sp.diff(j,(x,y)[i],(x,y)[k])
        -sp.Rational(1,2)*int(i==k)*lap(j)))
    return dict(pde_remainder=str(sp.simplify(residual)),
        recurrence=zero(residual-expected),
        leading_hessian=[[str(leading[i,k]) for k in range(2)] for i in range(2)],
        leading_matches=all(zero(v) for v in leading-target),
        leading_trace=zero(sp.trace(leading)))


def fourier_rows():
    rows = []
    with mp.workdps(60):
        for kval in ('.7','1.3','2.1'):
            k = mp.mpf(kval)
            for zval in ('.04','.02','.01'):
                z = mp.mpf(zval)
                exact = mp.pi*k*k*z*mp.besselk(2,k*z)/4
                expansion = mp.pi/(2*z)-mp.pi*k*k*z/8+mp.pi*k**4*z**3/32*(
                    mp.mpf(3)/4-mp.euler-mp.log(k*z/2))
                scale = abs(mp.pi*k**4*z**3*mp.log(z)/32)
                rows.append(dict(k=float(k),z=float(z),exact=mp.nstr(exact,40),
                    expansion=mp.nstr(expansion,40),scaled_remainder=float(abs(exact-expansion)/scale)))
    return rows


def make_report():
    modes,curvature,expansion = mode_geometry(),curvature_check(),source_expansion()
    rows = fourier_rows()
    gates = dict(curvature=curvature['exact'],mode_identities=all(modes['identities'].values()),
        finite_boundary=all(r['exact'] for r in modes['slabs']),
        source_expansion=expansion['recurrence'] and expansion['leading_matches'] and expansion['leading_trace'],
        fourier_asymptotic=max(r['scaled_remainder'] for r in rows)<.01)
    paths = ['scripts/holographic_bulk_euclidean_domain.py',
        'tests/test_holographic_bulk_euclidean_domain.py',
        'docs/holographic_bulk_euclidean_domain_protocol_20261009.md',
        'docs/holographic_bulk_euclidean_domain_sources_20261009.md',
        'scripts/holographic_report_replay.py','scripts/entropy_remainder_bounds.py']
    return dict(schema='holographic-bulk-euclidean-domain-v1',modes=modes,curvature=curvature,
        expansion=expansion,fourier_rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(uniqueness_conditional_on_difference_domain=True,
            actual_physical_domain_established=False,existence_proved=False,
            entropy_computed=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full Euclidean-domain replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report retained')


if __name__ == '__main__':
    main()
