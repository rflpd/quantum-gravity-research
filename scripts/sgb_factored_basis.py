"""Vectorized binary64 jets preserving explicit infinity and axis factors."""
import numpy as np
from numpy.polynomial import chebyshev as ch,legendre as leg
from sgb_factored_infinity import layout,size


def basis_jets(x,u,n,lmax,p):
    radial = [2**k*ch.chebval(2*x-1,ch.chebder(np.eye(n),m=k,axis=0)) for k in range(3)]
    angular = [leg.legval(u,leg.legder(np.eye(lmax+1),m=k,axis=0))[::2] for k in range(3)]
    result = np.zeros((24,size(n,lmax)))
    def convert(v):
        value,dx,du,dxx,dxu,duu = v
        return np.array([value,-x*x/p*dx,du,(x**4*dxx+2*x**3*dx)/p**2,-x*x/p*dxu,duu])
    result[:6,0] = convert([-x/p,-1/p,0,0,0,0])
    result[6,0] = -.5
    for f in (2,3):
        result[6*f:6*f+6,0] = convert([1-x/p,-1/p,0,0,0,0])
    start = 1
    for block,(nr,na) in enumerate(layout(n,lmax)):
        power = 1 if block==1 else 2
        f,df,ddf = x**power,power*x**(power-1),0 if power==1 else 2
        r = [f*radial[0][:nr],df*radial[0][:nr]+f*radial[1][:nr],
             ddf*radial[0][:nr]+2*df*radial[1][:nr]+f*radial[2][:nr]]
        v,d,dd = [t[:na] for t in angular]
        if block==3:
            v,d,dd = (1-u*u)*v,(1-u*u)*d-2*u*v,(1-u*u)*dd-4*u*d-2*v
        partial = [np.outer(r[i],j).ravel() for i,j in ((0,v),(1,v),(0,d),(2,v),(1,d),(0,dd))]
        jets = convert(partial)
        fields = (2,3) if block==2 else (block,)
        for field in fields:
            result[6*field:6*field+6,start:start+nr*na] = jets
        start += nr*na
    return result
