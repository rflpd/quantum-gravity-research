#!/usr/bin/env python3
"""Exact family checks and linear-work radial kernel contraction."""
from pathlib import Path
import time
import hashlib
import numpy as np
import sympy as s
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-radial-symmetric-v1'
NAMES=('scripts/holographic_bulk_radial_symmetric.py','scripts/holographic_json_records.py',
       'docs/holographic_bulk_radial_symmetric_form_20261024.md',
       'docs/holographic_bulk_radial_infrared_protocol_20261024.md',
       'docs/holographic_bulk_radial_control_protocol_20261024.md')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def reversal(A):
    return np.trace(A,axis1=-2,axis2=-1)[...,None,None]*np.eye(2)-A


def radial_convolution(z,w,A):
    shape=(len(z),)+(1,)*(A.ndim-1)
    zz=z.reshape(shape)
    ww=w.reshape(shape)
    left=np.cumsum(ww*zz*A,axis=0)/zz
    weighted=ww*A/zz
    right=zz*(np.cumsum(weighted[::-1],axis=0)[::-1]-weighted)
    return left+right


def exact_checks():
    a,b,p,k=s.symbols('a b p k',positive=True)
    C,S=s.symbols('C S',real=True)
    def P(A):
        return s.eye(2)*s.trace(A)-A
    def pairing(A,B):
        return s.trace(A.T*P(B))
    def triangle(i,j,aa,bb):
        value=s.factorial(2+i+j)/(bb*(aa+bb)**(3+i+j))
        if j==1:
            value+=s.factorial(2+i)/(bb**2*(aa+bb)**(3+i))
        return value
    def response(ma,mb):
        radial=-sum(pairing(ma[i],mb[j])*(triangle(i,j,a,b)+triangle(j,i,b,a))
                    for i in range(2) for j in range(2))/k
        Qa=2*P(ma[0])/a**3+6*P(ma[1])/a**4
        Qb=2*P(mb[0])/b**3+6*P(mb[1])/b**4
        boundary=p*p*Qa[1,1]*Qb[1,1]/(2*k)
        return s.factor(radial+boundary)
    conformal=lambda aa:[s.diag(-4*aa,-4*aa),s.diag(aa*aa,aa*aa-p*p)]
    Bc=response(conformal(a),conformal(b))
    targetc=-12*(a*a+4*a*b+b*b+2*p*p)/(k*(a+b)**4)
    Q=s.Matrix([[C,-S],[-S,-C]])
    Ba=response([-a**3*Q/2,s.zeros(2)],[-b**3*Q/2,s.zeros(2)])
    targeta=(a*a*b*b/(a+b)**2+p*p*C*C/2)/k
    ra=s.factor(s.expand(Ba-targeta).subs(S*S,1-C*C))
    return {'conformal_residual':str(s.factor(Bc-targetc)),
            'anisotropic_residual':str(ra),
            'conformal_response':str(Bc),'anisotropic_response':str(Ba),
            'all_zero':s.factor(Bc-targetc)==0 and ra==0}


def relative(x,y):
    return float(np.linalg.norm(np.asarray(x)-y)/max(np.linalg.norm(x),np.linalg.norm(y),1e-20))


def main():
    start=time.monotonic()
    before={n:sha(ROOT/n) for n in NAMES}
    OUT.mkdir(parents=True,exist_ok=False)
    symbolic=exact_checks()
    rng=np.random.default_rng(724)
    rows=[]
    for n in (17,128):
        z=np.geomspace(1e-3,1e3,n)
        w=np.exp(rng.uniform(-2,2,n))
        A=rng.normal(size=(n,8,2,2))+1j*rng.normal(size=(n,8,2,2))
        B=rng.normal(size=(n,8,2,2))+1j*rng.normal(size=(n,8,2,2))
        A=(A+A.swapaxes(-1,-2))/2
        B=(B+B.swapaxes(-1,-2))/2
        kernel=np.minimum(z[:,None],z[None,:])/np.maximum(z[:,None],z[None,:])
        direct=np.einsum('ij,j,jkab->ikab',kernel,w,B)
        fast=radial_convolution(z,w,B)
        contraction=lambda first,second:np.einsum('i,ikab,ikab->',w,np.conjugate(first),reversal(second))
        f=contraction(A,fast)
        d=contraction(A,direct)
        reverse=contraction(B,radial_convolution(z,w,A))
        rows.append({'radial_nodes':n,'array_error':relative(fast,direct),
                     'pairing_error':relative(f,d),'reciprocity_error':relative(f,np.conjugate(reverse)),
                     'pairing_real':float(f.real),'pairing_imag':float(f.imag)})
    gates={'symbolic_families':bool(symbolic['all_zero']),
           'cumulative_array':max(r['array_error'] for r in rows)<1e-12,
           'cumulative_pairing':max(r['pairing_error'] for r in rows)<1e-12,
           'hermitian_reciprocity':max(r['reciprocity_error'] for r in rows)<1e-12,
           'frozen_inputs':before=={n:sha(ROOT/n) for n in NAMES}}
    write(OUT/'checks.json',{'symbolic':symbolic,'arrays':rows})
    report={'inputs':before,'gates':gates,'all_pass':all(gates.values()),'seconds':time.monotonic()-start,
            'artifacts':{f.name:sha(f) for f in sorted(OUT.glob('*.json'))},
            'scope':'Conditional symmetric-response algebra and radial summation algorithm',
            'actual_source_integrated_response':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
