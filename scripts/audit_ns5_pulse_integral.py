#!/usr/bin/env python3
"""Volterra-form wave response audit, independent of the diamond evolution."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
import sympy as sp

import ns5_pulse_response as main


PARENT_SHA = '14b09cf113d00ee16d70fbfff02015fcc0ef8f114296d084070c897c4aa9b159'
OUT = main.OUT.with_name('integral_audit_20260930.json')
PROTOCOL = main.ROOT / 'docs/ns5_pulse_integral_audit_20260930.md'


def transform_identity():
    u, v = sp.symbols('u v', real=True)
    x, psi = sp.Function('X')(u, v), sp.Function('psi')(u, v)
    q = psi/sp.sqrt(x)
    original = sp.sqrt(x)*(sp.diff(q, u, v)+sp.diff(x, u)*sp.diff(q, v)/(2*x)
                            +sp.diff(x, v)*sp.diff(q, u)/(2*x))
    potential = sp.diff(x, u)*sp.diff(x, v)/(4*x*x)-sp.diff(x, u, v)/(2*x)
    return str(sp.simplify(original-sp.diff(psi, u, v)-potential*psi))


def integrate_twice(values, h):
    return cumulative_trapezoid(cumulative_trapezoid(values, dx=h, axis=0, initial=0),
                                dx=h, axis=1, initial=0)


def evaluate(n):
    nodes = np.linspace(0, main.EXTENT, n+1)
    h = main.EXTENT/n
    x, y, xu, xv = main.vacuum(nodes[:, None], nodes[None, :])
    root = np.sqrt(x)
    potential = xu*xv/(4*x*x)+np.exp(2*y)/(2*x)
    f, df = main.pulse(nodes)
    source = np.empty((n+1, n+1, 2))
    source[..., 0] = (root[:, 0]*f)[:, None]
    source[..., 1] = (root[0, :]*f)[None, :]
    psi = source.copy()
    for iteration in range(30):
        updated = source-integrate_twice(potential[..., None]*psi, h)
        error = float(np.max(abs(updated-psi)))
        psi = updated
        if error < 1e-13:
            break
    else:
        raise RuntimeError('Volterra iteration failed')
    integrand = potential[..., None]*psi
    psi_u = -cumulative_trapezoid(integrand, dx=h, axis=1, initial=0)
    psi_v = -cumulative_trapezoid(integrand, dx=h, axis=0, initial=0)
    psi_u[..., 0] += (root[:, 0]*df+xu[:, 0]*f/(2*root[:, 0]))[:, None]
    psi_v[..., 1] += (root[0, :]*df+xv[0, :]*f/(2*root[0, :]))[None, :]
    qu = psi_u/root[..., None]-psi*(xu/(2*x*root))[..., None]
    qv = psi_v/root[..., None]-psi*(xv/(2*x*root))[..., None]
    mixed_y = integrate_twice(-(qu[..., 0]*qv[..., 1]+qu[..., 1]*qv[..., 0])/4, h)
    mixed_x = integrate_twice(-2*np.exp(2*y)*mixed_y, h)
    mass_east = float(np.trapz(-np.exp(-2*y[-1])*x[-1]*xu[-1]*qv[-1, :, 0]*qv[-1, :, 1], dx=h))
    mass_north = float(np.trapz(-np.exp(-2*y[:, -1])*x[:, -1]*xv[:, -1]*qu[:, -1, 0]*qu[:, -1, 1], dx=h))
    return dict(n=n, mixed_x=float(mixed_x[-1, -1]), mixed_y=float(mixed_y[-1, -1]),
                mass_east=mass_east, mass_north=mass_north, mass_path_error=abs(mass_east-mass_north),
                iterations=iteration+1, iteration_error=error)


def calculate():
    if main.sha(main.OUT) != PARENT_SHA:
        raise ValueError('Parent response changed')
    parent = json.loads(main.OUT.read_text())
    if main.sha(Path(main.__file__)) != parent['script_sha256']:
        raise ValueError('Imported pulse/background implementation changed')
    rows = [evaluate(n) for n in (256, 512)]
    for row in rows:
        reference = next(r for r in parent['mixed'] if r['n'] == row['n'])
        row['diamond_x'] = reference['mixed_x']
        row['diamond_discrepancy'] = abs(row['mixed_x']-reference['mixed_x'])
    large, small = parent['comparisons'][-2:]
    extrapolated = (4*small['mixed_x']-large['mixed_x'])/3
    residual = transform_identity()
    checks = dict(transformation=residual == '0',
                  agreement=max(r['diamond_discrepancy'] for r in rows) < 1e-5,
                  refinement=rows[1]['diamond_discrepancy'] <= rows[0]['diamond_discrepancy']+1e-10)
    return dict(status='INDEPENDENT_VOLTERRA_CLASSICAL_RESPONSE_CHECK', parent_sha256=PARENT_SHA,
                script_sha256=main.sha(Path(__file__)), imported_script_sha256=parent['script_sha256'],
                protocol_sha256=main.sha(PROTOCOL), transform_residual=residual, rows=rows,
                amplitude_extrapolation=dict(mixed_x=extrapolated,
                    diamond_error=abs(extrapolated-parent['mixed'][-1]['mixed_x']),
                    volterra_error=abs(extrapolated-rows[-1]['mixed_x'])),
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Shares prescribed geometry and pulse, but not the primary wave evolution/integration.',
                             'Classical response only, no quantum state, entanglement prediction or string correction.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Integral response audit replay differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Integral response audit failed; report retained')
