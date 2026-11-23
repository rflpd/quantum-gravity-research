#!/usr/bin/env python3
"""Actual reflected source moments via separable cap profiles."""

import argparse
import json
import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.interpolate import PchipInterpolator
from scipy.special import kve

from holographic_bulk_heat_preparation import GAP, cap_filter, prepared
from holographic_bulk_cap_wall import spectral_moments
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-source-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_cap_source_protocol_20261012.md'


def transverse(a, ell):
    a = np.asarray(a, dtype=float)
    positive = a > 0
    t = np.where(positive, ell*ell*a*a/2, 1.)
    s = np.where(positive, a*a*(kve(0, t)+kve(1, t))/(4*np.pi), 1/(2*np.pi*ell*ell))
    y = np.where(positive, a*a*kve(0, t)/(2*np.pi), 0.)
    return s, y


def distances(count):
    low, high = GAP, 1/GAP
    return low+(high-low)*(1-np.cos(np.linspace(0, np.pi, count)))/2


def profile_table(ell, length, n, centers):
    spacing = length/n
    u = (np.arange(n)-n//2)*spacing
    gaussian = np.exp(-u*u/(2*ell*ell))/(np.sqrt(2*np.pi)*ell)
    ky = 2*np.pi*rfftfreq(n, d=spacing)
    s, y = transverse(ky, ell)
    multiplicity = np.full(ky.shape, 2.)
    multiplicity[0] = multiplicity[-1] = 1.
    rows = []
    for distance in centers:
        q = gaussian*cap_filter(u-distance)
        power = abs(rfft(q))**2*spacing/n*multiplicity
        a0 = np.sum(q*q)*spacing/(2*np.sqrt(np.pi)*ell)
        a1 = np.dot(power, s)
        cyy = np.dot(power, y)
        rows.append([a0, a1, a1-cyy, cyy])
    return np.asarray(rows)


def integrated(centers, table, ns, nphi):
    _, eta, weights = prepared.source_grid(ns, nphi)
    radius = abs(eta)
    if np.min(radius) < centers[0] or np.max(radius) > centers[-1]:
        raise ValueError('Source outside interpolation interval')
    values = PchipInterpolator(centers, table, axis=0, extrapolate=False)(radius)
    result = 2*np.einsum('n,nj->j', weights, values)
    if not np.all(np.isfinite(result)):
        raise ValueError('Nonfinite actual-source moments')
    return result


def relative(a, b):
    return np.abs(np.asarray(a)/np.asarray(b)-1).tolist()


def make_report():
    centers = distances(513)
    rows = []
    for ell in (.16, .08, .04):
        table = profile_table(ell, 64., 32768, centers)
        fine = integrated(centers, table, 128, 256)
        source = integrated(centers, table, 96, 192)
        coarse = integrated(centers[::2], table[::2], 128, 256)
        domain_table = profile_table(ell, 32., 16384, centers[::2])
        domain = integrated(centers[::2], domain_table, 128, 256)
        space_table = profile_table(ell, 64., 65536, centers[::2])
        space = integrated(centers[::2], space_table, 128, 256)
        normal, moment = spectral_moments(fine[0], fine[1], np.diag(fine[2:]), .04)
        pzero = 16*np.pi*(np.trace(moment)*np.eye(2)-moment)
        rows.append(dict(ell=ell, fine=fine.tolist(), source_coarse=source.tolist(),
            table_coarse=coarse.tolist(), domain_coarse=domain.tolist(), spacing_fine=space.tolist(),
            source_errors=relative(source, fine), table_errors=relative(coarse, fine),
            domain_errors=relative(domain, coarse), spacing_errors=relative(coarse, space),
            normal=float(normal), moment=moment.tolist(), p_zero_G1=pzero.tolist(),
            compatibility_error=float(abs(np.trace(moment)/(-.04*normal)-1))))
    old_path = ROOT/'data/derived/holographic-bulk-cap-wall-refinement-v1/report.json'
    old = json.loads(old_path.read_text())['rows'][1]
    control = profile_table(.16, 64., 32768, [.3])[0]
    expected = [old['a0'], old['a1'], old['tensor'][0][0], old['tensor'][1][1]]
    control_errors = relative(control, expected)
    gates = {name: max(max(row[key]) for row in rows) < threshold
             for name, key, threshold in (
                 ('source_quadrature', 'source_errors', 1e-6),
                 ('source_position_table', 'table_errors', 1e-5),
                 ('momentum_domain', 'domain_errors', 1e-4),
                 ('profile_spacing', 'spacing_errors', 1e-6))}
    gates.update(profile_cross_method=max(control_errors) < 1e-3,
        spectral_trace_identity=max(row['compatibility_error'] for row in rows) < 1e-12,
        positive_moments=all(min(row['fine']) > 0 for row in rows))
    paths = [PROTOCOL, 'scripts/holographic_bulk_cap_source.py',
        'tests/test_holographic_bulk_cap_source.py', 'scripts/holographic_bulk_cap_wall.py',
        'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-wall-refinement-v1/report.json']
    return dict(rows=rows, control=control.tolist(), control_reference=expected,
        control_errors=control_errors, gates=gates, all_gates_pass=all(gates.values()),
        source_mass=float(2*np.sum(prepared.source_grid(128, 256)[2])),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Actual-source canonical moment and necessary constraint data at fixed cutoffs. Not physical boundary selection, full metric variation or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full actual cap-source replay matches')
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
