"""Legacy coefficient map for constraints only; retain factored evaluation."""
import numpy as np
from numpy.polynomial import chebyshev as ch, legendre as leg
from sgb_factored_infinity import layout,size
from sgb_rotating_boundaries import field_row
from sgb_kappa_coefficient_rows import coefficient_rows


def coefficient_map(n,lmax,p):
    m = lmax//2+1
    width = (n+1)*m
    out = np.zeros((4*width,size(n,lmax)))
    out[0,0] = out[m,0] = -1/(2*p)
    out[width,0] = -.5
    for f in (2,3):
        out[f*width,0] = 1-1/(2*p)
        out[f*width+m,0] = -1/(2*p)
    col = 1
    for block,(nr,na) in enumerate(layout(n,lmax)):
        for i in range(nr):
            radial = ch.chebmul(ch.Chebyshev.basis(i).coef,[.5,.5] if block==1 else [.375,.5,.125])
            for j in range(na):
                angular = leg.Legendre.basis(2*j).coef
                if block==3:
                    angular = leg.legmul(angular,[2/3,0,-2/3])
                fields = (2,3) if block==2 else (block,)
                for field in fields:
                    for k,v in enumerate(radial):
                        for ell,w in enumerate(angular[::2]):
                            out[field*width+k*m+ell,col] = v*w
                col += 1
    assert col==size(n,lmax)
    return out


def horizon_rows(a,n,lmax):
    """Same compact x=1 boundary as prior fits, not a true-root replacement."""
    p = 1+np.sqrt(1-a*a)
    ells = list(range(0,lmax+1,2))
    rows = []
    ref = field_row(1,1,0,n,ells)-field_row(3,1,0,n,ells)
    for u in np.cos(np.pi*np.arange(lmax+3)/(lmax+2)):
        h = [field_row(i,1,u,n,ells) for i in range(4)]
        rows += [(p*p+a*a*u*u)*h[0]-a*a*(1-u*u)*(2*h[1]-h[3]),h[1]-h[3]-ref]
    rows = np.vstack((rows,coefficient_rows(a,n,lmax)))
    norms = np.linalg.norm(rows,axis=1)
    return rows[norms>1e-14]/norms[norms>1e-14,None]


def constraints(a,n,lmax):
    p = 1+np.sqrt(1-a*a)
    mapping = coefficient_map(n,lmax,p)
    rows = horizon_rows(a,n,lmax)@mapping
    norms = np.linalg.norm(rows,axis=1)
    return mapping,rows[norms>1e-14]/norms[norms>1e-14,None]
