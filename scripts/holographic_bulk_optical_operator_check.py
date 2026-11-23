#!/usr/bin/env python3
"""Exact OS1 coordinate/conjugation check; no source or entropy test."""
import sympy as s

v,u=s.symbols('v u',positive=True,real=True)
f=s.Function('f')(v,u)
N=1/s.sinh(v)
rho=s.coth(v)
q=f/s.sqrt(N)
# d rho/dv=-N^2. Transform the original minimal-mass wave operator.
Aq=(-s.diff(rho*s.diff(q,v),v)/rho
    -N**2/rho**2*s.diff(q,u,2)-s.Rational(3,4)*N**2*q)
optical=(-s.diff(f,v,2)-s.tanh(v)*s.diff(f,v)
         -s.sech(v)**2*s.diff(f,u,2)-f/4)
residual=s.trigsimp(s.simplify(s.sqrt(N)*Aq-optical))
print('Optical wave-operator residual:',residual)
raise SystemExit(0 if residual==0 else 1)
