"""Independent symbolic checks for a boundary-factored representation."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import sympy as s
from sgb_factored_infinity import layout,size,partials,jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-factored-infinity-audit-v2/report.json'


def compute():
    x,u,p,c = s.symbols('x u p c',nonzero=True)
    A,B,C,E = [s.Function(name)(x,u) for name in ('A','B','C','E')]
    h = [-c*x/p+x*x*A,-c/2+x*B,c*(1-x/p)+x*x*C]
    h.append(h[2]+x*x*(1-u*u)*E)
    v = [f.subs(x,0) for f in h]
    dx = [s.diff(f,x).subs(x,0) for f in h]
    conditions = [v[0],v[1]-p*dx[2]/2,v[2]+p*dx[2],v[3]+p*dx[2],v[2]-c,p*dx[0]+v[2],p*dx[3]+v[2]]
    assert all(s.simplify(z)==0 for z in conditions)
    assert all(s.simplify((h[3]-h[2]).subs(u,end))==0 for end in (-1,1))
    n,L = 4,4
    symbols = s.symbols(f'z0:{size(n,L)}')
    blocks,offset = [],1
    for nr,na in layout(n,L):
        blocks.append(sum(symbols[offset+i*na+j]*s.chebyshevt(i,2*x-1)*s.legendre(2*j,u) for i in range(nr) for j in range(na)))
        offset += nr*na
    expressions = [z.subs(dict(zip((A,B,C,E),blocks))).subs(c,symbols[0]) for z in h]
    # Injectivity at a rational compactification radius rules out redundant coordinates.
    coefficients = [s.expand(f.subs(p,s.Rational(3,2))).coeff(x,i).coeff(u,2*j) for f in expressions for i in range(n+1) for j in range(L//2+1)]
    matrix = s.linear_eq_to_matrix(coefficients,symbols)[0]
    rank = matrix.rank()
    assert rank==size(n,L)
    ambient = s.symbols(f'w0:{4*(n+1)*(L//2+1)}')
    width = (n+1)*(L//2+1)
    fields = [sum(ambient[f*width+i*(L//2+1)+j]*x**i*u**(2*j) for i in range(n+1) for j in range(L//2+1)) for f in range(4)]
    av = [f.subs(x,0) for f in fields]
    ad = [s.diff(f,x).subs(x,0) for f in fields]
    ac = av[2].subs(u,0)
    infinity = [av[0],av[1]-p*ad[2]/2,av[2]+p*ad[2],av[3]+p*ad[2],av[2]-ac,p*ad[0]+av[2],p*ad[3]+av[2]]
    equations = [s.expand(z.subs(p,s.Rational(3,2))).coeff(u,2*j) for z in infinity for j in range(L//2+1)]
    equations += [s.expand((fields[3]-fields[2]).subs(u,1)).coeff(x,i) for i in range(n+1)]
    constraint = s.linear_eq_to_matrix(equations,ambient)[0]
    constraint_rank = constraint.rank()
    assert constraint*matrix==s.zeros(constraint.rows,matrix.cols)
    assert len(ambient)-constraint_rank==rank
    params = [s.Rational((-1)**i*(i+1),7*(i+2)) for i in range(size(n,L))]
    substitution = dict(zip(symbols,params))
    explicit = [s.expand(f.subs(substitution)) for f in expressions]
    rv = s.symbols('r',positive=True)
    radial = [f.subs(x,p/rv) for f in explicit]
    orders = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    ref = s.lambdify((rv,u,p),[s.diff(f,rv,dr,u,du) for f in radial for dr,du in orders],'mpmath')
    errors,boundary_errors = [],[]
    with mp.workdps(90):
        parameters = [mp.mpf(int(z.p))/int(z.q) for z in params]
        pv = mp.mpf('1.526782687642637')
        for xs,us in (('.0003','.997'),('.37','-.41'),('.9993','.9346353082573287')):
            xv,uv = mp.mpf(xs),mp.mpf(us)
            actual = jets(parameters,n,L,xv,uv,pv)
            expected = ref(pv/xv,uv,pv)
            errors += [abs(a-b) for a,b in zip(actual,expected)]
        for us in ('-1','-.31','0','.997','1'):
            z = partials(parameters,n,L,mp.mpf(0),mp.mpf(us),pv)
            boundary_errors += list(map(abs,(z[0][0],z[1][0]-pv*z[2][1]/2,z[2][0]+pv*z[2][1],z[3][0]+pv*z[2][1],z[2][0]-parameters[0],pv*z[0][1]+z[2][0],pv*z[3][1]+z[2][0])))
        assert max(errors+boundary_errors)<mp.mpf('1e-75')
    paths = [Path(__file__)]+[ROOT/'scripts'/f'{v}.py' for v in ('sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_clustered')]
    return dict(symbolic_infinity_conditions=7,symbolic_axis_endpoints=2,small_basis_rank=rank,small_basis_columns=size(n,L),ambient_dimension=len(ambient),constraint_rank=constraint_rank,complete_small_basis=True,jet_max=float(max(errors)),boundary_max=float(max(boundary_errors)),
                parameter_counts={str(n):size(n,30) for n in (22,26,30)},
                hashes={str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},
                scope='Representation identities and independent symbolic jet check. No fit; horizon compatibility and high-degree conditioning still require testing.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
