#!/usr/bin/env python3
"""Exact n=2 critical-image controls; prints only, never writes a report.

No source quadrature or physical coefficient is evaluated. Run with python -B.
The analytic monotonicity/domain proof is in the matching review document.
"""
import cmath
import json
import math

import sympy as sp


def exact_controls():
    b, c = sp.symbols('b c', real=True)
    a = sp.symbols('a', positive=True)
    q, qb = b + sp.I*c, b - sp.I*c
    t = b*b + c*c
    aa = sp.expand((q*q+1)*(qb*qb+1))
    dd = 3*t*t+1
    zeta = a*(q*q-1)/(q*q+1)
    zeta_bar = sp.conjugate(zeta)
    fp = (q*q+1)**2/(4*a*q)
    kk = (3*q*q-1)*(q*q+1)/(4*a*q*q)
    rf2 = 64*a*a*t*t/(3*aa*aa)
    hh = 4*dd/(3*aa)
    xx = b*(3*(t-1)**2+4*b*b)/(2*dd)
    yy = c*(3*(t+1)**2-4*c*c)/(2*dd)
    zz = xx+sp.I*yy
    uu2 = sp.Rational(3, 4)*t*aa*aa/(dd*dd)
    vv_z = -2*(q-zz)/hh
    vv_u_over_u = 2/hh-1
    qnorm = t*(t*t+3)/dd
    hboundary = a*(q+sp.I)/(2*(q-sp.I))
    hboundary_other = a*(-q+sp.I)/(2*(-q-sp.I))
    tt, bb, cc = sp.symbols('tt bb cc', real=True)
    qfun = tt*(tt*tt+3)/(3*tt*tt+1)
    xfun = bb*(3*(tt-1)**2+4*bb*bb)/(2*(3*tt*tt+1))
    yfun = cc*(3*(tt+1)**2-4*cc*cc)/(2*(3*tt*tt+1))
    target_den = uu2+(zz-sp.I)*(sp.conjugate(zz)+sp.I)
    normalized_z = (a/2)*((zz+sp.I)*(sp.conjugate(zz)+sp.I)+uu2)/target_den
    residuals = {
        'radial_critical_value': rf2-4*(a*a-zeta*zeta)*(a*a-zeta_bar*zeta_bar)/(3*a*a),
        'critical_height_denominator': 1+rf2*kk*sp.conjugate(kk)/4-hh,
        'Roberts_critical_U_squared': rf2*fp*sp.conjugate(fp)/hh**2-uu2,
        'Roberts_critical_Z': q-rf2*fp*sp.conjugate(kk)/(2*hh)-zz,
        'image_Q': uu2+xx*xx+yy*yy-qnorm,
        'image_Q_minus_one': qnorm-1-(t-1)**3/dd,
        'Q_derivative': sp.diff(qfun, tt)-3*(tt*tt-1)**2/(3*tt*tt+1)**2,
        'X_derivative_at_fixed_t': sp.diff(xfun, bb)-(3*(tt-1)**2+12*bb*bb)/(2*(3*tt*tt+1)),
        'Y_derivative_at_fixed_t': sp.diff(yfun, cc)-3*((tt+1)**2-4*cc*cc)/(2*(3*tt*tt+1)),
        'velocity_unit_hyperbolic': vv_u_over_u**2+vv_z*sp.conjugate(vv_z)/uu2-1,
        'normalized_boundary_Joukowski': hboundary+a*a/(4*hboundary)-zeta,
        'other_cell_normalization': hboundary_other-a*a/(4*hboundary),
        'normalized_bulk_Z': normalized_z-(a/2)*(qnorm-1+2*sp.I*xx)/(qnorm+1-2*yy),
    }
    reduced = {name: sp.factor(value) for name, value in residuals.items()}
    return {name: {'residual': str(value), 'passed': value == 0}
            for name, value in reduced.items()}


def witness():
    a = math.sqrt(2)-1
    y = .13
    x = math.sqrt(a*a-y*y)
    r = 4*y/math.sqrt(3)
    zeta = complex(x, y)
    w = cmath.log((a+zeta)/(a-zeta))
    w = complex(w.real, w.imag % (2*math.pi))
    q = cmath.exp(w/2)
    t, aa = abs(q)**2, abs(q*q+1)**2
    dd = 3*t*t+1
    hh = 4*dd/(3*aa)
    u = math.sqrt(3)/2*math.sqrt(t)*aa/dd
    z = complex(q.real*(3*(t-1)**2+4*q.real*q.real),
                q.imag*(3*(t+1)**2-4*q.imag*q.imag))/(2*dd)
    qnorm = u*u+abs(z)**2
    den = qnorm+1-2*z.imag
    target = [a*u/den, a*(qnorm-1)/(2*den), a*z.real/den]
    root = cmath.sqrt(zeta-a)*cmath.sqrt(zeta+a)
    hp = (1+zeta/root)/2
    kk = (-a*a/(2*root**3))/hp
    hnorm = 1+r*r*abs(kk)**2/4
    velocity_z = -r*r*hp*kk.conjugate()/hnorm**2
    velocity = [target[0]*(2/hnorm-1), velocity_z.real, velocity_z.imag]
    return {'label': [r, x, y], 'q': [q.real, q.imag], 't': t,
            'q_target': [u, z.real, z.imag],
            'q_velocity': [u*(2/hh-1), (-2*(q-z)/hh).real, (-2*(q-z)/hh).imag],
            'normalized_target': target, 'normalized_velocity': velocity,
            'velocity_norm_squared': sum(v*v for v in velocity)/target[0]**2}


def main():
    checks = exact_controls()
    result = {'exact_controls': checks,
              'all_exact_controls_pass': all(v['passed'] for v in checks.values()),
              'witness': witness(),
              'scope': 'Exact geometry only; no FM3 value, sign certificate, or full inverse-map claim.'}
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result['all_exact_controls_pass']:
        raise SystemExit('Exact critical-image control failed')


if __name__ == '__main__':
    main()
