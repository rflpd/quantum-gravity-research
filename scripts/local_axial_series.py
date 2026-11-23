"""Boundary recurrences for inverse-radius polynomial axial operators, M=1."""

import numpy as np
from numpy.polynomial import polynomial as poly

from quartic_horizon_refinement import inverse_radius_taylor


def outgoing(arrays,omega,order,coupling):
    a0,a1,u0,u1=arrays
    shift=lambda a,n:np.r_[np.zeros(n),a]
    square=[poly.polymul(a0,a0),2*poly.polymul(a0,a1)]
    cross=[poly.polymul(a0,poly.polyder(a0)),poly.polyadd(poly.polymul(a0,poly.polyder(a1)),poly.polymul(a1,poly.polyder(a0)))]
    P=[shift(v,4) for v in square]
    Q=[poly.polyadd(poly.polyadd(2*shift(square[k],3),shift(cross[k],4)),-2j*omega*shift(arrays[k],2)) for k in (0,1)]
    V=[-u0,-u1]
    at=lambda a,n:a[n] if 0<=n<len(a) else 0
    coefficients=[np.array([1+0j,0j])]
    for n in range(1,order+1):
        total=np.zeros(2,dtype=complex)
        for j,c in enumerate(coefficients):
            d=[at(P[k],n+3-j)*j*(j-1)+at(Q[k],n+2-j)*j+at(V[k],n+1-j) for k in (0,1)]
            total+=np.array([d[0]*c[0],d[0]*c[1]+d[1]*c[0]])
        coefficients.append(total/(2j*omega*n))
    return np.array([c[0]+coupling*c[1] for c in coefficients])


def horizon(arrays,omega,order,coupling):
    a0,a1,u0,u1=[inverse_radius_taylor(a,order+2) for a in arrays]
    a,u=a0+coupling*a1,u0+coupling*u1
    if abs(a[0])+abs(u[0])>1e-12:
        raise ValueError('Horizon constant does not vanish')
    p=-1j*omega/a[1]
    P,Q=poly.polymul(a,a),poly.polymul(a,poly.polyder(a))
    at=lambda v,n:v[n] if 0<=n<len(v) else 0
    c=[1+0j]
    for n in range(1,order+1):
        known=sum((at(P,n-j+2)*(p+j)*(p+j-1)+at(Q,n-j+1)*(p+j)-at(u,n-j))*v for j,v in enumerate(c))
        denominator=a[1]**2*n*(2*p+n)
        if abs(denominator)<1e-14:
            raise ValueError('Resonant Frobenius denominator')
        c.append(-known/denominator)
    return p,np.array(c)
