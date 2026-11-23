"""Static leading sGB metric with fixed ADM mass and asymptotic clock."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/derived/sgb-static-metric-source-v1/report.json'
OUT = ROOT / 'data/derived/sgb-static-metric-solution-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    raw = INPUT.read_bytes()
    source = json.loads(raw)
    t,r,u,p,z = s.symbols('t r u p z', real=True)
    clean = lambda x: s.factor(s.cancel(x))
    src = s.Matrix([[s.sympify(v,locals={'r':r}) for v in row]
                    for row in source['einstein_source']])
    f = 1-2/r
    mprime = -r*r*src[0,0]/2
    pprime = clean(r*(src[1,1]-src[0,0])/(2*f))
    primitive = s.integrate(mprime,r)
    m1 = clean(primitive-s.limit(primitive,r,s.oo))
    primitive = s.integrate(pprime,r)
    psi1 = clean(primitive-s.limit(primitive,r,s.oo))
    f1 = clean(-2*m1/r)
    assert s.limit(m1,r,s.oo)==0 and s.limit(psi1,r,s.oo)==0
    # Independent tensor construction for a general spherical metric.
    ff, pp = s.Function('F')(r), s.Function('psi')(r)
    coords = (t,r,u,p)
    metric = [-s.exp(2*pp)*ff,1/ff,r*r/(1-u*u),r*r*(1-u*u)]
    inverse = [1/v for v in metric]
    gamma = {}
    for a,b,c in itertools.product(range(4),repeat=3):
        gamma[a,b,c] = s.simplify(inverse[a]/2*(
            (s.diff(metric[a],coords[b]) if a==c else 0)
            +(s.diff(metric[a],coords[c]) if a==b else 0)
            -(s.diff(metric[b],coords[a]) if b==c else 0)))
    ricci = s.zeros(4)
    for b,d in itertools.product(range(4),repeat=2):
        value = sum(s.diff(gamma[a,d,b],coords[a])-s.diff(gamma[a,a,b],coords[d])
                    +sum(gamma[a,a,e]*gamma[e,d,b]-gamma[a,d,e]*gamma[e,a,b]
                         for e in range(4)) for a in range(4))
        ricci[b,d] = s.simplify(value)
    scalar = s.simplify(sum(inverse[i]*ricci[i,i] for i in range(4)))
    linear = s.zeros(4)
    residual = s.zeros(4)
    for b,d in itertools.product(range(4),repeat=2):
        einstein = s.simplify(ricci[b,d]*inverse[d]-(scalar/2 if b==d else 0))
        expanded = einstein.subs({ff:f+z*f1,pp:z*psi1}).doit()
        linear[b,d] = clean(s.diff(expanded,z).subs(z,0))
        residual[b,d] = clean(linear[b,d]-src[b,d])
    assert residual == s.zeros(4), residual
    horizon_shift = clean(-f1.subs(r,2)/s.diff(f,r).subs(r,2))
    kappa1 = clean((psi1.subs(r,2)*s.diff(f,r).subs(r,2)
                     +s.diff(f1,r).subs(r,2)+horizon_shift*s.diff(f,r,2).subs(r,2))/2)
    report = dict(input_sha256=hashlib.sha256(raw).hexdigest(),
        ansatz='ds2=-exp(2*zeta*psi1)*F*dt2+dr2/F+r2*dOmega2; F=1-2*(1+zeta*m1)/r',
        normalization='M_ADM=1, psi(infinity)=0; zeta=alpha^2 at M=1; only linear order retained',
        m1=str(m1), psi1=str(psi1), F1=str(f1),
        gtt1=str(clean(-f1-2*f*psi1)),
        grr1=str(clean(-f1/f**2)),
        einstein_residual=[[str(v) for v in residual.row(i)] for i in range(4)],
        horizon_radius='2 + zeta*('+str(horizon_shift)+') + O(zeta^2)',
        horizon_shift=str(horizon_shift),
        surface_gravity='1/4 + zeta*('+str(kappa1)+') + O(zeta^2)',
        scope='Static known-physics regression, no rotating solution, QNM or observation fit',
        sympy_version=s.__version__)
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
