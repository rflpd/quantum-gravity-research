"""Source operator after substituting R=Delta^2 exp(-ik rstar) H."""
import numpy as np


def regular_source(gap, a, energy, angular, omega, m, lam, s0, s1, h, hp):
    if not 0 <= a < 1 or not gap > 0:
        raise ValueError('Require subextremal spin and positive explicit gap')
    root = np.sqrt(1-a*a)
    rp, rm = 1+root, 1-root
    r = rp+gap
    outer = 2*root+gap
    delta = gap*outer
    rstar = r+rp/root*np.log(gap/2)-rm/root*np.log(outer/2)
    d = r*r+a*a
    bcap = angular-a*energy
    p, cap = energy*d-a*angular, r*r+bcap*bcap
    potential = p*p-delta*cap
    if potential < 0:
        raise ValueError('Forbidden radial point')
    v = np.sqrt(potential)
    b, k = a*omega-m, d*omega-a*m
    horizon_k = omega-m*a/(2*rp)
    norm = np.sqrt(2*np.pi)*(a*bcap*delta+d*p)
    lang = s1+b*s0
    nn = -cap**2/(2*norm*(p+v)**2)*((2*b-2j*a/r)*lang-lam*s0)
    mn = 1j*bcap*cap*lang/(norm*(p+v))
    mm = bcap*bcap*s0/(2*norm)
    # These are Q0*Delta^2 and Q1*Delta, formed without inverse gap powers.
    q0_scaled = nn*delta**3+mn*(1j*k+2*delta/r)*delta**2+mm*delta*(
        -2*k*k-2j*(r-1)*k+delta*(8j*omega*r+lam+2j*a*b/r))
    q1_scaled = -mn*delta**2+2*mm*delta*(r-1-1j*k-delta/r)
    derivative_scaled = (4*(r-1)-1j*horizon_k*d)*h+delta*hp
    return np.exp(-1j*horizon_k*rstar)*(q0_scaled*h+q1_scaled*derivative_scaled)
