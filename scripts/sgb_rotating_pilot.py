"""Bounded rotating metric pilot; retained failures are not physical results."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch,legendre as leg
from scipy.linalg import null_space
import sympy as s
from sgb_kerr_source import metric_function,source
from sgb_linear_metric_operator import linear_action
from sgb_rotating_boundaries import boundary_matrix,field_row

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
OUT=ROOT/'data/derived/sgb-rotating-pilot-v1'
DERIVS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def local_maps():
    a,r,u=s.symbols('a r u',real=True)
    sigma,delta=r*r+a*a*u*u,r*r-2*r+a*a
    fields=[s.Function('H'+str(i))(r,u) for i in range(4)]
    h=s.zeros(4)
    h[0,0]=fields[0]
    h[0,3]=h[3,0]=-2*a*r*(1-u*u)/sigma*fields[1]
    h[1,1]=sigma/delta*fields[2]
    h[2,2]=sigma/(1-u*u)*fields[2]
    h[3,3]=(1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*fields[3]
    symbols=s.symbols('v:24')
    replacements={fn.diff(r,dr,u,du):symbols[6*i+j] for i,fn in enumerate(fields)
                  for j,(dr,du) in enumerate(DERIVS)}
    entries=list(h)
    for q in (r,u): entries.extend(s.diff(v,q) for v in h)
    for q in (r,u):
        for w in (r,u): entries.extend(s.diff(v,q,w) for v in h)
    matrix=s.Matrix([e.xreplace(replacements) for e in entries]).jacobian(symbols)
    k=4*a*a*r*r*(1-u*u)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-u*u)))
    return s.lambdify((a,r,u),matrix,'numpy',cse=True),s.lambdify((a,r,u),(k,s.diff(k,r)),'numpy',cse=True)


def basis_jets(x,u,n,lmax,rp):
    ells=range(0,lmax+1,2)
    width=(n+1)*len(ells)
    answer=np.zeros((24,4*width))
    radial=[2**d*ch.chebval(2*x-1,ch.chebder(np.eye(n+1),m=d,axis=0)) for d in range(3)]
    angular=[]
    for d in range(3):
        angular.append(np.array([leg.legval(u,leg.legder(np.eye(lmax+1)[ell],m=d)) for ell in ells]))
    forms=[np.outer(radial[0],angular[0]),-x*x/rp*np.outer(radial[1],angular[0]),
           np.outer(radial[0],angular[1]),
           (x**4*np.outer(radial[2],angular[0])+2*x**3*np.outer(radial[1],angular[0]))/rp**2,
           -x*x/rp*np.outer(radial[1],angular[1]),np.outer(radial[0],angular[2])]
    for i in range(4):
        answer[6*i:6*i+6,i*width:(i+1)*width]=np.array([v.ravel() for v in forms])
    return answer


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    a=.85
    rp=1+np.sqrt(1-a*a)
    scalar=json.loads(INPUT.read_text())
    coeff={int(k):np.array(v) for row in scalar['results'] if row['a']==a for k,v in row['coefficients128'].items()}
    mapping,kfun=local_maps()
    bg=metric_function()
    train=np.array([(x,u) for x in np.linspace(.06,.94,10) for u in np.linspace(.07,.93,6)])
    test=np.array([(x,u) for x in (.11,.29,.53,.77,.91) for u in (.13,.37,.61,.87)])
    OUT.mkdir(parents=True,exist_ok=True)
    cache=OUT/'operators.npz'
    if not cache.exists():
        assert not args.verify
        operators,targets=[],[]
        for x,u in np.r_[train,test]:
            r=rp/x
            b=np.asarray(bg(a,r,u),dtype=float)
            m=np.asarray(mapping(a,r,u),dtype=float)
            operators.append(np.stack([linear_action(b,m[:,j]) for j in range(24)],axis=-1))
            sg=source(bg,a,r,u,coeff)[0]
            targets.append(sg-.5*np.trace(sg)*np.eye(4))
        np.savez(cache,operators=np.array(operators),targets=np.array(targets))
    cached=np.load(cache)
    operators,targets=cached['operators'],cached['targets']
    rows=[]
    fit_components=((0,0),(0,3),(1,1),(2,2))
    for n,lmax in ((4,4),(6,6)):
        constraints=boundary_matrix(a,n,lmax)
        null=null_space(constraints,rcond=1e-11)
        matrices,rhs=[],[]
        for i,(x,u) in enumerate(train):
            op=operators[i]@basis_jets(x,u,n,lmax,rp)@null
            for b,c in fit_components:
                norm=np.linalg.norm(op[b,c])
                matrices.append(op[b,c]/norm)
                rhs.append(targets[i,b,c]/norm)
        matrix=np.array(matrices)
        solution,_,rank,singular=np.linalg.lstsq(matrix,np.array(rhs),rcond=1e-11)
        full=null@solution
        errors=[]
        withheld=[]
        for i,(x,u) in enumerate(test,start=len(train)):
            residual=np.einsum('ijk,k->ij',operators[i],basis_jets(x,u,n,lmax,rp)@full)-targets[i]
            errors.append(float(np.max(abs(residual))))
            withheld.append(max(abs(residual[b,c]) for b,c in ((1,2),(2,1),(3,3),(3,0))))
        kappas=[]
        for u in np.linspace(-.98,.98,31):
            jets=(basis_jets(1,u,n,lmax,rp)@full).reshape(4,6)
            k,kprime=kfun(a,rp,u)
            n1prime=-jets[0,1]+kprime*(2*jets[1,0]-jets[3,0])+k*(2*jets[1,1]-jets[3,1])
            n0prime=(rp*rp+a*a*u*u)*2*(rp-1)/(4*rp*rp)
            kappas.append((rp-1)/(4*rp)*(n1prime/n0prime-jets[2,0]))
        rows.append(dict(n=n,lmax=lmax,remaining=null.shape[1],interior_rank=int(rank),
            scaled_condition=float(singular[0]/singular[-1]),
            offgrid_max=max(errors),withheld_max=float(max(withheld)),
            kappa_peak_to_peak=float(np.ptp(kappas)),boundary_error=float(np.max(abs(constraints@full))),
            coefficients=full.tolist()))
    report=dict(a=a,train=train.tolist(),test=test.tolist(),rows=rows,
        input_sha256=hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        cache_sha256=hashlib.sha256(cache.read_bytes()).hexdigest(),
        decision='UNQUALIFIED_PILOT: no convergence or complete horizon regularity demonstrated')
    target=OUT/'report.json'
    if args.verify: assert json.loads(target.read_text())==report
    else: target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in row.items() if k!='coefficients'} for row in rows],indent=2))


if __name__=='__main__':main()
