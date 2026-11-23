#!/usr/bin/env python3
"""Reviewed whole-contour remainder bounds, not outward floating certificates."""

from fractions import Fraction as Q
import mpmath as mp


def validate(value,dps):
    if not isinstance(value,Q) or not 0<value<=Q(1,16):
        raise ValueError('Use exact Fraction in (0,1/16]')
    if not isinstance(dps,int) or dps<30:
        raise ValueError('At least 30 working decimal digits required')


def mp_fraction(value):
    return mp.mpf(value.numerator)/value.denominator


def gamma_integral(a):
    return mp.gamma(2*a)/2**(2*a)


def moment(a,n):
    k,odd=divmod(n,2)
    base=gamma_integral(a+k)
    return mp.sqrt(base*gamma_integral(a+k+1)) if odd else base


def constants(cutoff=Q(1,16),dps=60):
    validate(cutoff,dps)
    with mp.workdps(dps):
        r=mp_fraction(cutoff)
        D,c,e=mp.mpf('1.5'),mp.mpf('.25'),mp.mpf('.125')
        b=D-c
        v=(1-r)**2
        lam,h=-mp.log(v),2/(1-r)
        B,C,W=72/mp.pi,72/mp.pi**2,32/(9*mp.pi)
        p0=mp.euler+abs(b-1)*(1/b+2)
        p1=1/b**2+1/b
        s,s1=64/(45*mp.pi),1024/(675*mp.pi)
        P=(C,B*s,B*s)
        factor=(2*p0+lam+1,2*p0+lam+2*p1,2*p1)

        def polynomial_moment(coefficients):
            return mp.fsum(a*moment(c,n) for n,a in enumerate(coefficients))

        def product_moment(left,right):
            return mp.fsum(a*b*moment(c,i+j)
                           for i,a in enumerate(left) for j,b in enumerate(right))

        F=v**(-b)*mp.gamma(b)**2
        NA=F*product_moment((1,1),P)
        NQ=F*(product_moment(factor,P)
              +B*polynomial_moment((0,s+s1,s+2*s1,s1)))
        Kprime=v**(-c)*mp.gamma(b)**2*C*moment(c,1)
        Hprime=v**(-c)*mp.gamma(b)**2*(2*B*W*moment(c,2)
                 +C*((2*mp.euler+2*p0+lam)*moment(c,1)
                     +2*p1*moment(c,2)+moment(c,0)))
        kstar=mp.mpf(9)/4
        hstar=kstar+18*mp.log(2)+9*mp.pi/8
        CD=16*v**(-mp.mpf('1.5'))*mp.gamma(mp.mpf('.75'))**2*(
            2*B*W*moment(c,1)*moment(D,1)+C*moment(c,0)*moment(D,0))
        X0=v**(-e)*mp.gamma(D-c+e)**2*gamma_integral(1-e)*(
            4*B*W*moment(c,1)/e+C*moment(c,0)/e**2)
        CX=(v**(-D)+v**(-e))*X0
        CT=9+63/(5*v)+27/(20*(1-r))
        C4log=2*h*NA+2*h*(v**(-D)*(D*kstar+Kprime)+Kprime)
        C4=CT+h*(NQ+2*mp.euler*NA)+h*(v**(-D)*(D*hstar+Hprime)
                                    +kstar+Kprime*lam+Hprime)
        C5log=18*(v**(-D)+1/v)/(1-r*r/v)
        return dict(C_X=CX,C_D=CD,C_4log=C4log,C_4=C4,C_5log=C5log,
                    C_T=CT,N_A=NA,N_Q=NQ,Kprime=Kprime,Hprime=Hprime)


def pointwise(z,cutoff=Q(1,16),dps=60):
    validate(z,dps)
    validate(cutoff,dps)
    if z>cutoff:
        raise ValueError('Point exceeds the bound cutoff')
    with mp.workdps(dps):
        x=mp_fraction(z)
        C=constants(cutoff,dps)
        return (C['C_X']*x**mp.mpf('3.25')+C['C_D']*x**mp.mpf('3.5')
                +(C['C_4log']*(-mp.log(x))+C['C_4'])*x**4
                +C['C_5log']*x**5*(-mp.log(x)))


def projected(A,dps=60):
    validate(A,dps)
    with mp.workdps(dps):
        x=mp_fraction(A)
        C=constants(A,dps)

        def J(p):
            return mp.sqrt(mp.pi)*mp.gamma(p+1)/(4*mp.gamma(p+mp.mpf('1.5')))

        def logmoment(p):
            return -mp.log(x)+mp.digamma(p+mp.mpf('1.5'))-mp.digamma(p+1)

        pieces=dict(crossed_contour=C['C_X']*J(mp.mpf('3.25'))*x**mp.mpf('3.25'),
                    direct_contour=C['C_D']*J(mp.mpf('3.5'))*x**mp.mpf('3.5'),
                    fourth_log=C['C_4log']*J(4)*x**4*logmoment(4),
                    fourth_constant=C['C_4']*J(4)*x**4,
                    fifth_log=C['C_5log']*J(5)*x**5*logmoment(5))
        scalar=mp.fsum(pieces.values())
        stress=mp.mpf(32)/105*x**4/(1-x)
        return dict(constants=C,components=pieces,scalar_remainder_bound=scalar,
                    stress_tail_bound=stress,total_remainder_bound=scalar+stress)
