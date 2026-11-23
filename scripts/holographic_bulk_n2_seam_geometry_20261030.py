#!/usr/bin/env python3
"""Exact seam-geometry controls. Prints only; no source integration."""
import sympy as s

b, c = s.symbols('b c', real=True)
a, lam = s.symbols('a lam', positive=True)
q = b + s.I*c
qb = b - s.I*c
t = b*b+c*c
A = s.expand((q*q+1)*(qb*qb+1))
D = 3*t*t+1
fp = (q*q+1)**2/(4*a*q)
ell = (3*q*q-1)*(q*q+1)/(4*a*q*q)
rf2 = 64*a*a*t*t/(3*A*A)
H = 1 + lam*rf2*ell*s.conjugate(ell)/4
Z = q-lam*rf2*fp*s.conjugate(ell)/(2*H)
alpha = (3*(t-1)**2-4*b*b)/(3*A)
beta = (3*(t+1)**2+4*c*c)/(3*A)
residuals = {
    'general_Roberts_Z': Z-(b*(1+lam*alpha)+s.I*c*(1+lam*beta))/H,
    'real_factor_margin': alpha+s.Rational(1, 3)-4*(t-1)**2/(3*A),
    'critical_real_bracket': 3*(t-1)**2+4*b*b-A-2*(t-1)**2,
    'critical_imag_bracket': 3*(t+1)**2-4*c*c-A-2*(t+1)**2,
}
normal, axial, angle = s.symbols('normal axial angle', real=True)
coords = s.Matrix([
    s.exp(axial)/s.cosh(normal),
    s.exp(axial)*s.tanh(normal)*s.cos(angle),
    s.exp(axial)*s.tanh(normal)*s.sin(angle),
])
J = coords.jacobian([normal, axial, angle])
metric = J.T*J/coords[0]**2
expected = s.diag(1, s.cosh(normal)**2, s.sinh(normal)**2)
for i in range(3):
    for j in range(i, 3):
        residuals[f'bulk_metric_{i}{j}'] = s.trigsimp(metric[i,j]-expected[i,j])
failed = False
for name, expression in residuals.items():
    result = s.simplify(s.factor(expression))
    print(name, result)
    failed |= result != 0
if failed:
    raise SystemExit('Exact seam control failed')
print('All 10 exact controls pass; no source or physical-cut conclusion.')
