#!/usr/bin/env python3
"""Finite-cutoff L4 controls and a conditional mixed Wick tail certificate."""

import argparse
from collections import Counter
from functools import lru_cache
import itertools
import json
import math
from pathlib import Path

import numpy as np

import holographic_continuum_domain as domain
import holographic_modular_moment as moment

ROOT = domain.ROOT
OUT = ROOT / 'data/derived/holographic-cutoff-lp-v1/report.json'
PROTOCOL = ROOT / 'docs/holographic_cutoff_lp_protocol_20260930.md'
ARGUMENT = ROOT / 'docs/holographic_cutoff_lp_argument_20260930.md'


def edge_cover(pairing, colors):
    if len(pairing) != 4 or len(colors) != 4 or any(c not in (0, 1) for c in colors):
        raise ValueError('Expected four paired edges with binary colors')
    if sorted(i for edge in pairing for i in edge) != list(range(8)):
        raise ValueError('Expected a pairing of eight distinct slots')
    if any(i // 2 == j // 2 for i, j in pairing):
        raise ValueError('Internal centered-block pair is forbidden')
    covered = {slot // 2 for edge, color in zip(pairing, colors) if color for slot in edge}
    return len(covered) == 4


@lru_cache(maxsize=1)
def colored_terms():
    return tuple((tuple(pairing), colors) for pairing in moment.admissible()
                 for colors in itertools.product((0, 1), repeat=4)
                 if edge_cover(pairing, colors))


def colored_wick(retained, added):
    total = 0.
    for pairing, colors in colored_terms():
        term = 1.
        for (i, j), color in zip(pairing, colors):
            tau = (j // 2 - i // 2) / 4
            difference = (1 - 2 * (j % 2)) - (1 - 2 * (i % 2))
            term *= (added if color else retained)(tau, difference)
        total += term
    return float(total)


def cover_polynomial(epsilon):
    if not math.isfinite(epsilon) or not 0 <= epsilon <= 1:
        raise ValueError('Tail fraction must be finite and between zero and one')
    return 144 * epsilon**2 + 240 * epsilon**3 + 60 * epsilon**4


def matrix_control():
    p = np.array([.6, .3, .1])
    a = np.array([[.5, 1 + .4j, -.2], [1 - .4j, -.7, .3j], [-.2, -.3j, .2]])
    a -= np.dot(p, np.diag(a).real) * np.eye(3)
    values, vectors = np.linalg.eigh(a)
    reference = np.sum(p[:, None] * abs(vectors)**2, axis=0)
    def recover(distribution):
        operator = (vectors * (distribution / reference)[None, :]) @ vectors.conj().T
        return np.sqrt(p[:, None] * p[None, :]) * operator
    recovered = recover(reference * values)
    embedded = np.sqrt(p[:, None] * p[None, :]) * a
    w4 = p[:, None]**.125 * a * p[None, :]**.125
    square = w4 @ w4
    exact = float(np.sum(abs(square)**2))
    ordinary = float(np.dot(p, np.diag(a @ a @ a @ a).real))
    def modular(x, power):
        return (p[:, None] / p[None, :])**power * x
    vector = modular(a @ modular(a @ np.diag(np.sqrt(p)), .25), .125)
    wrong = modular(a @ modular(a @ np.diag(np.sqrt(p)), .25), -.125)
    return dict(embedding_error=float(np.max(abs(recovered - embedded))),
                reference_recovery_error=float(np.max(abs(recover(reference) - np.diag(p)))),
                trace_preservation_error=float(abs(np.trace(recover(np.array([.3, .2, .5]))) - 1)),
                classical_L4_fourth=float(np.dot(reference, values**4)),
                ordinary_fourth=ordinary, sandwiched_fourth=exact,
                modular_vector_fourth=float(np.sum(abs(vector)**2)),
                modular_vector_error=float(np.max(abs(vector - square))),
                wrong_sign_relative_difference=float(abs(np.sum(abs(wrong)**2) / exact - 1)),
                commutator_norm=float(np.linalg.norm(np.diag(p) @ a - a @ np.diag(p))))


def oscillator_control(occupancy):
    param = moment.moving.parameters(.5, .7, .08)
    w, k, f = np.array([.7, 1.1]), np.array([.3, -.4]), np.array([.3, .2])
    q = np.exp(-2 * np.pi * w)
    shift = param['average'] * w + param['tilt'] * k
    amplitude = (np.sin(param['plus']) * np.sin(param['minus']))**.75
    g = amplitude * f * (1 - q) / np.sqrt(q)
    lower = np.diag(np.sqrt(np.arange(1, occupancy)), 1)
    operators = [np.kron(lower, np.eye(occupancy)), np.kron(np.eye(occupancy), lower)]
    energy = (w[0] * np.arange(occupancy)[:, None] + w[1] * np.arange(occupancy)[None, :]).ravel()
    p = np.exp(-2 * np.pi * energy)
    p /= p.sum()
    fields = [g[i] * (np.exp(shift[i]) * op.T + np.exp(-shift[i]) * op)
              for i, op in enumerate(operators)]
    whole = fields[0] + fields[1]
    difference = whole @ whole.T - fields[0] @ fields[0].T
    difference -= np.dot(p, np.diag(difference)) * np.eye(len(p))
    w4 = p[:, None]**.125 * difference * p[None, :]**.125
    direct = float(np.sum((w4 @ w4)**2))
    def covariance(index):
        def cov(tau, e):
            return float(g[index]**2 / (1-q[index]) * (
                np.exp(e*shift[index]) * q[index]**tau
                + np.exp(-e*shift[index]) * q[index]**(1-tau)))
        return cov
    wick = colored_wick(covariance(0), covariance(1))
    return dict(occupancy=occupancy, matrix_fourth=direct, colored_wick_fourth=wick,
                relative_error=abs(direct / wick - 1))


def physical_tail(time, center, cutoff):
    p = moment.moving.parameters(time, center, .08)
    sp, sm = float(p['plus']), float(p['minus'])
    eta = math.pi/4 - max(sp, sm)
    if eta <= 0 or not math.isfinite(cutoff) or cutoff < 0:
        raise ValueError('Expected a positive modular strip margin and nonnegative cutoff')
    epsilon = min(1., 2**(domain.D+2) * math.exp(-eta * cutoff))
    cmax = (math.sin(sp) * math.sin(sm))**domain.D / math.sin(eta)**(2*domain.D)
    tails = []
    for tau in (.25, .5, .75):
        for e in (-2, 0, 2):
            angles = [math.pi*tau - e*s/2 for s in (sp, sm)]
            tails.append(dict(tau=tau, difference=e, angles=angles,
                              chernoff_fraction=min(1., sum(domain.chernoff_tail(s, cutoff) for s in angles))))
    return dict(time=time, center=center, radius=.08, cutoff=cutoff, strip_margin=eta,
                uniform_tail_fraction=epsilon, C_max=cmax, pairwise_tails=tails,
                mixed_wick_upper_bound=cmax**4 * cover_polynomial(epsilon),
                conditional_L4_difference_bound=cmax * cover_polynomial(epsilon)**.25)


def calculate():
    count = Counter(sum(colors) for _, colors in colored_terms())
    graph_counts = Counter(len({tuple(sorted((i//2, j//2))) for i, j in pairing})
                           for pairing in moment.admissible())
    matrix = matrix_control()
    oscillators = [oscillator_control(n) for n in (8, 12)]
    physical = [physical_tail(t, c, cutoff) for t, c in moment.moving.SETTINGS
                for cutoff in (10., 20., 40.)]
    checks = dict(
        exact_color_counts=dict(count) == {2:144, 3:240, 4:60},
        independent_graph_counts=dict(graph_counts) == {2:12, 4:48},
        transpose_map_embedding=max(matrix['embedding_error'], matrix['reference_recovery_error'],
                                    matrix['trace_preservation_error']) < 1e-11,
        abelian_fourth_identity=abs(matrix['classical_L4_fourth']-matrix['ordinary_fourth']) < 1e-11,
        state_relative_contraction=matrix['sandwiched_fourth'] <= matrix['classical_L4_fourth']*(1+1e-12),
        modular_vector_identity=matrix['modular_vector_error'] < 1e-11,
        noncommuting_wrong_sign_rejected=matrix['commutator_norm'] > .1 and matrix['wrong_sign_relative_difference'] > .01,
        mixed_wick_matrix_agreement=all(r['relative_error'] < 1e-6 for r in oscillators),
        physical_uniform_strip=all(t['chernoff_fraction'] <= r['uniform_tail_fraction']+1e-12
                                  for r in physical for t in r['pairwise_tails']),
        decreasing_tail_envelope=all(physical[i]['mixed_wick_upper_bound'] > physical[i+1]['mixed_wick_upper_bound']
                                      for i in (0, 1, 3, 4, 6, 7)))
    paths = [Path(__file__), PROTOCOL, ARGUMENT, Path(domain.__file__), Path(moment.__file__),
             Path(moment.moving.__file__),
             ROOT / 'data/derived/holographic-continuum-domain-v1/report.json',
             ROOT / 'data/derived/holographic-modular-moment-v1/report.json',
             ROOT / 'data/raw/holographic-modular-moment-v1/1609.08462v4.pdf',
             ROOT / 'data/raw/holographic-modular-moment-v1/1609.08462v4.json',
             ROOT / 'data/derived/holographic-modular-moment-v1/1609.08462v4.txt']
    return domain.canonical(dict(
        hashes={str(p.relative_to(ROOT)): domain.source.sha(p) for p in paths},
        checks=checks, all_checks_pass=all(checks.values()),
        colored_term_count=len(colored_terms()), edge_cover_coefficients=[count.get(i, 0) for i in range(5)],
        double_pair_graph_count=graph_counts[2], four_cycle_graph_count=graph_counts[4],
        matrix_control=matrix, oscillator_controls=oscillators, physical_rows=physical,
        scope=dict(cutoff_L4_membership='written contraction and standard-form argument',
                   ordinary_fourth_moment_uniform_bound=False,
                   continuum_modular_product_identity_proved=False,
                   continuum_L4_convergence_proved=False,
                   continuum_hessian_identified=False, continuum_entropy_transfer_proved=False,
                   novelty_established=False, external_review_obtained=False)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen cutoff-L4 report exists')
    report = calculate()
    if args.verify:
        domain.compare(json.loads(OUT.read_text()), report)
        print('Cutoff-L4 numerical replay passed (not a bitwise assertion)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2, allow_nan=False) + '\n')
    print(json.dumps(report['checks'], indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
