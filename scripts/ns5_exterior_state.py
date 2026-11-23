#!/usr/bin/env python3
"""Linear exterior ground-state receiver, with box and continuum IR audits."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.request

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import expit
import sympy as sp

import ns5_quantum_response_map as parent


ROOT = parent.ROOT
OUT = ROOT / 'data/derived/ns5-exterior-state-v1/report.json'
RAW = ROOT / 'data/raw/ns5-exterior-state-v1'
PROTOCOL = ROOT / 'docs/ns5_exterior_state_protocol_20260930.md'
PARENT_SHA = '617e15f4fb8b5938b72e83bb6f622f7d975cdbad294299c97050c27ec2558e7e'
BOXES = ((16, .02), (24, .02), (32, .02), (24, .01), (32, .01), (32, .005))
sha = parent.cubic.base.sha


def sources(fetch=False):
    if sha(parent.OUT) != PARENT_SHA:
        raise ValueError('Quantum-map parent changed')
    previous = json.loads(parent.OUT.read_text())
    if sha(Path(parent.__file__)) != previous['script_sha256']:
        raise ValueError('Quantum-map script changed')
    parent.sources()
    path, receipt = RAW / 'math-ph_0002021v1.pdf', RAW / 'math-ph_0002021v1.json'
    if fetch and not path.exists():
        url = 'https://arxiv.org/pdf/math-ph/0002021v1'
        with urllib.request.urlopen(url, timeout=60) as response:
            data, resolved = response.read(12*1024**2+1), response.url
        if not data.startswith(b'%PDF') or len(data) > 12*1024**2:
            raise ValueError('Unexpected source payload')
        RAW.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
        record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if record['sha256'] != sha(path) or record['bytes'] != path.stat().st_size:
        raise ValueError('Source receipt mismatch')
    return [record]


def potential(x):
    f = expit(2*np.asarray(x))
    return 2*f-f*f


def zero_mode(x):
    x = np.asarray(x)
    return np.exp(.5*np.logaddexp(0, 2*x))*np.logaddexp(0, -2*x)


def coordinates(u, v):
    U, W = 2*np.exp(np.asarray(u)/np.sqrt(2))-1, 2*np.exp(-np.asarray(v)/np.sqrt(2))-1
    if np.any(U <= 0) or np.any(W <= 0):
        raise ValueError('Receiver outside selected static exterior')
    return .5*np.log(U/W), .5*np.log(U*W), 1+U*W


def symbolic():
    z, U, W = sp.symbols('z U W', positive=True)
    f = z/(1+z)
    dx = lambda value: 2*z*sp.diff(value, z)
    v = 2*f-f*f
    yg = sp.sqrt(1+z)
    y0 = yg*sp.log(1+1/z)
    psi, px, pt = sp.symbols('psi px pt', real=True)
    raw = (pt**2-(px-f*psi)**2)/2
    canonical = (pt**2-px**2-v*psi**2)/2
    divergence = dx(f)*psi**2/2+f*psi*px
    tu = xu = (U+1)/(2*sp.sqrt(2)*U)
    tv, xv = (W+1)/(2*sp.sqrt(2)*W), -(W+1)/(2*sp.sqrt(2)*W)
    metric = U*W/(1+U*W)
    residuals = dict(potential=v-dx(f)-f*f,
                     action_divergence=raw-canonical-divergence,
                     zero_decay=-dx(dx(y0))+v*y0,
                     zero_grow=-dx(dx(yg))+v*yg,
                     zero_wronskian=yg*dx(y0)-dx(yg)*y0+2,
                     map_uu=metric*(-tu**2+xu**2),
                     map_vv=metric*(-tv**2+xv**2),
                     map_uv=metric*(-2*tu*tv+2*xu*xv)+(U+1)*(W+1)/(2*(1+U*W)))
    # In conformal static coordinates L^2 R = -(log f)''/f.
    residuals['curvature'] = -dx(dx(sp.log(f)))/f-4/(1+z)
    reduced = {key: str(sp.simplify(value)) for key, value in residuals.items()}
    limits = dict(horizon_slope=str(sp.limit(dx(y0), z, 0, dir='+')),
                  right_decay_coefficient=str(sp.limit(sp.sqrt(z)*y0, z, sp.oo)))
    return dict(residuals=reduced, limits=limits,
                all_zero=all(value == '0' for value in reduced.values()) and
                limits == dict(horizon_slope='-2', right_decay_coefficient='1'))


def receiver_quadrature(order):
    nodes, weights = leggauss(order)
    s, weights = .44+.04*nodes, .04*weights
    weights *= parent.receiver_bump(s)/parent.receiver_integral()
    u, v = np.meshgrid(s, s, indexing='ij')
    t, x, X = coordinates(u, v)
    weights = (weights[:, None]*weights[None, :]).ravel()
    return dict(t=t.ravel(), x=x.ravel(), X=X.ravel(), weights=weights,
                constant=float(weights.sum()))


def spectrum_sums(omega, contributions):
    below = omega < 1
    result = dict(variance=float(contributions.sum()),
                  subgap=float(contributions[below].sum()),
                  filtered_subgap=float(np.sum(contributions[below]*np.cos(np.pi*omega[below]/2)**2)))
    result['above'] = {str(cut): float(contributions[omega > cut].sum()) for cut in (64, 128, 256)}
    return result


def box_receiver(xgrid, omega, eigenvectors, order):
    q = receiver_quadrature(order)
    dx = xgrid[1]-xgrid[0]
    left = np.searchsorted(xgrid, q['x'], side='right')-1
    if np.any(left < 0) or np.any(left+1 >= len(xgrid)):
        raise ValueError('Receiver not contained in interior interpolation grid')
    fraction = (q['x']-xgrid[left])/dx
    weight = q['weights']/np.sqrt(q['X']*dx)
    contributions = np.empty(len(omega))
    for start in range(0, len(omega), 128):
        stop = min(start+128, len(omega))
        modes = ((1-fraction[:, None])*eigenvectors[left, start:stop]
                 + fraction[:, None]*eigenvectors[left+1, start:stop])
        phase = np.exp(-1j*q['t'][:, None]*omega[None, start:stop])
        overlap = np.sum(weight[:, None]*phase*modes, axis=0)
        contributions[start:stop] = abs(overlap)**2/(2*omega[start:stop])
    return dict(order=order, receiver_constant=q['constant'], **spectrum_sums(omega, contributions))


def box_case(case):
    B, dx = case
    intervals = round(2*B/dx)
    if abs(intervals*dx-2*B) > 1e-10:
        raise ValueError('Box spacing does not divide length')
    x = np.linspace(-B, B, intervals+1)[1:-1]
    diagonal = 2/dx**2+potential(x)
    off = np.full(len(x)-1, -1/dx**2)
    eigenvalues, vectors = eigh_tridiagonal(diagonal, off, lapack_driver='stemr')
    if np.min(eigenvalues) <= 0:
        raise ValueError('Nonpositive box spectrum')
    omega = np.sqrt(eigenvalues)
    quadratures = [box_receiver(x, omega, vectors, n) for n in (48, 64)]
    result = dict(B=B, dx=dx, modes=len(x), min_eigenvalue=float(eigenvalues[0]),
                  max_frequency=float(omega[-1]), subgap_modes=int(np.sum(omega < 1)),
                  quadratures=quadratures,
                  quadrature_relative_error=relative(quadratures[0]['variance'], quadratures[1]['variance']))
    print('Box complete: B=%s dx=%s variance=%.12g' % (B, dx, quadratures[-1]['variance']), flush=True)
    return result


def subgap_mode(E, B, x):
    if not 0 < E < 1:
        raise ValueError('Expected 0 < E < 1')
    if np.any(np.abs(x) > B):
        raise ValueError('Evaluation points outside integration interval')
    def rhs(s, y):
        return [y[1], (potential(s)-E*E)*y[0]]
    sol = solve_ivp(rhs, (B, -B), [1., -np.sqrt(1-E*E)], method='DOP853',
                    rtol=1e-11, atol=1e-13, max_step=.05, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    y, yp = sol.y[:, -1]
    incoming = .5*np.exp(1j*E*B)*(y-1j*yp/E)
    outgoing = .5*np.exp(-1j*E*B)*(y+1j*yp/E)
    return sol.sol(x)[0]/incoming, float(abs(outgoing/incoming)**2), sol.nfev


def subgap_case(case):
    E, B = case
    q = receiver_quadrature(64)
    mode, reflection, nfev = subgap_mode(E, B, q['x'])
    amplitude = np.sum(q['weights']*np.exp(-1j*E*q['t'])*mode/np.sqrt(q['X']))
    density = float(abs(amplitude)**2/(4*np.pi*E))
    return dict(E=E, B=B, density=density, density_over_E=density/E,
                reflection_probability=reflection, nfev=nfev)


def relative(a, b):
    return float(abs(a-b)/abs(b))


def subgap_nodes(order):
    nodes, weights = leggauss(order)
    theta = (nodes+1)*np.pi/4
    return np.sin(theta), weights*np.pi/4*np.cos(theta)


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    if workers == 1:
        boxes = list(map(box_case, BOXES))
    else:
        with ProcessPoolExecutor(max_workers=min(workers, 6)) as pool:
            boxes = list(pool.map(box_case, BOXES))
    cases = [(float(E), 16) for order in (48, 96) for E in subgap_nodes(order)[0]]
    ir_cases = [(1/denominator, B) for B in (12, 16) for denominator in (16, 32, 64, 128)]
    if workers == 1:
        rows = list(map(subgap_case, cases+ir_cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            rows = list(pool.map(subgap_case, cases+ir_cases))
    integrals, offset = [], 0
    for order in (48, 96):
        E, weights = subgap_nodes(order)
        subset = rows[offset:offset+order]
        density = np.array([r['density'] for r in subset])
        integrals.append(dict(order=order, unfiltered=float(weights@density),
                              filtered=float(np.sum(weights*density*np.cos(np.pi*E/2)**2))))
        offset += order
    ir = rows[offset:]
    q = receiver_quadrature(64)
    slope = float(np.sum(q['weights']*np.logaddexp(0, -2*q['x']))**2/(4*np.pi))
    fine = boxes[-1]['quadratures'][-1]
    lookup = {(r['B'], r['dx']): r['quadratures'][-1] for r in boxes}
    diagnostics = dict(dx_relative_error=relative(lookup[32, .01]['variance'], fine['variance']),
                       box_relative_error=relative(lookup[24, .01]['variance'], lookup[32, .01]['variance']),
                       tail_above_256_fraction=fine['above']['256']/fine['variance'],
                       continuum_quadrature_error=relative(integrals[0]['filtered'], integrals[1]['filtered']),
                       continuum_box_filtered_error=relative(fine['filtered_subgap'], integrals[1]['filtered']),
                       ir_slope_relative_error=relative(ir[-1]['density_over_E'], slope),
                       ir_boundary_relative_error=relative(ir[3]['density_over_E'], ir[-1]['density_over_E']))
    checks = dict(symbolic=algebra['all_zero'], positive_boxes=all(b['min_eigenvalue'] > 0 for b in boxes),
                  receiver_normalized=all(abs(b['quadratures'][-1]['receiver_constant']-1) < 1e-9 for b in boxes),
                  receiver_quadrature=all(b['quadrature_relative_error'] < .002 for b in boxes),
                  dx=diagnostics['dx_relative_error'] < .02,
                  box=diagnostics['box_relative_error'] < .01,
                  tail=diagnostics['tail_above_256_fraction'] < .001,
                  continuum_quadrature=diagnostics['continuum_quadrature_error'] < .002,
                  continuum_box=diagnostics['continuum_box_filtered_error'] < .05,
                  ir_slope=diagnostics['ir_slope_relative_error'] < .002,
                  ir_boundary=diagnostics['ir_boundary_relative_error'] < .001)
    corners = coordinates(np.array([0, 0, .5, .5]), np.array([0, .5, 0, .5]))
    support = coordinates(np.array([.4, .4, .48, .48]), np.array([.4, .48, .4, .48]))
    geometry = {}
    for name, values in (('diamond', corners), ('receiver_support', support)):
        t, x, X = values
        geometry[name] = dict(t_min=float(min(t)), t_max=float(max(t)), x_min=float(min(x)),
                              x_max=float(max(x)), X_min=float(min(X)), X_max=float(max(X)),
                              f_min=float(min(expit(2*x))))
    return dict(status='LINEAR_EXTERIOR_REFERENCE_NOT_INTERACTING_STRING_STATE', sources=metadata,
                parent_sha256=PARENT_SHA, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                requested_workers=workers, symbolic=algebra, geometry=geometry, boxes=boxes,
                continuum_subgap=rows[:offset], subgap_integrals=integrals, ir_cases=ir,
                analytic_ir_slope=slope, diagnostics=diagnostics, checks=checks, all_checks_pass=all(checks.values()),
                normalization='Var(R)=epsilon*reported_variance; epsilon=hbar/C; dimensionless L=1 frequencies',
                limitations=['Full linear field of the retained singlet sector, not all string or spectator modes.',
                             'Static exterior ground state is not a qualified globally horizon-regular NS5 state.',
                             'Finite-box and lattice convergence is evidence, not a rigorous continuum error bound.',
                             'No interacting quantum backreaction, entanglement prediction or new-physics claim.',
                             'No physical value assigned to epsilon without parent normalization and spectator volume.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=32, choices=range(1, 33))
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Exterior state exact replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'diagnostics', 'subgap_integrals', 'ir_cases', 'geometry')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Exterior state gate failed; report retained')
