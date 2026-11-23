#!/usr/bin/env python3
"""Preserved-failure follow-up for cap-wall zero-flux resolution."""

import argparse
import json
import numpy as np

import holographic_bulk_cap_wall as original
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-wall-refinement-v1/report.json'


def make_report():
    previous = json.loads(original.OUT.read_text())
    rows = [original.profile_check(length, n) for length, n in ((4., 2048), (8., 4096))]
    coarse = [previous['rows'][1], previous['rows'][2]]
    fine = rows[1]
    vector = original.moment_vector
    domain = float(np.linalg.norm(vector(rows[0])-vector(fine))/np.linalg.norm(vector(fine)))
    resolution = float(np.linalg.norm(vector(coarse[1])-vector(fine))/np.linalg.norm(vector(fine)))
    gates = dict(zero_flux=all(r['flux_error'] < 1e-8 and r['flux_error'] < c['flux_error'] for r, c in zip(rows, coarse)),
        normal_moment=fine['normal_error'] < 1e-6, flux_moment=fine['moment_error'] < 1e-3,
        constraint_compatibility=fine['compatibility_error'] < 1e-3,
        domain_refinement=domain < 1e-3, resolution_refinement=resolution < 1e-4,
        nonradial_detected=fine['anisotropy'] > 1e-4 and fine['curl_fraction'] > 1e-3)
    paths = ['docs/holographic_bulk_cap_wall_refinement_protocol_20261012.md',
        'scripts/holographic_bulk_cap_wall_refinement.py', 'scripts/holographic_bulk_cap_wall.py',
        'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-wall-v1/report.json']
    return dict(rows=rows, domain_refinement=domain, resolution_refinement=resolution,
        gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Separate grid-refinement evidence; original zero-flux failure retained. Single profile only.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full cap-wall refinement replay matches')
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
