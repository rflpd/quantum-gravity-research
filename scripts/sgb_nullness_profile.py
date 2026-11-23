"""High-precision nullness correction preserving constant and inverse-r terms."""
import mpmath as mp
from sgb_spectral_precision_audit import spectral_jets


def horizon_defect(coeff,lmax,a,p,rp,u):
    h = [spectral_jets(field,range(0,lmax+1,2),rp/p,u,rp) for field in coeff]
    kval = lambda v: a*a*(1-v*v)/(p*p+a*a*v*v)
    k,ku,kuu = kval(u),mp.diff(kval,u),mp.diff(kval,u,2)
    b = [2*h[1][j]-h[3][j] for j in (0,2,5)]
    return [-h[0][0]+k*b[0],-h[0][2]+ku*b[0]+k*b[1],
            -h[0][5]+kuu*b[0]+2*ku*b[1]+k*b[2]]


def correction_jets(defect,p,r):
    d,du,duu = defect
    f = 3*p*p/r**2-2*p**3/r**3
    fr = -6*p*p/r**3+6*p**3/r**4
    frr = 18*p*p/r**4-24*p**3/r**5
    return [f*d,fr*d,f*du,frr*d,fr*du,f*duu]
