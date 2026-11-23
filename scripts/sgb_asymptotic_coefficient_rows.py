"""Equivalent infinity conditions enforced on Legendre coefficients."""
import numpy as np
from sgb_rotating_boundaries import field_row


def coefficient_maps(a,n,lmax):
    p = 1+np.sqrt(1-a*a)
    count = lmax//2+1
    width = (n+1)*count
    value = np.zeros((4,count,4*width))
    dx = np.zeros_like(value)
    for field in range(4):
        for i in range(n+1):
            for j in range(count):
                k = field*width+i*count+j
                value[field,j,k] = (-1)**i
                dx[field,j,k] = 2*(-1)**(i+1)*i*i
    return value[2],p*dx[0]+value[2],p*dx[3]+value[2]


def asymptotic_rows(a,n,lmax):
    scale,h1,h4 = coefficient_maps(a,n,lmax)
    # The constant scale is free: only nonconstant H3 modes vanish.
    matrix = np.vstack((scale[1:],h1,h4))
    return matrix/np.linalg.norm(matrix,axis=1)[:,None]


def check_reconstruction(a,n,lmax):
    p = 1+np.sqrt(1-a*a)
    ells = list(range(0,lmax+1,2))
    maps = coefficient_maps(a,n,lmax)
    errors = []
    for u in (-.999,-.413,0,.271,.997,1):
        basis = np.polynomial.legendre.legvander(u,lmax)[0,::2]
        scale = field_row(2,0,u,n,ells)
        direct = (scale,p*field_row(0,0,u,n,ells,1)+scale,
                  p*field_row(3,0,u,n,ells,1)+scale)
        errors.extend(float(np.max(abs(basis@m-d))/(1+np.max(abs(d)))) for m,d in zip(maps,direct))
    assert max(errors)<1e-12
    return max(errors)
