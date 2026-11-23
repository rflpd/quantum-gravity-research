#!/usr/bin/env python3
"""Integral-based two-shift checks with explicit normalization and ambiguities."""

import argparse
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import urllib.request

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/worldsheet-bootstrap-v1'
OUT = ROOT / 'data/derived/worldsheet-bootstrap-v1/report.json'
PROTOCOL = ROOT / 'docs/worldsheet_bootstrap_protocol_20260930.md'
URL = 'https://arxiv.org/pdf/hep-th/9712256v2'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source(fetch=False):
    path, receipt = RAW / '9712256v2.pdf', RAW / '9712256v2.json'
    if fetch and not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            data = response.read(5 * 1024**2 + 1)
            resolved = response.url
        if not data.startswith(b'%PDF') or len(data) > 5 * 1024**2:
            raise ValueError('Unexpected primary source payload')
        RAW.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
        record = dict(url=URL, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2) + '\n')
    record = json.loads(receipt.read_text())
    if sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
        raise ValueError('Primary source changed')
    return record


def upsilon(x, b, margin=mp.mpf('.5')):
    if not b > 0 or not margin > 0:
        raise ValueError('b and continuation margin must be positive')
    q = b + 1 / b
    delta = q / 2 - x
    threshold = abs(mp.re(delta)) + margin
    rows, removed = [], []
    m = 0
    while q / 2 + m * b < threshold:
        n = 0
        while q / 2 + m * b + n / b < threshold:
            removed.append(q / 2 + m * b + n / b)
            n += 1
        rows.append((m, n))
        m += 1

    def integrand(t):
        if t < mp.mpf('1e-18'):
            return -delta**2
        tail = mp.exp(-(q / 2 + m * b) * t) / (-mp.expm1(-b * t))
        tail += sum(mp.exp(-(q / 2 + r * b + n / b) * t) for r, n in rows)
        tail /= -mp.expm1(-t / b)
        return (delta**2 * mp.exp(-t) - 4 * mp.sinh(delta * t / 2)**2 * tail) / t

    integral = mp.quad(integrand, [0, mp.mpf('.01'), 1, 4, 16, mp.inf])
    return mp.exp(integral) * mp.fprod(1 - delta**2 / a**2 for a in removed)


@lru_cache(maxsize=1024)
def cached_upsilon(x, b, precision):
    if precision != mp.mp.dps:
        raise ValueError('Cached precision does not match current context')
    return upsilon(x, b)


def coefficient(alphas, b):
    a, c, d = alphas
    s = a + c + d
    u = lambda x: cached_upsilon(x, b, mp.mp.dps)
    return mp.fprod(u(2 * x) for x in alphas) / mp.fprod(
        u(x) for x in (s - b, a + c - d, a + d - c, c + d - a))


def gamma_ratio(x):
    return mp.gamma(x) / mp.gamma(1 - x)


def shift_gamma(alphas, b, shift):
    a, c, d = alphas
    h = shift
    return mp.fprod(gamma_ratio(x) for x in (2*h*a, h*(2*a+h), h*(c+d-a-h))) / mp.fprod(
        gamma_ratio(x) for x in (h*(a+c-d), h*(a+d-c), h*(a+c+d-b)))


def ambiguity(alphas, b):
    return mp.exp(mp.mpf('.1') * mp.fprod(mp.sin(2 * mp.pi * x / b) for x in alphas))


def fixtures(b):
    return [tuple(b * mp.mpc(a, c) for a, c in row) for row in (
        (('.31', '.08'), ('.43', '-.04'), ('.52', '.06')),
        (('.38', '.06'), ('.51', '-.03'), ('.63', '.05')))]


def complex_record(value):
    return dict(real=mp.nstr(mp.re(value), 30), imag=mp.nstr(mp.im(value), 30))


def calculate():
    metadata = source()
    rows, normalized, controls, deformations = [], [], [], []
    raw_ratios = {}
    for precision in (30, 45):
        with mp.workdps(precision):
            for level, b in (('rational_16_25', mp.mpf('.8')),
                             ('irrational_inverse_sqrt2', mp.power(2, -mp.mpf(1)/4))):
                for index, alphas in enumerate(fixtures(b)):
                    base = coefficient(alphas, b)
                    for label, step, prefactor in (
                            ('b', b, b**(-2*b*b)), ('inverse_b', 1/b, b*b)):
                        shifted = (alphas[0] + step, *alphas[1:])
                        ratio = coefficient(shifted, b) / base
                        gamma = shift_gamma(alphas, b, step)
                        raw_ratios[precision, level, index, label] = (ratio, gamma)
                        rows.append(dict(precision=precision, level=level, fixture=index, shift=label,
                                         ratio=complex_record(ratio), prefactor=float(prefactor),
                                         error=float(abs(ratio / (prefactor * gamma) - 1)),
                                         literal_unit_coupling_error=float(abs(ratio / gamma - 1))))
                for label in ('b', 'inverse_b'):
                    r0, g0 = raw_ratios[precision, level, 0, label]
                    r1, g1 = raw_ratios[precision, level, 1, label]
                    normalized.append(dict(precision=precision, level=level, shift=label,
                                           error=float(abs((r1/r0)/(g1/g0) - 1))))
            if precision == 45:
                b = mp.mpf('.8')
                q = b + 1/b
                for x in (q/2, mp.mpc('.4', '.13'), mp.mpc('2.8', '.11')):
                    u = upsilon(x, b)
                    controls.append(dict(x=complex_record(x),
                        reflection_error=float(abs(upsilon(q-x, b)/u - 1)),
                        dual_error=float(abs(upsilon(x, 1/b)/u - 1)),
                        subtraction_error=float(abs(upsilon(x, b, mp.mpf('1'))/u - 1)),
                        center_error=float(abs(u - 1)) if x == q/2 else None))
                for level, b in (('rational_16_25', mp.mpf('.8')),
                                 ('irrational_inverse_sqrt2', mp.power(2, -mp.mpf(1)/4)),
                                 ('rational_1_3', 1/mp.sqrt(3))):
                    for index, alphas in enumerate(fixtures(b)):
                        base = ambiguity(alphas, b)
                        errors = {label: float(abs(ambiguity((alphas[0]+step, *alphas[1:]), b)/base - 1))
                                  for label, step in (('b', b), ('inverse_b', 1/b))}
                        deformations.append(dict(level=level, fixture=index, **errors))
    with mp.workdps(45):
        refinements = [float(abs(raw_ratios[30, *key][0] / raw_ratios[45, *key][0] - 1))
                       for key in ((level, index, label) for level in
                       ('rational_16_25', 'irrational_inverse_sqrt2') for index in (0, 1)
                       for label in ('b', 'inverse_b'))]
    checks = dict(
        shifts=max(row['error'] for row in rows) < 1e-16,
        normalized_shifts=max(row['error'] for row in normalized) < 1e-16,
        precision=max(refinements) < 1e-16,
        integral_controls=max(row[key] for row in controls for key in
                              ('reflection_error', 'dual_error', 'subtraction_error')) < 1e-16,
        center=controls[0]['center_error'] < 1e-16,
        first_shift_ambiguity=max(row['b'] for row in deformations) < 1e-16,
        second_shift_rejects=min(row['inverse_b'] for row in deformations
                                 if row['level'] != 'rational_1_3') > 1e-4,
        rational_exception=max(row['inverse_b'] for row in deformations
                               if row['level'] == 'rational_1_3') < 1e-16,
        normalization_negative_control=min(row['literal_unit_coupling_error'] for row in rows) > .01,
    )
    return dict(status='INDEPENDENT_UPSILON_TWO_SHIFT_AND_AMBIGUITY_CONTROL',
                source=metadata, protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)),
                mpmath_version=mp.__version__, rows=rows, normalized=normalized, controls=controls,
                deformations=deformations, refinement_errors=refinements,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Known degenerate-field shift relations, not full four-point crossing.',
                             'Integral normalization explicit; source coupling-symbol reconciliation not assumed.',
                             'Euclidean theory data, not a constraint on all TFD state phases.',
                             'No new physical model, detector signal or evidence for many-worlds.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    parser.add_argument('--source-only', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    record = source(args.fetch_source)
    if args.source_only:
        print(json.dumps(record, indent=2))
    else:
        result = calculate()
        if args.verify:
            if result != json.loads(OUT.read_text()):
                raise AssertionError('Saved bootstrap report differs')
        else:
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as stream:
                stream.write(json.dumps(result, indent=2) + '\n')
        print(json.dumps({key: value for key, value in result.items()
                          if key not in ('rows', 'normalized')}, indent=2))
        if not result['all_checks_pass']:
            raise AssertionError('Bootstrap gate failed; receipt retained')
