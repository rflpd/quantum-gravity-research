"""Numerical Kerr source with analytic metric derivatives and spectral scalar."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as cheb, legendre as leg
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/derived/sgb-scalar-fullfield-v1/report.json'
STATIC = ROOT / 'data/derived/sgb-static-metric-source-v1/report.json'
OUT = ROOT / 'data/derived/sgb-kerr-source-v1/report.json'
IDX = range(4)
PERMS = [(p,int(sp.LeviCivita(*p))) for p in itertools.permutations(IDX)]


def metric_function():
    r,u,a = sp.symbols('r u a')
    sigma = r*r+a*a*u*u
    delta = r*r-2*r+a*a
    g = sp.zeros(4)
    g[0,0] = -(1-2*r/sigma)
    g[0,3] = g[3,0] = -2*a*r*(1-u*u)/sigma
    g[1,1] = sigma/delta
    g[2,2] = sigma/(1-u*u)
    g[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
    expressions = list(g)
    for q in (r,u):
        expressions.extend(sp.diff(v,q) for v in g)
    for q in (r,u):
        for w in (r,u):
            expressions.extend(sp.diff(v,q,w) for v in g)
    return sp.lambdify((a,r,u),expressions,'numpy',cse=True)


def geometry(fn,a,r,u):
    values = np.asarray(fn(a,r,u),dtype=float)
    g = values[:16].reshape(4,4)
    gi = np.linalg.inv(g)
    dg = np.zeros((4,4,4))
    ddg = np.zeros((4,4,4,4))
    dg[1:3] = values[16:48].reshape(2,4,4)
    ddg[1:3,1:3] = values[48:].reshape(2,2,4,4)
    dgi = -np.einsum('ab,ebc,cd->ead',gi,dg,gi)
    gamma = np.zeros((4,4,4))
    dgamma = np.zeros((4,4,4,4))
    for aa,b,c in itertools.product(IDX,repeat=3):
        for d in IDX:
            h = dg[b,d,c]+dg[c,d,b]-dg[d,b,c]
            gamma[aa,b,c] += .5*gi[aa,d]*h
            for e in IDX:
                dh = ddg[e,b,d,c]+ddg[e,c,d,b]-ddg[e,d,b,c]
                dgamma[e,aa,b,c] += .5*(dgi[e,aa,d]*h+gi[aa,d]*dh)
    riemann = np.zeros((4,4,4,4))
    for aa,b,c,d in itertools.product(IDX,repeat=4):
        riemann[aa,b,c,d] = dgamma[c,aa,d,b]-dgamma[d,aa,c,b]
        riemann[aa,b,c,d] += sum(gamma[aa,c,e]*gamma[e,d,b]
                                -gamma[aa,d,e]*gamma[e,c,b] for e in IDX)
    return g,gi,gamma,riemann


def scalar_derivatives(a,r,u,coefficients):
    if a == 0:
        gradient = np.array([0,-2/r**2-4/r**3-8/r**4,0,0])
        h = np.zeros((4,4))
        h[1,1] = 4/r**3+12/r**4+32/r**5
        return gradient,h
    rp = 1+np.sqrt(1-a*a)
    x = rp/r
    derivatives = {}
    for dx,du in ((1,0),(0,1),(2,0),(1,1),(0,2)):
        value = 0.
        for ell,c in coefficients.items():
            basis = np.zeros(ell+1)
            basis[-1] = 1
            value += 2**dx*cheb.chebval(2*x-1,cheb.chebder(c,m=dx))*leg.legval(u,leg.legder(basis,m=du))
        derivatives[dx,du] = value
    gradient = np.array([0,-x/r*derivatives[1,0],derivatives[0,1],0])
    h = np.zeros((4,4))
    h[1,1] = x*x/r**2*derivatives[2,0]+2*x/r**2*derivatives[1,0]
    h[1,2] = h[2,1] = -x/r*derivatives[1,1]
    h[2,2] = derivatives[0,2]
    return gradient,h


def source(fn,a,r,u,coefficients):
    g,gi,gamma,riemann = geometry(fn,a,r,u)
    grad,partial_h = scalar_derivatives(a,r,u,coefficients)
    hessian = partial_h-np.einsum('cab,c->ab',gamma,grad)
    mixed_h = gi@hessian
    raised_r = np.einsum('db,gbij->gdij',gi,riemann)
    contraction = np.zeros((4,4))
    for (mu,lam,gam,delta),left in PERMS:
        for (nu,sigma,alpha,beta),right in PERMS:
            contraction[mu,nu] += left*right*raised_r[gam,delta,alpha,beta]*mixed_h[lam,sigma]
    aa = contraction-.5*np.trace(contraction)*np.eye(4)
    tbar = .5*np.outer(grad,gi@grad)
    sr = tbar-aa
    sg = sr-.5*np.trace(sr)*np.eye(4)
    return sg,(g,gi,gamma,riemann),float(np.einsum('ab,ab',gi,hessian))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    data = json.loads(INPUT.read_text())
    fn = metric_function()
    rvar = sp.Symbol('r')
    static = json.loads(STATIC.read_text())
    static_fn = sp.lambdify(rvar,sp.Matrix([[sp.sympify(v,locals={'r':rvar}) for v in row]
                                          for row in static['einstein_source']]),'numpy')
    rows = []
    for a,coefficients in [(0.,{})]+[(row['a'],{int(k):np.array(v) for k,v in row['coefficients128'].items()})
                                   for row in data['results']]:
        rp = 1+np.sqrt(1-a*a)
        for factor,u in ((1.2,.2),(2.,-.6),(5.,.7)):
            r = factor*rp
            sg,(g,gi,gamma,riemann),box = source(fn,a,r,u,coefficients)
            ricci = np.einsum('abad->bd',riemann)
            lower = np.einsum('ae,ebcd->abcd',g,riemann)
            upper = np.einsum('ae,bf,cg,dh,efgh->abcd',gi,gi,gi,gi,lower,optimize=True)
            invariant = float(np.sum(lower*upper))
            exact = 48*(r**6-15*a*a*r**4*u*u+15*a**4*r*r*u**4-a**6*u**6)/(r*r+a*a*u*u)**6
            assert np.max(abs(ricci)) < 1e-10
            assert abs(invariant-exact) < 1e-10
            assert abs(box+exact) < 1e-9
            static_error = float(np.max(abs(sg-static_fn(r)))) if a==0 else None
            if static_error is not None:
                assert static_error < 1e-10
            errors = []
            for step in (1e-3,5e-4,2.5e-4):
                div = np.zeros(4)
                for coordinate in (1,2):
                    h = step*(r if coordinate==1 else 1)
                    samples = []
                    for shift in (-2,-1,1,2):
                        rr = r+shift*h if coordinate==1 else r
                        uu = u+shift*h if coordinate==2 else u
                        samples.append(source(fn,a,rr,uu,coefficients)[0][:,coordinate])
                    div += (samples[0]-8*samples[1]+8*samples[2]-samples[3])/(12*h)
                for mu in IDX:
                    div[mu] += sum(gamma[nu,nu,lam]*sg[mu,lam]-gamma[lam,nu,mu]*sg[lam,nu]
                                   for nu,lam in itertools.product(IDX,repeat=2))
                errors.append(float(np.max(abs(div))))
            assert errors[-1] < 1e-7,(a,r,u,errors)
            rows.append(dict(a=a,r=r,u=u,ricci_max=float(np.max(abs(ricci))),
                             curvature_error=abs(invariant-exact),scalar_residual=abs(box+exact),
                             static_error=static_error,divergence_errors=errors,source=sg.tolist()))
    report = dict(input_sha256=hashlib.sha256(INPUT.read_bytes()).hexdigest(),
                  static_sha256=hashlib.sha256(STATIC.read_bytes()).hexdigest(),rows=rows,
                  scope='Exterior coordinate-component numerical checks; no rotating metric solution or QNM')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in row.items() if k!='source'} for row in rows],indent=2))


if __name__=='__main__':
    main()
