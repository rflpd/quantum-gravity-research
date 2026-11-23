"""Symbolic Schwarzschild check of the published sGB metric source."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/raw/metrics-high-spin-feasibility-v1/2510.05208v2.html'
OUT = ROOT / 'data/derived/sgb-static-metric-source-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    t,r,u,p = s.symbols('t r u p', real=True)
    coords = (t,r,u,p)
    f = 1-2/r
    metric = [-f,1/f,r*r/(1-u*u),r*r*(1-u*u)]
    inverse = [1/g for g in metric]
    clean = lambda x: s.factor(s.cancel(x))
    gamma = {}
    for a,b,c in itertools.product(range(4),repeat=3):
        value = inverse[a]/2*((s.diff(metric[a],coords[b]) if a==c else 0)
                    +(s.diff(metric[a],coords[c]) if a==b else 0)
                    -(s.diff(metric[b],coords[a]) if b==c else 0))
        gamma[a,b,c] = clean(value)
    riemann = {}
    for a,b,c,d in itertools.product(range(4),repeat=4):
        value = s.diff(gamma[a,d,b],coords[c])-s.diff(gamma[a,c,b],coords[d])
        value += sum(gamma[a,c,e]*gamma[e,d,b]-gamma[a,d,e]*gamma[e,c,b] for e in range(4))
        riemann[a,b,c,d] = clean(value)
    ricci = [clean(sum(riemann[a,b,a,d] for a in range(4)))
             for b,d in itertools.product(range(4),repeat=2)]
    assert all(v==0 for v in ricci)
    kretschmann = clean(sum(metric[a]*inverse[b]*inverse[c]*inverse[d]*v*v
                       for (a,b,c,d),v in riemann.items()))
    assert clean(kretschmann-48/r**6)==0
    theta = 2/r+2/r**2+s.Rational(8,3)/r**3
    gradient = [s.diff(theta,c) for c in coords]
    hessian = {(a,b):clean(s.diff(gradient[b],coords[a])
                   -sum(gamma[c,a,b]*gradient[c] for c in range(4)))
               for a,b in itertools.product(range(4),repeat=2)}
    box = clean(sum(inverse[a]*hessian[a,a] for a in range(4)))
    assert clean(box+kretschmann)==0
    # Eq11 generalized delta is the product of permutation signs, not metric epsilons.
    permutations = list(itertools.permutations(range(4)))
    contraction = s.zeros(4)
    for mu,lam,gam,delta in permutations:
        lower = s.LeviCivita(mu,lam,gam,delta)
        for nu,sigma,alpha,beta in permutations:
            value = (lower*s.LeviCivita(nu,sigma,alpha,beta)
                     *inverse[delta]*riemann[gam,delta,alpha,beta]
                     *inverse[lam]*hessian[lam,sigma])
            contraction[mu,nu] += value
    contraction = contraction.applyfunc(clean)
    aa = contraction-s.eye(4)*s.trace(contraction)/2
    tbar = s.Matrix(4,4,lambda mu,nu: gradient[mu]*inverse[nu]*gradient[nu]/2)
    ricci_source = (tbar-aa).applyfunc(clean)
    einstein_source = (ricci_source-s.eye(4)*s.trace(ricci_source)/2).applyfunc(clean)
    divergence = []
    for mu in range(4):
        div = sum(s.diff(einstein_source[mu,nu],coords[nu]) for nu in range(4))
        div += sum(gamma[nu,nu,lam]*einstein_source[mu,lam]
                   -gamma[lam,nu,mu]*einstein_source[lam,nu]
                   for nu,lam in itertools.product(range(4),repeat=2))
        divergence.append(clean(div))
    assert all(v==0 for v in divergence), divergence
    report = dict(source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        coordinates=['t','r','u=cos(theta)','phi'], units='M=1',
        action='16*pi*L=R-1/2*(grad phi)^2+alpha*phi*GB; phi=alpha*vartheta at M=1',
        scalar=str(theta), kretschmann=str(kretschmann), box_scalar=str(box),
        contraction=[[str(v) for v in contraction.row(i)] for i in range(4)],
        ricci_source=[[str(v) for v in ricci_source.row(i)] for i in range(4)],
        einstein_source=[[str(v) for v in einstein_source.row(i)] for i in range(4)],
        covariant_divergence=[str(v) for v in divergence],
        scope='Known static source normalization/conservation check, no metric solution or QNM')
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
