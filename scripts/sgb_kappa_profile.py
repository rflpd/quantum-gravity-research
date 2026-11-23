"""Constant-kappa diagnostic via a decaying H1 horizon-slope correction."""
import mpmath as mp
from sgb_spectral_precision_audit import spectral_jets


def kappa(coeff,lmax,a,p,rp,u):
    h = [spectral_jets(field,range(0,lmax+1,2),rp/p,u,rp) for field in coeff]
    def K(r):
        sigma = r*r+a*a*u*u
        return 4*a*a*r*r*(1-u*u)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-u*u)))
    sigma = p*p+a*a*u*u
    a0 = sigma*(p-1)/(2*p*p)
    a1 = -h[0][1]+mp.diff(K,p)*(2*h[1][0]-h[3][0])+K(p)*(2*h[1][1]-h[3][1])
    return (p-1)/(4*p)*(a1/a0-h[2][0])


def slope_defect(coeff,lmax,a,p,rp,u):
    reference = kappa(coeff,lmax,a,p,rp,mp.mpf(0))
    # delta kappa = -p/(2*Sigma_H) * delta H1_r.
    fn = lambda v: 2*(p*p+a*a*v*v)/p*(kappa(coeff,lmax,a,p,rp,v)-reference)
    return [fn(u),mp.diff(fn,u),mp.diff(fn,u,2)]


def slope_jets(defect,p,r):
    d,du,duu = defect
    g = p**3/r**2-p**4/r**3
    gr = -2*p**3/r**3+3*p**4/r**4
    grr = 6*p**3/r**4-12*p**4/r**5
    return [g*d,gr*d,g*du,grr*d,gr*du,g*duu]
