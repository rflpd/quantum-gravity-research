#!/usr/bin/env python3
"""Controls for a common CCR algebra and normal-state spectral cutoff limit."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma

import holographic_continuum_sources as source
import holographic_moving_entropy as moving

D = 1.5
ROOT = source.ROOT
OUT = source.DERIVED / 'report.json'
PROTOCOL = ROOT / 'docs/holographic_continuum_domain_protocol_20260930.md'
ARGUMENT = ROOT / 'docs/holographic_continuum_domain_argument_20260930.md'


def validate(s, cutoff=0.):
    if not math.isfinite(s) or not 0 < s < math.pi:
        raise ValueError('Angle must be finite and strictly between zero and pi')
    if not math.isfinite(cutoff) or cutoff < 0:
        raise ValueError('Cutoff must be finite and nonnegative')


def log_partition(s):
    validate(s)
    return math.log(2 * math.pi) + math.lgamma(D) - D * math.log(2 * math.sin(s))


def log_mgf(s, theta):
    validate(s)
    if not math.isfinite(theta) or not -2 * (math.pi - s) < theta < 2 * s:
        raise ValueError('Outside the open Laplace convergence strip')
    return log_partition(s - theta / 2) - log_partition(s)


def log_density(s, x):
    validate(s)
    if not math.isfinite(x):
        raise ValueError('Density coordinate must be finite')
    return float(2 * loggamma(D / 2 + 1j * x).real
                 + (math.pi - 2 * s) * x - log_partition(s))


def tail_probability(s, cutoff):
    validate(s, cutoff)
    values, errors = [], []
    # Scale each half-line by its decay rate, retaining the infrared endpoint.
    for sign, rate in ((1, s), (-1, math.pi - s)):
        value, error = quad(lambda y: math.exp(log_density(s, sign * y / rate)) / rate,
                            rate * cutoff, np.inf, epsabs=2e-11, epsrel=2e-11, limit=200)
        values.append(value)
        errors.append(error)
    return dict(probability=float(sum(values)), error_estimate=float(sum(errors)),
                positive=float(values[0]), negative=float(values[1]))


def chernoff_tail(s, cutoff):
    validate(s, cutoff)
    return ((2 * math.cos(s / 2))**D * math.exp(-s * cutoff)
            + (2 * math.sin(s / 2))**D * math.exp(-(math.pi - s) * cutoff))


def extend_block(block, tail, rank):
    block = np.asarray(block, dtype=complex)
    if (block.ndim != 2 or block.shape[0] != block.shape[1] or not block.shape[0]
            or not np.isfinite(block).all() or not np.isfinite(tail)
            or type(rank) is not int or rank < block.shape[0]):
        raise ValueError('Expected a finite square block and a valid larger rank')
    result = np.eye(rank, dtype=complex) * tail
    result[:len(block), :len(block)] = block
    return result


def algebra_controls():
    a = np.array([[1 + 2j, -3], [4j, 5]])
    b = np.array([[2, 1j], [3 - 4j, -2]])
    lam, mu = 2 - 1j, -3 + 2j
    ea, eb = extend_block(a, lam, 6), extend_block(b, mu, 6)
    residuals = dict(
        nesting=extend_block(extend_block(a, lam, 4), lam, 6) - ea,
        multiplication=extend_block(a @ b, lam * mu, 6) - ea @ eb,
        adjoint=extend_block(a.conj().T, lam.conjugate(), 6) - ea.conj().T,
        identity=extend_block(np.eye(2), 1., 6) - np.eye(6))
    return {key: float(np.max(np.abs(value))) for key, value in residuals.items()}


def cutoff_row(time, center, multiplier):
    p = moving.parameters(time, center, .08)
    sp, sm = float(p['plus']), float(p['minus'])
    cutoff = multiplier / min(sp, sm)
    tails = [tail_probability(s, cutoff) for s in (sp, sm)]
    bounds = [chernoff_tail(s, cutoff) for s in (sp, sm)]
    actual_tail = tails[0]['probability'] + tails[1]['probability']
    actual_tail -= tails[0]['probability'] * tails[1]['probability']
    envelope = min(1., sum(bounds))
    return dict(time=time, center=center, radius=.08, plus=sp, minus=sm,
                multiplier=multiplier, cutoff=cutoff, chiral_tails=tails,
                chiral_bounds=bounds, omitted_norm_squared=actual_tail,
                omitted_norm_squared_bound=envelope,
                centered_functional_error_bound=2 * math.sqrt(envelope) + envelope)


def canonical(value):
    return json.loads(json.dumps(value, allow_nan=False))


def compare(old, new, path=''):
    if type(old) is not type(new):
        raise AssertionError('Type changed at ' + path)
    if isinstance(old, dict):
        if old.keys() != new.keys():
            raise AssertionError('Keys changed at ' + path)
        for key in old:
            compare(old[key], new[key], path + '/' + key)
    elif isinstance(old, list):
        if len(old) != len(new):
            raise AssertionError('Length changed at ' + path)
        for index, (a, b) in enumerate(zip(old, new)):
            compare(a, b, path + '/' + str(index))
    elif isinstance(old, float):
        if not (math.isfinite(old) and math.isfinite(new)):
            raise AssertionError('Nonfinite value at ' + path)
        if abs(old - new) > 2e-10 + 2e-10 * max(abs(old), abs(new)):
            raise AssertionError('Numeric drift at ' + path)
    elif old != new:
        raise AssertionError('Value changed at ' + path)


def calculate():
    sources = source.sources()
    normalization = [dict(angle=s, **tail_probability(s, 0.))
                     for s in (.07, .15, .25, .8, 2.2)]
    rows = [cutoff_row(t, c, m) for t, c in moving.SETTINGS for m in (2., 5., 10.)]
    algebra = algebra_controls()
    checks = dict(
        normalized_chiral_measure=all(abs(r['probability'] - 1) < 2e-9 for r in normalization),
        chernoff_dominates=all(t['probability'] <= b + 2e-10
                               for r in rows for t, b in zip(r['chiral_tails'], r['chiral_bounds'])),
        finite_tail_probabilities=all(0 <= r['omitted_norm_squared'] <= 1 for r in rows),
        joint_tail_envelope=all(r['omitted_norm_squared'] <= r['omitted_norm_squared_bound'] + 2e-10
                                for r in rows),
        cutoff_improves_norm_bound=all(rows[i]['centered_functional_error_bound']
                                      > rows[i+1]['centered_functional_error_bound']
                                      for i in (0, 1, 3, 4, 6, 7)),
        nested_blocks=algebra['nesting'] == 0.,
        unital_blocks=algebra['identity'] == 0.,
        star_algebra_embedding=algebra['multiplication'] == algebra['adjoint'] == 0.)
    paths = [Path(__file__), Path(source.__file__), PROTOCOL, ARGUMENT,
             Path(moving.__file__), Path(moving.relative.__file__),
             ROOT / 'data/derived/holographic-modular-moment-v1/report.json',
             ROOT / 'docs/holographic_entropy_continuum_transfer_20260930.md']
    return canonical(dict(
        hashes={str(p.relative_to(ROOT)): source.sha(p) for p in paths},
        sources=sources, checks=checks, all_checks_pass=all(checks.values()),
        normalization=normalization, cutoff_rows=rows, algebra_controls=algebra,
        scope=dict(common_algebra_construction='written argument, not machine-certified',
                   normal_state_limit='analytic norm bound with numerical controls',
                   physical_L4_domain_proved=False, continuum_hessian_identified=False,
                   continuum_entropy_transfer_proved=False, novelty_established=False,
                   external_review_obtained=False)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen continuum-domain report exists')
    report = calculate()
    if args.verify:
        compare(json.loads(OUT.read_text()), report)
        print('Continuum-domain numerical replay passed (not a bitwise assertion)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2, allow_nan=False) + '\n')
    print(json.dumps(report['checks'], indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
