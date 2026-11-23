"""Analytic L2 comparison bounds for compact versus exponential radial weights."""
import math
import numpy as np


def cutoff_bound(epsilon, radius, k=(.7, .2), Q=(-.3, .5)):
    r = radius/2
    a = r/epsilon
    tail = math.exp(-a)
    factor = tail/(1-tail)
    W = 1/math.sqrt(2*epsilon)
    B = 1/math.sqrt(8*epsilon)
    D = epsilon**1.5*math.sqrt(33)/4
    dw = 2*factor*W
    db = factor*(math.sqrt((a*a/2+1/8)/epsilon)+B+
                 15/(4*radius)*math.sqrt(epsilon*(a*a/2+a/2+1/4)))
    polynomial = sum(c*sum(math.comb(n,j)*a**(n-j)*math.factorial(j)/2**(j+1)
                           for j in range(n+1))
                     for n,c in enumerate((1.,2.,2.,1.,.25)))
    dd = factor*(math.sqrt(r)*(r+epsilon)+epsilon**1.5*(math.sqrt(polynomial)+math.sqrt(33)/4))
    k, Q = np.asarray(k), np.asarray(Q)
    coefficient = abs(Q@(k+Q))+abs(Q@k)
    beta0 = 4*math.pi*(dw*(B+db)+W*db)
    beta2 = 2*math.pi*(dw*(D+dd)+W*dd)
    response = beta0+coefficient*beta2
    return dict(dw=dw, db=db, dd=dd, beta0=beta0, beta2=beta2, response=response)


def source_trace_bound(epsilon, radius, mass_upper, ell=.16, probe_radius=.5):
    bound = cutoff_bound(epsilon, radius)
    gap = math.tanh(.25)
    M0 = mass_upper/(4*math.pi*ell**2)
    M2 = mass_upper/(2*math.pi*ell**2)*(ell**-2+(16/gap)**2)
    L1, L2 = math.sqrt(math.pi/2)/probe_radius, 2/probe_radius**2
    value = bound['beta0']*M0+bound['beta2']*(2*math.sqrt(M0*M2)*L1+M0*L2)
    return dict(M0_upper=M0, M2_upper=M2, trace_bound=value,
                W1_covariance_piece_bound=value/math.sqrt(2))
