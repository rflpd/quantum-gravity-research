#!/usr/bin/env python3
"""Actual-source determinant response along uniform boundary Weyl scaling."""

import argparse
import json
import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.interpolate import PchipInterpolator

import holographic_bulk_cap_source as source
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-weyl-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_cap_weyl_protocol_20261012.md'


def derivative_table(ell, centers, length=64., n=32768):
    spacing = length/n
    u = (np.arange(n)-n//2)*spacing
    gaussian = np.exp(-u*u/(2*ell*ell))/(np.sqrt(2*np.pi)*ell)
    s, y = source.transverse(2*np.pi*rfftfreq(n, d=spacing), ell)
    weights = np.full(s.shape, 2*spacing/n)
    weights[0] *= .5
    weights[-1] *= .5
    result = []
    for distance in centers:
        q = gaussian*source.cap_filter(u-distance)
        transform = rfft(q)
        variation = rfft((1-u*u/(ell*ell))*q)
        power = abs(transform)**2
        f = np.dot(weights*power, s)
        v = np.dot(weights, 2*np.real(np.conj(transform)*variation)*s+power*(2*s-y))
        result.append([f, v])
    return np.asarray(result)


def integrated(centers, table, ns=128, nphi=256):
    _, eta, weights = source.prepared.source_grid(ns, nphi)
    values = PchipInterpolator(centers, table, axis=0, extrapolate=False)(abs(eta))
    result = 2*np.einsum('n,nj->j', weights, values)
    if not np.all(np.isfinite(result)):
        raise ValueError('Nonfinite interpolation or source outside interval')
    return result


def source_f(ell, centers):
    table = source.profile_table(ell, 64., 32768, centers)
    return float(integrated(centers, table[:, 1:2])[0])


def make_report():
    centers = source.distances(513)
    coefficient = np.sqrt(2)*np.pi
    rows = []
    for ell in (.16, .08, .04):
        table = derivative_table(ell, centers)
        f, v = integrated(centers, table)
        source_low = integrated(centers, table, 96, 192)
        table_low = integrated(centers[::2], table[::2])
        predicted = coefficient*(v-f)
        transported = -3*coefficient*f
        controls = []
        for step in (1e-4, 5e-5):
            values, transported_values = [], []
            for sigma in (-step, step):
                fs = source_f(ell*np.exp(-sigma), centers)
                values.append(float(coefficient*np.exp(-sigma)*fs))
                transported_values.append(float(coefficient*(np.exp(-sigma)-np.exp(2*sigma))*fs))
            finite = (values[1]-values[0])/(2*step)
            transported_finite = (transported_values[1]-transported_values[0])/(2*step)
            controls.append(dict(step=step, bare_values=values, bare_derivative=finite,
                bare_error=float(abs(finite/predicted-1)),
                transported_values=transported_values, transported_derivative=transported_finite,
                transported_error=float(abs(transported_finite/transported-1))))
        rows.append(dict(ell=ell, f=float(f), v=float(v), bare_derivative=float(predicted),
            frozen_total_reference_derivative=float(predicted),
            fixed_scalar_reference_derivative=float(transported),
            following_covariance_derivative=0., controls=controls,
            source_errors=source.relative(source_low, [f, v]),
            table_errors=source.relative(table_low, [f, v])))
    control = derivative_table(.16, [.3])[0]
    step = 1e-5
    low = source.profile_table(.16*np.exp(step), 64., 32768, [.3])[0, 1]
    high = source.profile_table(.16*np.exp(-step), 64., 32768, [.3])[0, 1]
    control_finite = float((high-low)/(2*step))
    control_error = float(abs(control_finite/control[1]-1))
    gates = dict(bare_metric_derivative=all(r['controls'][1]['bare_error'] < 1e-5 and
        (r['controls'][1]['bare_error'] < r['controls'][0]['bare_error'] or
         max(c['bare_error'] for c in r['controls']) < 1e-6) for r in rows),
        table_refinement=max(max(r['table_errors']) for r in rows) < 1e-5,
        source_refinement=max(max(r['source_errors']) for r in rows) < 1e-6,
        profile_derivative=control_error < 1e-6,
        reference_transport=all(r['controls'][1]['transported_error'] < 1e-5 for r in rows))
    paths = [PROTOCOL, 'scripts/holographic_bulk_cap_weyl.py',
        'tests/test_holographic_bulk_cap_weyl.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-source-consistent-v1/report.json']
    return dict(rows=rows, profile_control=control.tolist(), profile_finite=control_finite,
        profile_error=control_error, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Uniform boundary Weyl direction and explicitly different references at first source order, not full boundary response or physical scheme selection.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full cap-source Weyl replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
