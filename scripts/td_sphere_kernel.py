"""Uniform-sphere convolution of a Gaussian-smoothed Coulomb kernel."""
import hashlib
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
from scripts.asymmetric_phase_audit import K as COUPLING, L, T, H, phase
from scripts.asymmetric_identifiability import BASE


def validate(a,b):
    if not np.isfinite([a,b]).all() or a<0 or b<=0:
        raise ValueError('Finite nonnegative distance and positive smoothing required')


def shell_kernel(a,b):
    validate(a,b)
    if a==0:
        return 3*quad(lambda u:u*erf(u/(2*b)),0,1,epsabs=1e-12)[0]
    def antiderivative(s):
        return s*erf(s/(2*b))+2*b/np.sqrt(np.pi)*np.exp(-s*s/(4*b*b))
    return 3/(2*a)*quad(lambda u:u*(antiderivative(a+u)-antiderivative(abs(a-u))),
                        0,1,epsabs=1e-12,epsrel=1e-11,points=[a] if a<1 else None)[0]


@lru_cache(maxsize=3)
def nodes(n):
    return np.polynomial.legendre.leggauss(n)


def volume_kernel(a,b,n=128):
    validate(a,b)
    v,w=nodes(n)
    u=(v+1)/2
    s=np.sqrt(np.maximum(0,a*a+u[:,None]**2-2*a*u[:,None]*v[None,:]))
    f=np.full_like(s,1/(np.sqrt(np.pi)*b))
    np.divide(erf(s/(2*b)),s,out=f,where=s!=0)
    return float(1.5*np.sum((w/2*u*u)[:,None]*w[None,:]*f))


def total_phase(method='shell',sigma=.001):
    m1,m2,d1,d2=BASE
    radii=(.0063,.0079)
    def f(d,r):
        if method=='point':
            return erf(d/(2*sigma))/d
        fn=shell_kernel if method=='shell' else volume_kernel
        return fn(d/r,sigma/r)/r
    def potential(x):
        return -COUPLING*(m1*f(d1+x,radii[0])+m2*f(d2-x,radii[1]))
    def omega(length):
        return potential(length/2)-potential(-length/2)
    return H*omega(L)+2*quad(lambda t:omega(L*t/T),0,T,epsabs=1e-11,epsrel=1e-10)[0]


def main():
    root=Path(__file__).resolve().parents[1]
    prior=root/'data/derived/td-gaussian-kernel-v1/design.json'
    for p,h in json.loads(prior.read_text())['hashes'].items():
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h
    paths=[prior,Path(__file__),root/'scripts/asymmetric_phase_audit.py',
           root/'scripts/asymmetric_identifiability.py',root/'tests/test_td_sphere_kernel.py',
           root/'docs/td_sphere_protocol_20260925.md']
    hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out=root/'data/derived/td-sphere-kernel-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,sigma_diagnostic_m=.001),indent=2)+'\n')
    rows=[]
    for a,b in ((0,.2),(.5,.2),(1.5,.2),(2,.05),(1.5,2.)):
        shell,v64,v128=shell_kernel(a,b),volume_kernel(a,b,64),volume_kernel(a,b,128)
        rows.append(dict(a=a,b=b,shell=shell,volume64=v64,volume128=v128,
                         relative_error=abs(shell-v128)/shell,
                         passed=bool(abs(shell-v128)/shell<1e-8 and abs(v64-v128)/shell<1e-8)))
    limits=[]
    for a in (0.,.5,1.5,2.):
        expected=(3-a*a)/2 if a<1 else 1/a
        actual=shell_kernel(a,1e-5)
        limits.append(dict(a=a,value=actual,newtonian=expected,passed=abs(actual-expected)<1e-8))
    extended=total_phase()
    volume=total_phase('volume')
    point=total_phase('point')
    result=dict(rows=rows,newtonian_limits=limits,extended_phase=extended,
                volume_phase=volume,point_shortcut_phase=point,newtonian_phase=float(phase(BASE)),
                point_minus_extended=point-extended,
                passed=bool(all(r['passed'] for r in rows+limits) and abs(extended-volume)<1e-9),
                empirical_constraint=False)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
