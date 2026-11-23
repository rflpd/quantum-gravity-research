#!/usr/bin/env python3
"""Source moment interpolation using independent spectral components."""

import argparse
import json
import numpy as np
from scipy.interpolate import PchipInterpolator

import holographic_bulk_cap_source as original
from holographic_bulk_cap_wall import spectral_moments
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-source-consistent-v1/report.json'


def interpolate(centers, table, values):
    values = np.asarray(values)
    if np.min(values) < centers[0] or np.max(values) > centers[-1]:
        raise ValueError('Source outside interpolation interval')
    independent = PchipInterpolator(centers, table[:, [0, 2, 3]], axis=0,
                                    extrapolate=False)(values)
    return np.stack([independent[..., 0], independent[..., 1]+independent[..., 2],
                     independent[..., 1], independent[..., 2]], axis=-1)


def integrated(centers, table, ns, nphi):
    _, eta, weights = original.prepared.source_grid(ns, nphi)
    independent = 2*np.einsum('n,nj->j', weights, interpolate(centers, table, abs(eta))[:, [0, 2, 3]])
    return np.array([independent[0], independent[1]+independent[2], independent[1], independent[2]])


def make_report():
    centers = original.distances(513)
    _, eta, _ = original.prepared.source_grid(128, 256)
    samples = np.quantile(np.unique(abs(eta)), np.linspace(0, 1, 25))
    rows = []
    for ell in (.16, .08, .04):
        table = original.profile_table(ell, 64., 32768, centers)
        fine = integrated(centers, table, 128, 256)
        source = integrated(centers, table, 96, 192)
        coarse = integrated(centers[::2], table[::2], 128, 256)
        domain = integrated(centers[::2], original.profile_table(ell, 32., 16384, centers[::2]), 128, 256)
        spacing = integrated(centers[::2], original.profile_table(ell, 64., 65536, centers[::2]), 128, 256)
        direct = original.profile_table(ell, 64., 32768, samples)
        interpolated = interpolate(centers, table, samples)
        direct_errors = np.max(abs(interpolated/direct-1), axis=0)
        normal, moment = spectral_moments(fine[0], fine[1], np.diag(fine[2:]), .04)
        pzero = 16*np.pi*(np.trace(moment)*np.eye(2)-moment)
        rows.append(dict(ell=ell, fine=fine.tolist(), source_coarse=source.tolist(),
            table_coarse=coarse.tolist(), domain_coarse=domain.tolist(), spacing_fine=spacing.tolist(),
            source_errors=original.relative(source, fine), table_errors=original.relative(coarse, fine),
            domain_errors=original.relative(domain, coarse), spacing_errors=original.relative(coarse, spacing),
            sample_positions=samples.tolist(), direct_values=direct.tolist(),
            interpolated_values=interpolated.tolist(), direct_errors=direct_errors.tolist(),
            normal=float(normal), moment=moment.tolist(), p_zero_G1=pzero.tolist(),
            compatibility_error=float(abs(np.trace(moment)/(-.04*normal)-1))))
    old = json.loads((ROOT/'data/derived/holographic-bulk-cap-wall-refinement-v1/report.json').read_text())['rows'][1]
    control = original.profile_table(.16, 64., 32768, [.3])[0]
    reference = [old['a0'], old['a1'], old['tensor'][0][0], old['tensor'][1][1]]
    control_errors = original.relative(control, reference)
    gates = {name: max(max(row[key]) for row in rows) < threshold
             for name, key, threshold in (
                 ('source_quadrature', 'source_errors', 1e-6),
                 ('source_position_table', 'table_errors', 1e-5),
                 ('momentum_domain', 'domain_errors', 1e-4),
                 ('profile_spacing', 'spacing_errors', 1e-6),
                 ('direct_interpolation', 'direct_errors', 1e-5))}
    gates.update(profile_cross_method=max(control_errors) < 1e-3,
        spectral_trace_identity=max(row['compatibility_error'] for row in rows) < 1e-12,
        positive_moments=all(min(row['fine']) > 0 for row in rows))
    paths = ['docs/holographic_bulk_cap_source_consistent_protocol_20261012.md',
        'scripts/holographic_bulk_cap_source_consistent.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_cap_wall.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-source-v1/report.json',
        'data/derived/holographic-bulk-cap-wall-refinement-v1/report.json']
    return dict(rows=rows, control=control.tolist(), control_reference=reference,
        control_errors=control_errors, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Actual-source moments, exact dependent spectral sum, sampled interpolation checks. Not metric-response selection or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full consistent cap-source replay matches')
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
