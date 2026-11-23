#!/usr/bin/env python3
"""Finite-regulator tangent checks, not a continuum source dictionary."""

import argparse
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import expm
from scipy.integrate import quad
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report

PROTOCOL = ROOT / 'docs/holographic_bulk_state_protocol_20261001.md'
ARGUMENT = ROOT / 'docs/holographic_bulk_state_argument_20261001.md'
OUT = ROOT / 'data/derived/holographic-bulk-state-v1/report.json'
CASES = ((6, .4, 1., .3), (8, .5, .7, .4j), (10, .6, .4, 1.))
STEPS = (.001, .0005, .00025)


def reference(probability):
    raw = np.asarray(probability)
    if np.iscomplexobj(raw) and np.any(raw.imag != 0):
        raise ValueError('Probabilities must be real')
    p = np.asarray(raw.real, dtype=float)
    if (p.ndim != 1 or len(p) < 2 or not np.isfinite(p).all()
            or np.any(p <= 0) or abs(p.sum() - 1) > 1e-12):
        raise ValueError('Require a normalized faithful diagonal reference')
    return p


def hermitian(matrix, size):
    value = np.asarray(matrix, dtype=complex)
    if (value.shape != (size, size) or not np.isfinite(value).all()
            or not np.allclose(value, value.conj().T, rtol=0, atol=1e-12)):
        raise ValueError('Require a finite Hermitian matrix of matching size')
    return value


def centered_tangent(p, tangent):
    value = hermitian(tangent, len(p))
    if abs(np.trace(value)) > 1e-11:
        raise ValueError('Require a trace-zero tangent')
    return value


def sandwich_generator(probability, tangent):
    p = reference(probability)
    d = centered_tangent(p, tangent)
    return d / np.sqrt(p[:, None] * p[None, :])


def tilted_state(probability, generator, parameter):
    p = reference(probability)
    b = hermitian(generator, len(p))
    if not np.isfinite(parameter):
        raise ValueError('Require a finite path parameter')
    exponent = parameter * b
    shift = np.linalg.eigvalsh(exponent).max()
    # A scalar shift cancels in normalization and avoids exponential overflow.
    density = np.sqrt(p[:, None] * p[None, :]) * expm(exponent - shift*np.eye(len(p)))
    return density / np.trace(density).real


def acceleration(probability, generator):
    p = reference(probability)
    b = hermitian(generator, len(p))
    if abs(np.dot(p, np.diag(b))) > 1e-11:
        raise ValueError('Acceleration formula requires a centered generator')
    b2 = b @ b
    return np.sqrt(p[:, None]*p[None, :])*b2 - np.diag(p*np.dot(p, np.diag(b2)))


def bkm_coefficient(probability, tangent):
    p = reference(probability)
    d = centered_tangent(p, tangent)
    value = 0.
    for i, pi in enumerate(p):
        for j, pj in enumerate(p):
            gap = pi - pj
            if gap == 0:
                weight = 1/pi
            elif abs(gap) < .5*pj:
                weight = np.log1p(gap/pj)/gap
            else:
                weight = (np.log(pi)-np.log(pj))/gap
            value += abs(d[i, j])**2 * weight
    return float(value / 2)


def entropy(density):
    value = np.asarray(density, dtype=complex)
    if value.ndim != 2 or value.shape[0] != value.shape[1]:
        raise ValueError('Require a square density matrix')
    value = hermitian(value, len(value))
    if abs(np.trace(value) - 1) > 1e-11:
        raise ValueError('Density matrix must have unit trace')
    eigenvalues = np.linalg.eigvalsh(value)
    if np.any(eigenvalues <= 0):
        raise ValueError('Direct entropy diagnostic requires strict positivity')
    return float(-np.dot(eigenvalues, np.log(eigenvalues)))


def relative_entropy(density, probability):
    p = reference(probability)
    value = hermitian(density, len(p))
    return float(-entropy(value) - np.dot(np.diag(value).real, np.log(p)))


def oscillator_case(size, q, u, v):
    if isinstance(size, bool) or not isinstance(size, int) or size < 3:
        raise ValueError('Require integer oscillator dimension at least 3')
    if not np.isfinite(q) or not 0 < q < 1 or not np.isfinite([u, v]).all():
        raise ValueError('Require 0<q<1 and finite coefficients')
    if abs(u) + abs(v) == 0:
        raise ValueError('The insertion must be nonzero')
    p = q**np.arange(size)
    p /= p.sum()
    a = np.diag(np.sqrt(np.arange(1, size)), 1)
    x = u*a.conj().T + v*a
    excited = (x*p[None, :]) @ x.conj().T
    excited /= np.trace(excited).real
    d = excited - np.diag(p)
    b = sandwich_generator(p, d)
    return p, d, b


def run_case(size, q, u, v):
    p, d, b = oscillator_case(size, q, u, v)
    rho0 = np.diag(p)
    c = acceleration(p, b)
    predicted_q = bkm_coefficient(p, d)
    modular_acceleration = float(-np.dot(np.log(p), np.diag(c).real)/2)
    predicted_entropy = modular_acceleration - predicted_q
    h = 1e-6
    derivative = (tilted_state(p, b, h) - tilted_state(p, b, -h))/(2*h)
    rows = []
    initial_entropy = entropy(rho0)
    for h in STEPS:
        affine = (rho0 + h*d, rho0 - h*d)
        curved = (tilted_state(p, b, h), tilted_state(p, b, -h))
        affine_q = sum(relative_entropy(r, p) for r in affine)/(2*h*h)
        curved_q = sum(relative_entropy(r, p) for r in curved)/(2*h*h)
        affine_s = (sum(entropy(r) for r in affine)-2*initial_entropy)/(2*h*h)
        curved_s = (sum(entropy(r) for r in curved)-2*initial_entropy)/(2*h*h)
        rows.append(dict(step=h, affine_q=affine_q, tilted_q=curved_q,
                         affine_entropy_coefficient=affine_s,
                         tilted_entropy_coefficient=curved_s,
                         affine_q_error=abs(affine_q-predicted_q)/max(1, abs(predicted_q)),
                         tilted_q_error=abs(curved_q-predicted_q)/max(1, abs(predicted_q)),
                         affine_s_error=abs(affine_s+predicted_q)/max(1, abs(predicted_q)),
                         tilted_s_error=abs(curved_s-predicted_entropy)/max(1, abs(predicted_entropy))))
    return dict(size=size, q=q, u=[float(complex(u).real), float(complex(u).imag)],
                v=[float(complex(v).real), float(complex(v).imag)],
                predicted_q=predicted_q, modular_acceleration=modular_acceleration,
                predicted_tilted_entropy_coefficient=predicted_entropy,
                trace_tangent=float(abs(np.trace(d))),
                trace_acceleration=float(abs(np.trace(c))),
                tangent_error=float(np.linalg.norm(derivative-d)/max(1, np.linalg.norm(d))),
                rows=rows)


def shape_identity():
    g, e = sp.symbols('G epsilon', nonzero=True, real=True)
    x, y = sp.symbols('x y', real=True)
    h = sp.Matrix([[3, 1], [1, 2]])
    force = sp.Matrix([2, -1])
    vector = sp.Matrix([x, y])
    functional = (vector.T*h*vector)[0]/(8*g) + e*(force.T*vector)[0]
    stationary = -4*g*e*h.inv()*force
    replacement = dict(zip((x, y), stationary))
    residual = [sp.simplify(sp.diff(functional, z).subs(replacement)) for z in (x, y)]
    on_shell = sp.simplify(functional.subs(replacement))
    predicted = -2*g*e**2*(force.T*h.inv()*force)[0]
    return dict(stationarity=[str(r) for r in residual],
                on_shell=str(on_shell), identity_residual=str(sp.simplify(on_shell-predicted)))


def schmidt_reduction():
    n, q = 5, .4
    p = q**np.arange(n)
    p /= p.sum()
    root = np.diag(np.sqrt(p))
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    right, left = .7*a.T+.1j*a, .2*a+.3j*a.T
    omega = root.ravel()
    excited = (np.kron(right, np.eye(n))+np.kron(np.eye(n), left)) @ omega
    coefficients = excited.reshape(n, n)
    direct = coefficients @ coefficients.conj().T
    direct /= np.trace(direct).real

    def reduced(transpose):
        x = right + root @ transpose @ np.diag(1/np.sqrt(p))
        result = (x*p[None, :]) @ x.conj().T
        return result/np.trace(result).real

    return dict(correct_error=float(np.linalg.norm(direct-reduced(left.T))),
                wrong_adjoint_error=float(np.linalg.norm(direct-reduced(left.conj().T))))


def matrix_hessian(density, tangent):
    rho = np.asarray(density, dtype=complex)
    if rho.ndim != 2 or rho.shape[0] != rho.shape[1]:
        raise ValueError('Require a square reference density')
    rho = hermitian(rho, len(rho))
    d = centered_tangent(np.diag(rho), tangent)
    values, vectors = np.linalg.eigh(rho)
    return bkm_coefficient(values, vectors.conj().T @ d @ vectors)


def reference_variation():
    rho = np.diag([.4, .6])
    d = np.array([[.1, .07j], [-.07j, -.1]])
    d1 = np.array([[.02, .03], [.03, -.02]])
    r = np.array([[.05, .01j], [-.01j, -.05]])

    def integrand(s, reference_term):
        resolvent = np.linalg.inv(rho + s*np.eye(2))
        if reference_term:
            value = -np.trace(r @ resolvent @ d @ resolvent @ d @ resolvent)
        else:
            value = np.trace(d1 @ resolvent @ d @ resolvent)
        if abs(value.imag) > 1e-12:
            raise AssertionError('Expected a real Hessian variation')
        return float(value.real)

    tangent_part, tangent_error = quad(integrand, 0, np.inf, args=(False,), epsabs=1e-12)
    reference_part, reference_error = quad(integrand, 0, np.inf, args=(True,), epsabs=1e-12)
    predicted = tangent_part + reference_part
    rows = []
    for h in (1e-4, 5e-5, 1e-5):
        numeric = (matrix_hessian(rho+h*r, d+h*d1)-matrix_hessian(rho-h*r, d-h*d1))/(2*h)
        rows.append(dict(step=h, derivative=numeric,
                         scaled_error=abs(numeric-predicted)/max(1, abs(predicted))))
    return dict(tangent_part=tangent_part, reference_part=reference_part,
                predicted=predicted, integration_error_estimate=tangent_error+reference_error,
                rows=rows, physical_reference_correction_computed=False)


def calculate():
    cases = [run_case(*case) for case in CASES]
    shape = shape_identity()
    schmidt = schmidt_reduction()
    variation = reference_variation()
    checks = dict(
        tangent=all(r['tangent_error'] < 1e-6 for r in cases),
        traces=all(max(r['trace_tangent'], r['trace_acceleration']) < 1e-11 for r in cases),
        hessian=all(max(r['rows'][-1]['affine_q_error'], r['rows'][-1]['tilted_q_error']) < 1e-4 for r in cases),
        entropy_acceleration=all(max(r['rows'][-1]['affine_s_error'], r['rows'][-1]['tilted_s_error']) < 1e-4 for r in cases),
        omitted_acceleration_detected=any(abs(r['modular_acceleration']) > 1e-3 for r in cases),
        stationary_shape=shape['stationarity'] == ['0', '0'] and shape['identity_residual'] == '0',
        schmidt_reduction=schmidt['correct_error'] < 1e-12,
        wrong_transpose_rejected=schmidt['wrong_adjoint_error'] > 1e-3,
        reference_variation=variation['rows'][-1]['scaled_error'] < 1e-7,
        omitted_reference_detected=abs(variation['reference_part']) > 1e-4)
    return dict(script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                argument_sha256=sha(ARGUMENT),
                versions=dict(python=platform.python_version(), numpy=np.__version__,
                              scipy=scipy.__version__, sympy=sp.__version__),
                cases=cases, shape=shape, schmidt=schmidt, reference_variation=variation,
                checks=checks, all_checks_pass=all(checks.values()),
                continuum_source_matched=False, gravitational_order_matched=False,
                selected_diagram_reproduced=False, new_physics=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen state dictionary report already exists')
    result = calculate()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Finite state dictionary replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result['checks'], indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('State dictionary gate failed; report retained')
    print('Finite-regulator tangent result only; no continuum source or order-G match')


if __name__ == '__main__':
    main()
