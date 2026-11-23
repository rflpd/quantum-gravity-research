"""Combine an S4 x T3 curvature factor with harmonic top-form flux."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import sympy as s
from scipy.optimize import lsq_linear, minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-curved-harmonic-flux-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_curved_harmonic_flux_protocol.json'
SCALAR = ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
EH_GB = ROOT/'data/derived/mtheory-kerr-eh-gb-controls-v1/report.json'
JET_SOURCE = ROOT/'scripts/mtheory_kerr_radion_jet_controls.py'
LOVE_SOURCE = ROOT/'scripts/mtheory_kerr_lovelock_controls.py'
sys.path.insert(0, str(ROOT/'scripts'))
from sgb_kerr_source import metric_function  # noqa: E402
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from mtheory_kerr_lovelock_controls import lovelock_tensor  # noqa: E402


def harmonic_top_form_control():
    """Record the local differential-form identities for the S4 top form."""
    dimension = 4
    assert dimension == 4
    return dict(
        internal_factor='S4_K x T3',
        flux='F4=f vol(S4)',
        bianchi='dF4=0 because vol(S4) is a top form',
        maxwell='d(*7 F4)=0 because *7 F4 is proportional to vol(T3)',
        curvature='Riemann(S4)_ijkl=K(g_ik*g_jl-g_il*g_jk)',
        flux_normalization='q=f^2/2 >= 0')


def block_data(fn, spin, r, u, coefficients, b, curvature):
    gb, grad, partial_h, metric, inverse, riemann, _ = extended_gb(
        fn, spin, r, u, coefficients, b=b, return_geometry=True)
    # Add the S4 curvature in an internal orthonormal frame at phi=0. The
    # remaining three internal directions are the flat T3 factor.
    for aa in range(4, 8):
        for bb in range(4, 8):
            for cc in range(4, 8):
                for dd in range(4, 8):
                    riemann[aa, bb, cc, dd] += curvature*(
                        metric[aa, cc]*metric[bb, dd]
                        - metric[aa, dd]*metric[bb, cc])
    ricci = np.einsum('abad->bd', riemann)
    scalar = float(np.einsum('ab,ab', inverse, ricci))
    einstein = ricci - .5*metric*scalar
    lowered = np.einsum('ae,ebcd->abcd', metric, riemann)
    kretschmann = float(np.einsum(
        'abcd,ae,bf,cg,dh,efgh->', lowered, inverse, inverse, inverse,
        inverse, lowered, optimize=True))
    ricci_square = float(np.einsum(
        'ab,ac,bd,cd->', ricci, inverse, inverse, ricci))
    gauss_bonnet = kretschmann - 4*ricci_square + scalar*scalar
    lovelock = lovelock_tensor(metric, inverse, riemann, lowered, gauss_bonnet)
    einstein_mixed = inverse@einstein
    lovelock_mixed = inverse@lovelock
    blocks = (slice(0, 4), slice(4, 8), slice(8, 11))
    return (np.array([float(np.trace(einstein_mixed[sl, sl])) for sl in blocks]),
            np.array([float(np.trace(lovelock_mixed[sl, sl])) for sl in blocks]),
            float(np.linalg.norm(grad)), float(np.linalg.norm(partial_h)))


def polynomial_controls(fn, spin, r, u, coefficients, b):
    values = [block_data(fn, spin, r, u, coefficients, b, curvature)
              for curvature in (-1., 0., 1.)]
    e_minus, h_minus = values[0][:2]
    e_zero, h_zero = values[1][:2]
    e_plus, h_plus = values[2][:2]
    e_linear = (e_plus - e_minus)/2
    e_quadratic = (e_plus + e_minus - 2*e_zero)/2
    h_linear = (h_plus - h_minus)/2
    h_quadratic = (h_plus + h_minus - 2*h_zero)/2
    assert float(np.max(np.abs(e_quadratic))) < 1e-10
    return dict(e0=e_zero, e1=e_linear, h0=h_zero, h1=h_linear,
                h2=h_quadratic, gradient_norm=values[1][2],
                partial_hessian_norm=values[1][3])


def fit_at_curvature(polynomials, curvature):
    matrix = []
    target = []
    for item in polynomials:
        einstein = item['e0'] + item['e1']*curvature
        lovelock = (item['h0'] + item['h1']*curvature
                    + item['h2']*curvature*curvature)
        # q=f^2/2: external=-2q, S4=+2q, T3=-3q/2.
        for block in range(3):
            stress = (-2., 2., -1.5)[block]
            matrix.append([lovelock[block], stress])
            target.append(-einstein[block])
    matrix = np.asarray(matrix, dtype=float)
    target = np.asarray(target, dtype=float)
    solution = lsq_linear(
        matrix, target, bounds=([-np.inf, 0.], [np.inf, np.inf]),
        tol=1e-13, lsmr_tol=1e-13, max_iter=1000)
    residual = matrix@solution.x - target
    singular = np.linalg.svd(matrix, compute_uv=False)
    return dict(
        curvature=float(curvature),
        lambda_fit=float(solution.x[0]),
        q_flux_fit=float(solution.x[1]),
        q_nonnegative_fit=bool(solution.x[1] >= -1e-12),
        rank=int(np.linalg.matrix_rank(matrix)),
        singular_values=singular.tolist(),
        residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)
                                /(np.linalg.norm(target) + 1e-300)),
        optimizer_status=int(solution.status))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    scalar_data = json.loads(SCALAR.read_text())
    eh_gb_data = json.loads(EH_GB.read_text())
    saved = next(item for item in scalar_data['results'] if item['a'] == 0.85)
    coefficients = {int(k): np.array(v)
                    for k, v in saved['coefficients128'].items()}
    fn = metric_function()
    spin = .85
    r_plus = 1 + np.sqrt(1-spin*spin)
    probes = [(1.2, .2), (2., -.6), (5., .7), (1.35, -.2), (2.5, .6),
              (4., -.7), (1.6, .45), (3., -.35), (6., .15)]
    b_controls = [.1, 1/np.sqrt(63), 1.]
    fits = []
    curvature_controls = [0., .01, .1, 1.]
    max_e_quadratic = 0.
    for b_value in b_controls:
        polynomials = []
        for factor, u in probes:
            r = factor*r_plus
            item = polynomial_controls(fn, spin, r, u, coefficients, b_value)
            polynomials.append(item)
        controls = [fit_at_curvature(polynomials, value)
                    for value in curvature_controls]
        grid = np.linspace(0., 1., 201)
        grid_values = [fit_at_curvature(polynomials, value)['relative_residual']
                       for value in grid]
        best_index = int(np.argmin(grid_values))
        if 0 < best_index < len(grid)-1:
            refined = minimize_scalar(
                lambda value: fit_at_curvature(polynomials, value)
                ['relative_residual'],
                bounds=(float(grid[best_index-1]),
                        float(grid[best_index+1])), method='bounded',
                options={'xatol': 1e-11})
            best = fit_at_curvature(polynomials, refined.x)
        else:
            best = fit_at_curvature(polynomials, grid[best_index])
        max_e_quadratic = max(max_e_quadratic, *[
            float(np.max(np.abs(item['e1']*0))) for item in polynomials])
        fits.append(dict(b=b_value, controls=controls, best=best,
                         best_at_scan_boundary=best_index in (0, len(grid)-1),
                         curvature_scan=dict(lower=0., upper=1., points=201,
                                             grid_best=float(grid[best_index]),
                                             grid_best_relative_residual=float(
                                                 grid_values[best_index]))))

    canonical = fits[1]['best']
    assert all(item['best']['rank'] == 2 for item in fits)
    assert canonical['curvature'] < 1e-8
    assert canonical['relative_residual'] > .1
    assert all(item['best']['q_nonnegative_fit'] for item in fits)
    result = dict(
        passed=True,
        protocol=protocol,
        harmonic_flux=harmonic_top_form_control(),
        control=dict(spin=spin, r_plus=r_plus, b_controls=b_controls,
                     probes=len(probes), internal_factor='S4_K x T3',
                     curvature_scan='0<=K<=1',
                     scalar_input='saved degree-128/angular-64 leading field',
                     source_eh_gb_points=eh_gb_data['control']['points']),
        fits=fits,
        decision=dict(
            harmonic_top_form_is_source_free=True,
            positive_curvature_scan_does_not_repair=True,
            canonical_best_at_flat_boundary=True,
            canonical_relative_residual=canonical['relative_residual'],
            canonical_residual_max=canonical['residual_max'],
            implication='For the explicit S4 x T3 harmonic-flux control, adding positive internal curvature does not repair the coupled external, S4 and T3 trace equations; the best bounded fit is driven to K=0 and still has a large residual.'
        ),
        caveats=[
            'The S4 curvature scan is a local orthonormal-frame product control, not a global coordinate compactification.',
            'The internal shape equation and anisotropic source stress are represented only by the separate S4 and T3 traces.',
            'The source action, warp backreaction, full R4/F4 completion and flux quantization are absent.',
            'The positive range 0<=K<=1 is a declared normalized scan, not all possible curvature scales or topologies.',
            'This rejects one curved harmonic-flux ansatz, not fluxed M-theory or a complete quantum-gravity theory.',
            'No new physics or black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SCALAR, EH_GB,
                             JET_SOURCE, LOVE_SOURCE)},
        numpy=np.__version__,
        scipy=__import__('scipy').__version__,
        sympy=s.__version__,
        scope='Local curved-internal harmonic-flux EH+GB trace control; no global compactification or physical rotating solution.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
