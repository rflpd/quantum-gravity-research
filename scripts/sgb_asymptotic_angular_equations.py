"""Linear Einstein asymptotic equations with angular-dependent coefficients."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-asymptotic-angular-equations-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    r,u = s.symbols('r u',positive=True)
    c,d,e,t = [s.Function(name)(u) for name in ('c','d','e','t')]
    f = 1-2/r
    g = s.diag(-f,1/f,r*r/(1-u*u),r*r*(1-u*u))
    gi = g.inv()
    h = s.diag(t/r,(c+d/r)/f,r*r/(1-u*u)*(c+d/r),r*r*(1-u*u)*(c+e/r))
    dgi = -gi*h*gi
    derivative = lambda expr,k:s.diff(expr,r) if k==1 else s.diff(expr,u) if k==2 else s.S.Zero
    gamma,dgamma = {},{}
    for i,j,k in itertools.product(range(4),repeat=3):
        gamma[i,j,k] = s.factor(sum(gi[i,l]*(derivative(g[l,k],j)+derivative(g[l,j],k)-derivative(g[j,k],l))
                                   for l in range(4))/2)
        dgamma[i,j,k] = s.factor(sum(
            gi[i,l]*(derivative(h[l,k],j)+derivative(h[l,j],k)-derivative(h[j,k],l))
            +dgi[i,l]*(derivative(g[l,k],j)+derivative(g[l,j],k)-derivative(g[j,k],l))
            for l in range(4))/2)
    ricci = s.zeros(4)
    for i,j in itertools.product(range(4),repeat=2):
        ricci[i,j] = s.factor(sum(derivative(dgamma[k,i,j],k)-derivative(dgamma[k,i,k],j)
            +sum(dgamma[k,k,l]*gamma[l,i,j]+gamma[k,k,l]*dgamma[l,i,j]
                 -dgamma[k,j,l]*gamma[l,i,k]-gamma[k,j,l]*dgamma[l,i,k] for l in range(4))
            for k in range(4)))
    mixed = ricci*gi
    einstein = mixed-s.trace(mixed)*s.eye(4)/2
    components = ((0,0,2),(1,1,2),(2,2,2),(3,3,2),(1,2,3),(2,1,1))
    leading = {(i,j):s.factor(s.limit(r**power*einstein[i,j],r,s.oo)) for i,j,power in components}
    constant = s.symbols('C',real=True)
    replacements = {c:constant,s.diff(c,u):0,s.diff(c,u,2):0,
                    d:-constant,s.diff(d,u):0,s.diff(d,u,2):0}
    assert all(s.simplify(expr.xreplace(replacements))==0 for expr in leading.values())
    subleading = {(i,j):s.factor(s.limit(r**(power+1)*einstein[i,j].xreplace(replacements),r,s.oo))
                  for i,j,power in components}
    # Finite even-polynomial kernel audit; do not infer completeness beyond its scope.
    checks = []
    for lmax in (0,2,4,8):
        tc = s.symbols('t:'+str(lmax//2+1))
        ec = s.symbols('e:'+str(lmax//2+1))
        tp = sum(v*s.legendre(2*k,u) for k,v in enumerate(tc))
        ep = sum(v*s.legendre(2*k,u) for k,v in enumerate(ec))
        sub = {t:tp,e:ep}
        for fn,p in ((t,tp),(e,ep)):
            for order in (1,2):
                sub[s.diff(fn,u,order)] = s.diff(p,u,order)
        equations = []
        for expr in subleading.values():
            numerator = s.fraction(s.factor(expr.xreplace(sub)))[0]
            equations.extend(s.Poly(numerator,u).all_coeffs())
        variables = (constant,*tc,*ec)
        matrix,_ = s.linear_eq_to_matrix(equations,variables)
        kernel = matrix.nullspace()
        checks.append(dict(lmax=lmax,variables=list(map(str,variables)),
                           kernel=[list(map(str,v)) for v in kernel]))
    candidate = {t:-constant,e:-constant,s.diff(t,u):0,s.diff(t,u,2):0,
                 s.diff(e,u):0,s.diff(e,u,2):0}
    assert all(s.simplify(expr.xreplace(candidate))==0 for expr in subleading.values())
    odd,axis = s.symbols('odd axis',real=True)
    t_general = -constant+odd*u
    assert s.simplify(u*s.diff(t_general,u)-t_general-constant)==0
    assert s.simplify(t_general-t_general.subs(u,-u))==2*odd*u
    e_general = -constant+axis/s.sqrt(1-u*u)
    assert s.simplify((u*u-1)*s.diff(e_general,u)+u*(e_general+constant))==0
    # SymPy 1.12 gives a wrong sign for this direct one-sided radical limit.
    direct_axis_limit = s.limit((e_general+constant).subs(axis,1),u,1,dir='-')
    distance = s.symbols('distance',positive=True)
    interior_axis_limit = s.limit((e_general+constant).subs({axis:1,u:1-distance}),distance,0,dir='+')
    assert interior_axis_limit==s.oo
    static_path = ROOT/'data/derived/sgb-static-gauge-map-v1/report.json'
    static = json.loads(static_path.read_text())
    h1 = s.sympify(static['H1'],locals={'r':r})
    h3 = s.sympify(static['H3'],locals={'r':r})
    h4 = s.sympify(static['H4'],locals={'r':r})
    static_c = s.limit(h3,r,s.oo)
    static_checks = [s.simplify(s.limit(r*h1,r,s.oo)+static_c),
                     s.simplify(s.limit(r*(h3-static_c),r,s.oo)+static_c),
                     s.simplify(s.limit(r*(h4-static_c),r,s.oo)+static_c)]
    assert static_checks==[0,0,0]
    # Leading c(u) must be constant in each tested regular even-polynomial basis.
    cp = sum(s.Symbol('c'+str(k))*s.legendre(2*k,u) for k in range(5))
    csub = {c:cp,s.diff(c,u):s.diff(cp,u),s.diff(c,u,2):s.diff(cp,u,2)}
    equations = []
    for expr in leading.values():
        equations.extend(s.Poly(s.fraction(s.factor(expr.xreplace(csub)))[0],u).all_coeffs())
    cmatrix,_ = s.linear_eq_to_matrix(equations,[s.Symbol('c'+str(k)) for k in range(5)])
    ckernel = cmatrix.nullspace()
    report = dict(leading={str(k):str(v) for k,v in leading.items()},
                  next_order_after_c_constant_d_minus_c={str(k):str(v) for k,v in subleading.items()},
                  even_polynomial_kernels=checks,leading_c_kernel=[list(map(str,v)) for v in ckernel],
                  regularity_branches=dict(t=str(t_general),e_after_even_t=str(e_general),
                      excluded='odd branch violates reflection; nonzero axis branch diverges at u=+/-1'),
                  axis_limit_audit=dict(sympy_version=s.__version__,direct=str(direct_axis_limit),
                                        positive_interior_distance=str(interior_axis_limit)),
                  static_regression=list(map(str,static_checks)),
                  static_sha256=hashlib.sha256(static_path.read_bytes()).hexdigest(),
                  radial_powers={str((i,j)):power for i,j,power in components},
                  scope='Diagonal asymptotic sector expanded about Schwarzschild; spin terms omitted by power counting, not a full Kerr symbolic derivation. Polynomial kernels tested only through ell8.',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
