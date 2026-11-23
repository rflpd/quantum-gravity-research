#!/usr/bin/env python3
"""Small separated E/L Wick and scalar-kernel check (standard library only).

No metric inverse, integration, source averaging, or parent module imports.
"""
import argparse
import cmath
from collections import Counter
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DELTA = 1.5
M2 = -0.75
NORM = 1 / math.sqrt(2 * math.pi)


def matchings(items):
    if not items:
        yield []
        return
    for i in range(1, len(items)):
        for tail in matchings(items[1:i] + items[i + 1:]):
            yield [(items[0], items[i])] + tail


def wick_counts():
    counts = Counter()
    for pairs in matchings(list(range(8))):
        edges = Counter(tuple(sorted((a // 2, b // 2))) for a, b in pairs)
        if any(a == b for a, b in edges):
            counts['same_vertex_excluded'] += 1
        elif edges[(0, 1)] == 2 and edges[(2, 3)] == 2:
            counts['vacuum_normalization_subtracted'] += 1
        elif edges[(0, 2)] == 2 and edges[(1, 3)] == 2:
            counts['mean_bX_cY'] += 1
        elif edges[(0, 3)] == 2 and edges[(1, 2)] == 2:
            counts['mean_cX_bY'] += 1
        elif all(edges[e] == 1 for e in ((0, 2), (0, 3), (1, 2), (1, 3))):
            counts['cross'] += 1
        else:
            counts['line'] += 1
    assert dict(counts) == {
        'same_vertex_excluded': 45, 'vacuum_normalization_subtracted': 4,
        'mean_bX_cY': 4, 'mean_cX_bY': 4, 'cross': 16, 'line': 32,
    }
    return dict(counts)


def scalar_jet(tau, r, chi, tau_source, chi_source=0, lorentzian=False):
    """B and derivatives in (tau,r,chi) or (t,r,chi), including d_tau/d_t=i."""
    a = math.sqrt(r * r - 1)
    q = tau - tau_source
    d = 2 * (r * math.cosh(chi - chi_source) - a * cmath.cos(q))
    dd = [2 * a * cmath.sin(q),
          2 * (math.cosh(chi - chi_source) - r / a * cmath.cos(q)),
          2 * r * math.sinh(chi - chi_source)]
    if lorentzian:
        dd[0] *= 1j
    value = NORM * d ** (-DELTA)
    return [value] + [-DELTA * value * x / d for x in dd]


def stress(u, v, r, lorentzian=False):
    n = r * r - 1
    g = [(-n if lorentzian else n), 1 / n, r * r]
    trace = sum(u[i + 1] * v[i + 1] / g[i] for i in range(3)) + M2 * u[0] * v[0]
    return [[(u[i + 1] * v[j + 1] + v[i + 1] * u[j + 1]) / 2
             - (g[i] * trace / 2 if i == j else 0)
             for j in range(3)] for i in range(3)]


def tensor(a, b, factor=1):
    return [factor * a[i][j] * b[k][l]
            for i in range(3) for j in range(3)
            for k in range(3) for l in range(3)]


def norm(v):
    return math.sqrt(sum(abs(x) ** 2 for x in v))


def relative(a, b):
    return norm([x - y for x, y in zip(a, b)]) / max(norm(a), norm(b), 1e-300)


def finite_case(eps, s):
    r, t = 5 / 3, math.log(2)
    xb = scalar_jet(math.pi / 2, r, 0, math.pi / 2)
    xc = scalar_jet(math.pi / 2, r, 0, 1j * s)
    yb = scalar_jet(1j * t, r, 0, math.pi / 2, lorentzian=True)
    # Positive-frequency observation-first: t-i*eps -> tau=eps+i*t.
    greater = scalar_jet(eps + 1j * t, r, 0, 1j * s, lorentzian=True)
    lesser = scalar_jet(-eps + 1j * t, r, 0, 1j * s, lorentzian=True)
    causal = [1j * (a - b) for a, b in zip(greater, lesser)]
    average = [(a + b) / 2 for a, b in zip(greater, lesser)]
    sx = stress(xb, xc, r)
    # Forward: lesser and +i/2; backward: greater and -i/2. Cap: +1/2.
    mf = tensor(sx, stress(yb, lesser, r, True), 8)
    mb = tensor(sx, stress(yb, greater, r, True), 8)
    action = [1j * (f - b) / 4 for f, b in zip(mf, mb)]
    expected = tensor(sx, stress(yb, causal, r, True), -2)
    sgg, sll = stress(greater, greater, r, True), stress(lesser, lesser, r, True)
    disc_stress = [[1j * (sgg[i][j] - sll[i][j]) for j in range(3)] for i in range(3)]
    polarized = stress(average, causal, r, True)
    mean = tensor(stress(xb, xb, r), disc_stress, -0.5)
    swapped_f = tensor(stress(xc, xc, r), stress(yb, yb, r, True), 2)
    swapped_b = list(swapped_f)
    swapped_action = [1j * (f - b) / 4 for f, b in zip(swapped_f, swapped_b)]
    # Full finite contour banks: cap-to-fold scalar also changes at finite eps.
    ybg = scalar_jet(eps + 1j * t, r, 0, math.pi / 2, lorentzian=True)
    ybl = scalar_jet(-eps + 1j * t, r, 0, math.pi / 2, lorentzian=True)
    bavg = [(a + b) / 2 for a, b in zip(ybg, ybl)]
    bc = [1j * (a - b) for a, b in zip(ybg, ybl)]
    qg, ql = stress(ybg, greater, r, True), stress(ybl, lesser, r, True)
    full_action = [1j * (a - b) / 4 for a, b in zip(tensor(sx, ql, 8), tensor(sx, qg, 8))]
    p1, p2 = stress(bavg, causal, r, True), stress(bc, average, r, True)
    full_identity = tensor(sx, [[p1[i][j] + p2[i][j] for j in range(3)] for i in range(3)], -2)
    # A holomorphic scalar spectator checks the extra product term, not a graviton model.
    gg, gl = 1 + complex(.3, .2) * eps, 1 - complex(.3, .2) * eps
    with_spectator = [1j * (gl * a - gg * b) / 4
                      for a, b in zip(tensor(sx, ql, 8), tensor(sx, qg, 8))]
    complete_product = [[(gg + gl) / 2 * (p1[i][j] + p2[i][j])
                         + 1j * (gg - gl) * (qg[i][j] + ql[i][j]) / 2
                         for j in range(3)] for i in range(3)]
    spectator_expected = tensor(sx, complete_product, -2)
    branch_scale = max((norm(tensor(sx, ql, 8)) + norm(tensor(sx, qg, 8))) / 4, 1e-300)
    idx = ((0 * 3 + 1) * 3 + 0) * 3 + 1  # (tau,r ; t,r)
    return dict(epsilon=eps, cross_action_component=action[idx],
                cross_action_norm=norm(action), selected_mean_action_norm=norm(mean),
                scalar_causal_value=causal[0],
                branch_vs_polarized_relative=relative(action, expected),
                branch_residual_over_branch_size=norm([a - b for a, b in zip(action, expected)])
                / max((norm(mf) + norm(mb)) / 4, 1e-300),
                composite_polarization_relative=relative(
                    [x for row in disc_stress for x in row],
                    [2 * x for row in polarized for x in row]),
                swapped_mean_action_norm=norm(swapped_action),
                full_contour_cross_component=full_action[idx],
                full_contour_vs_fixed_spectator_difference=norm([a - b for a, b in zip(full_action, action)]),
                full_contour_identity_residual=norm([a - b for a, b in zip(full_action, full_identity)]) / branch_scale,
                cap_scalar_bank_jet_difference=norm([a - b for a, b in zip(ybg, ybl)]),
                analytic_spectator_component=with_spectator[idx],
                analytic_spectator_identity_residual=norm([a - b for a, b in zip(with_spectator, spectator_expected)]) / branch_scale,
                reversed_sign_relative=relative(action, [-x for x in expected]))


def exact_timelike():
    dxc, dyb = complex(10 / 3, -21 / 2), complex(10 / 3, -2)
    xb = NORM * (2 / 3) ** (-1.5)
    xc, yb = NORM * dxc ** (-1.5), NORM * dyb ** (-1.5)
    yc = 2 * NORM * (7 / 3) ** (-1.5)
    sx = -585 / (64 * dxc) * xb * xc
    sy = -45 * complex(6, 1) / (56 * dyb) * yb * yc
    return dict(D_Xc=dxc, D_Yb=dyb, D_Yc=-7 / 3,
                B_Xb=xb, B_Xc=xc, B_Yb=yb, B_Yc_causal=yc,
                S_X_tau_r=sx, S_Y_t_r=sy,
                raw_iDisc_cross_component=8 * sx * sy,
                cross_action_component=-2 * sx * sy,
                selected_mean_action_component=0,
                selected_mean_action_norm=0)


def encode(value):
    if isinstance(value, complex):
        return {'real': value.real, 'imag': value.imag}
    raise TypeError(type(value).__name__)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    exact = exact_timelike()
    timelike = [finite_case(e, math.log(8)) for e in (1e-3, 1e-5, 1e-7, 1e-9)]
    spacelike = [finite_case(e, math.log(2.5)) for e in (1e-3, 1e-5, 1e-7, 1e-9)]
    for case in timelike:
        case['component_relative_to_exact'] = abs(
            case['cross_action_component'] / exact['cross_action_component'] - 1)
        case['full_contour_component_relative_to_exact'] = abs(
            case['full_contour_cross_component'] / exact['cross_action_component'] - 1)
    checks = {
        'nonzero_exact_cross_component': abs(exact['cross_action_component']) > 1e-6,
        'timelike_limit': timelike[-1]['component_relative_to_exact'] < 1e-12,
        'mean_timelike_limit': timelike[-1]['selected_mean_action_norm'] < 1e-7,
        'spacelike_control': spacelike[-1]['cross_action_norm'] < 1e-7,
        'branch_factor': all(c['branch_residual_over_branch_size'] < 1e-12 for c in timelike + spacelike),
        'composite_polarization': all(c['composite_polarization_relative'] < 1e-7 for c in timelike + spacelike),
        'swapped_mean_cancellation': all(c['swapped_mean_action_norm'] == 0 for c in timelike + spacelike),
        'wrong_sign_rejected_nonzero_timelike': all(abs(c['reversed_sign_relative'] - 2) < 1e-12 for c in timelike),
        'full_contour_limit': timelike[-1]['full_contour_component_relative_to_exact'] < 1e-12,
        'full_contour_product_identity': all(c['full_contour_identity_residual'] < 1e-12 for c in timelike + spacelike),
        'analytic_spectator_product_identity': all(c['analytic_spectator_identity_residual'] < 1e-12 for c in timelike + spacelike),
    }
    sources = ['scripts/holographic_bulk_EL_branch_check.py',
               'data/derived/holographic-citation-followup-v1/2512.11754v2.txt',
               'docs/holographic_bulk_crossed_metric_modular_gate_20261024.md',
               'docs/holographic_bulk_two_stress_argument_20261024.md',
               'docs/holographic_bulk_modular_source_results_20261009.md',
               'docs/holographic_bulk_causal_argument_20261004.md']
    report = dict(scope='Separated free-scalar E/L numerator; no gravitational contraction or integration',
                  implementation='Python standard library; one process; no numerical thread pool',
                  coordinates=dict(rX=5 / 3, rY=5 / 3, tauX=math.pi / 2,
                                   tau_b=math.pi / 2, tau2=3 * math.pi / 2,
                                   chi_b=0, chi_c=0, chiX=0, chiY=0,
                                   tY=math.log(2), s_timelike=math.log(8),
                                   s_spacelike=math.log(2.5)),
                  original_source_profile_coordinate=math.log(1 + math.sqrt(2)) - 0.5,
                  wick_pairings_before_Q_normalization=wick_counts(),
                  exact_timelike=exact, timelike=timelike, spacelike=spacelike,
                  checks=checks,
                  input_sha256={p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in sources})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, default=encode) + '\n')
    print(json.dumps({'checks': checks, 'exact_timelike': exact,
                      'timelike_finest': timelike[-1], 'spacelike_finest': spacelike[-1]},
                     indent=2, default=encode))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
