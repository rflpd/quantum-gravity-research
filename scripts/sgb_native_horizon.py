"""Native field-jet horizon diagnostics, without coefficient re-expansion."""
import mpmath as mp
from sgb_nullness_profile import correction_jets
from sgb_kappa_profile import slope_jets
from sgb_omega_profile import omega_jets


def K(a,r,u):
    sigma = r*r+a*a*u*u
    return 4*a*a*r*r*(1-u*u)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-u*u)))


def quantities(h,a,p,u):
    sigma = p*p+a*a*u*u
    a0 = sigma*(p-1)/(2*p*p)
    kp = mp.diff(lambda r:K(a,r,u),p)
    null = -h[0]+K(a,p,u)*(2*h[6]-h[18])
    a1 = -h[1]+kp*(2*h[6]-h[18])+K(a,p,u)*(2*h[7]-h[19])
    kappa = (p-1)/(4*p)*(a1/a0-h[12])
    return null,kappa,h[6]-h[18]


def profiles(evaluate,a,p,u):
    reference = quantities(evaluate(p,mp.mpf(0)),a,p,mp.mpf(0))
    def q(v):
        return quantities(evaluate(p,v),a,p,v)
    def derivatives(fn):
        return [fn(u),mp.diff(fn,u),mp.diff(fn,u,2)]
    null = derivatives(lambda v:q(v)[0])
    slope = derivatives(lambda v:2*(p*p+a*a*v*v)/p*(q(v)[1]-reference[1]))
    e = lambda v:reference[2]-q(v)[2]
    omega = (derivatives(e),derivatives(lambda v:2*K(a,p,v)*e(v)),
             derivatives(lambda v:2*mp.diff(lambda r:K(a,r,v),p)*e(v)))
    return null,slope,omega,reference


def correction(data,p,r):
    null,slope,omega,_ = data
    h1 = [v+w for v,w in zip(correction_jets(null,p,r),slope_jets(slope,p,r))]
    return [v+w for v,w in zip(h1+[mp.mpf(0)]*18,omega_jets(omega,p,r))]
