"""Necessary linear rotating boundary constraints; not sufficient regularity."""
import argparse
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.linalg import null_space
from scipy.special import eval_legendre
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/sgb-rotating-boundaries-v1/report.json'


def field_row(field,x,u,n,ells,dx=0):
    c=np.eye(n+1)
    radial=2**dx*ch.chebval(2*x-1,ch.chebder(c,m=dx,axis=0))
    angular=np.array([eval_legendre(ell,u) for ell in ells])
    row=np.zeros(4*(n+1)*len(ells))
    width=(n+1)*len(ells)
    row[field*width:(field+1)*width]=np.outer(radial,angular).ravel()
    return row


def boundary_matrix(a,n,lmax):
    assert 0<a<1 and lmax%2==0
    rp=1+np.sqrt(1-a*a)
    ells=list(range(0,lmax+1,2))
    rows=[]
    # Dense boundary sampling is exact for the finite polynomial degrees here.
    for u in np.linspace(-1,1,lmax+3):
        b=[field_row(i,0,u,n,ells) for i in range(4)]
        d3=field_row(2,0,u,n,ells,1)
        rows.extend([b[0],b[1]-rp*d3/2,b[2]+rp*d3,b[3]+rp*d3])
        h=[field_row(i,1,u,n,ells) for i in range(4)]
        rows.append((rp*rp+a*a*u*u)*h[0]-a*a*(1-u*u)*(2*h[1]-h[3]))
        # The first-order horizon angular velocity is constant, not fixed to Kerr.
        ref=field_row(1,1,0,n,ells)-field_row(3,1,0,n,ells)
        rows.append(h[1]-h[3]-ref)
    for x in np.linspace(0,1,n+1):
        rows.append(field_row(2,x,1,n,ells)-field_row(3,x,1,n,ells))
    matrix=np.array(rows)
    norms=np.linalg.norm(matrix,axis=1)
    matrix=matrix[norms>1e-14]/norms[norms>1e-14,None]
    return matrix


def symbolic_checks():
    rp,u,z=s.symbols('rp u z',positive=True)
    a=s.sqrt(rp*(2-rp))
    sigma=rp*rp+a*a*u*u
    h1,h2,h3,h4=s.symbols('H1 H2 H3 H4')
    gtt=-(1-2*rp/sigma)+z*h1
    gtp=-2*a*rp*(1-u*u)/sigma*(1+z*h2)
    gpp=4*rp*rp*(1-u*u)/sigma*(1+z*h4)
    omega=a/(2*rp)
    norm1=s.simplify(s.diff(gtt+2*omega*gtp+omega**2*gpp,z))
    expected=h1-a*a*(1-u*u)*(2*h2-h4)/sigma
    assert s.simplify(norm1-expected)==0
    omega1=s.simplify(s.diff(-gtp/gpp,z).subs(z,0))
    assert s.simplify(omega1-omega*(h2-h4))==0
    axisratio=(1+z*h4)/(1+z*h3)
    assert s.simplify(s.diff(axisratio,z).subs(z,0)-(h4-h3))==0
    return dict(null_generator_coefficient=str(s.factor(norm1)),
                angular_velocity_correction=str(omega1),
                axis_deficit_coefficient='H4-H3')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    symbols=symbolic_checks()
    results=[]
    for a in (.5,.85,.99):
        for n,lmax in ((4,4),(6,6)):
            matrix=boundary_matrix(a,n,lmax)
            basis=null_space(matrix,rcond=1e-11)
            rank=matrix.shape[1]-basis.shape[1]
            errors=[]
            rp=1+np.sqrt(1-a*a)
            ells=list(range(0,lmax+1,2))
            # Check every null-space vector at points not used to build the matrix.
            for u in np.linspace(-.973,.981,19):
                b=[field_row(i,0,u,n,ells) for i in range(4)]
                d=field_row(2,0,u,n,ells,1)
                h=[field_row(i,1,u,n,ells) for i in range(4)]
                ref=field_row(1,1,0,n,ells)-field_row(3,1,0,n,ells)
                test=[b[0],b[1]-rp*d/2,b[2]+rp*d,b[3]+rp*d,
                      (rp*rp+a*a*u*u)*h[0]-a*a*(1-u*u)*(2*h[1]-h[3]),
                      h[1]-h[3]-ref]
                errors.append(float(np.max(abs(np.array(test)@basis))))
            for x in np.linspace(.013,.987,17):
                axis=field_row(2,x,1,n,ells)-field_row(3,x,1,n,ells)
                errors.append(float(np.max(abs(axis@basis))))
            assert max(errors)<1e-9
            assert basis.shape[1]>0
            results.append(dict(a=a,radial_degree=n,lmax=lmax,unknowns=matrix.shape[1],
                                boundary_rank=rank,remaining=basis.shape[1],
                                independent_boundary_error=max(errors)))
    report=dict(symbolic=symbols,results=results,
                scope='Necessary boundary subspace only; surface-gravity regularity and field-equation rank still required')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
