"""Coupled angular-velocity correction preserving nullness and kappa."""
import mpmath as mp
from sgb_spectral_precision_audit import spectral_jets
from sgb_nullness_profile import correction_jets
from sgb_kappa_profile import slope_jets


def omega_profiles(coeff,lmax,a,p,rp,u):
    def difference(v):
        h2 = spectral_jets(coeff[1],range(0,lmax+1,2),rp/p,v,rp)
        h4 = spectral_jets(coeff[3],range(0,lmax+1,2),rp/p,v,rp)
        return [h2[j]-h4[j] for j in (0,2,5)]
    reference = difference(mp.mpf(0))[0]
    d = difference(u)
    e = [reference-d[0],-d[1],-d[2]]
    def K(r,v):
        sigma = r*r+a*a*v*v
        return 4*a*a*r*r*(1-v*v)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-v*v)))
    kval = lambda v: K(p,v)
    kr = lambda v: mp.diff(lambda r: K(r,v),p)
    def product(fn):
        v,d,dd = fn(u),mp.diff(fn,u),mp.diff(fn,u,2)
        return [2*v*e[0],2*(d*e[0]+v*e[1]),2*(dd*e[0]+2*d*e[1]+v*e[2])]
    return e,product(kval),product(kr)


def omega_jets(profiles,p,r):
    e,b,c = profiles
    h1 = [v+w for v,w in zip(correction_jets(b,p,r),slope_jets(c,p,r))]
    return h1+correction_jets(e,p,r)+[mp.mpf(0)]*12
