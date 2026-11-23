"""Symbolic leading boundary lifting, with an explicit nonproper gauge vector."""
import argparse
import json

import sympy as s

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_cap_boundary import source_density
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-lifting-v1/report.json'


def geometry():
    z,x,y = q = s.symbols('z x y',positive=True)
    g = s.eye(3)/z**2
    gamma = [[[(int(a==b)*int(c==0)+int(a==c)*int(b==0)-int(b==c)*int(a==0))/(-z)
               for c in range(3)] for b in range(3)] for a in range(3)]
    def hess(f):
        return s.Matrix(3,3,lambda a,b:s.diff(f,q[a],q[b])-sum(gamma[c][a][b]*s.diff(f,q[c]) for c in range(3)))
    return q,g,gamma,hess


def identities():
    q,g,gamma,hess = geometry()
    z,x,y = q
    f = s.Function('psi')(*q)
    H = hess(f)
    box = z**2*s.trace(H)
    xi = [-z*z*s.diff(f,a) for a in q]
    lie = s.Matrix(3,3,lambda a,b:sum(xi[c]*s.diff(g[a,b],q[c])+
                         g[c,b]*s.diff(xi[c],q[a])+g[a,c]*s.diff(xi[c],q[b]) for c in range(3)))
    zero = lambda v:s.simplify(v)==0
    # Direct conformal connection variation for h=2*psi*g.
    dc = [[[(int(c==b)*s.diff(f,q[a])+int(c==a)*s.diff(f,q[b])-
              g[a,b]*z*z*s.diff(f,q[c])) for b in range(3)] for a in range(3)] for c in range(3)]
    def cov(c,a,b,d):
        return s.diff(dc[c][a][b],q[d])+sum(gamma[c][d][e]*dc[e][a][b]-
                   gamma[e][d][a]*dc[c][e][b]-gamma[e][d][b]*dc[c][a][e] for e in range(3))
    dric = s.Matrix(3,3,lambda a,b:s.simplify(sum(cov(c,a,b,c)-cov(c,a,c,b) for c in range(3))))
    dr = z*z*s.trace(dric)+12*f
    E = dric-g*dr/2+4*f*g
    gates = dict(lie=all(zero(v) for v in lie+2*H),
                 conformal_equation=all(zero(v) for v in E-(-H+g*box-2*g*f)),
                 trace=zero(z*z*s.trace(2*f*g-2*H)+2*(box-3*f)))
    A,B,C,D = [s.Function(n)(x,y) for n in ('A','B','C','D')]
    jet = A/z+z*B+z*z*C+z**3*s.log(z)*D
    lift = 2*jet*g-2*hess(jet)
    def radial_limit(expr):
        # SymPy's limit collector cannot handle multivariable derivative atoms.
        atoms = sorted((a for a in expr.atoms(s.Derivative,s.Function) if not a.has(z)),key=str)
        forward = {a:s.Dummy('coefficient_'+str(i)) for i,a in enumerate(atoms)}
        backward = {v:k for k,v in forward.items()}
        return s.simplify(s.limit(expr.xreplace(forward),z,0,dir='+').xreplace(backward))
    leading = dict(tangential=[[str(radial_limit(z*lift[a,b])) for b in (1,2)] for a in (1,2)],
                   mixed=[str(radial_limit(lift[0,b])) for b in (1,2)],
                   normal=str(radial_limit(z*lift[0,0])))
    gates['leading_metric'] = all(zero(radial_limit(z*z*v)) for v in lift)
    gates['nonproper_vector'] = zero(radial_limit(-z*z*s.diff(jet,z))-A)
    constant_lift = 2*g-2*hess(s.Integer(1))
    log_lift = 2*s.log(z)/z*g-2*hess(s.log(z)/z)
    gates['negative_controls'] = (not zero(z*z*constant_lift[1,1]) and
                                  not zero(s.limit(z**3*log_lift[1,1],z,0,dir='+')))
    return gates,leading


def make_report():
    gates,leading = identities()
    coefficients = [dict(point=list(p), A=float(-s.pi*s.sqrt(2)*source_density(*p)/4))
                    for p in ((0.,-.5),(.1,-.5))]
    paths = ['scripts/holographic_bulk_cap_lifting.py','scripts/holographic_bulk_cap_boundary.py',
             'docs/holographic_bulk_cap_lifting_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_lifting.py']
    return dict(gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                leading=leading,coefficients=coefficients,provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap boundary lifting replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
