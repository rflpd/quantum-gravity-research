#!/usr/bin/env python3
"""Direct source-pair check and saved-result audit; no entropy calculation."""
import json
from pathlib import Path

import numpy as np

import holographic_bulk_two_stress as pilot
from holographic_json_records import write, show


def direct_source_pairs(pair_index, w):
    pair = pilot.PAIRS[pair_index]
    a, b = map(pilot.stress_matrices, pair)
    times, phi, weights = pilot.source_grid(12, 20)
    um, vm = [pilot.boundary_jets(p, -times, phi) for p in pair]
    up, vp = [pilot.boundary_jets(p, times, phi) for p in pair]
    xxpp = np.einsum('ni,aij,nj->na', up, a, up)
    yypp = np.einsum('ni,aij,nj->na', vp, b, vp)
    result = np.zeros((3, 6, 6))
    for i in range(len(times)):
        xxmm = np.einsum('i,aij,j->a', um[i], a, um[i])
        yymm = np.einsum('i,aij,j->a', vm[i], b, vm[i])
        mean = 2*(np.einsum('a,nb->nab', xxmm, yypp)
                  +np.einsum('na,b->nab', xxpp, yymm))
        mixed_x = np.einsum('i,aij,nj->na', um[i], a, up)
        mixed_y = np.einsum('i,aij,nj->na', vm[i], b, vp)
        cross = 8*np.einsum('na,nb->nab', mixed_x, mixed_y)
        dbc = (2*(np.cosh(times[i]+times)-np.cos(phi[i]-phi)))**(-pilot.DELTA)
        line = 8*dbc[:, None, None]*(
            np.einsum('i,aij,jk,bkl,nl->nab', um[i], a, w, b, vp)
            +np.einsum('ni,aij,jk,bkl,l->nab', up, a, w, b, vm[i]))
        for block, value in enumerate((mean, cross, line)):
            result[block] += weights[i]*np.einsum('n,nab->ab', weights, value)
    return result


def relative(x, y):
    return float(abs(x-y)/max(1e-30, abs(y)))


def main():
    root, out = pilot.ROOT, pilot.OUT
    main_report = json.loads((out/'report.json').read_text())
    point_report = json.loads((out/'point-checks.json').read_text())
    cases = json.loads((out/'cases.json').read_text())
    hashes = {**main_report['inputs'],
              **{str((out/name).relative_to(root)): h for name, h in main_report['artifacts'].items()}}
    mismatches = [p for p, h in hashes.items() if pilot.sha(root/p) != h]
    stats = []
    for entry in cases:
        blocks = np.array(entry['blocks'])
        stats.extend(relative(np.linalg.norm(blocks[i]), entry['block_norms'][i]) for i in range(3))
        stats.append(relative(np.linalg.norm(blocks.sum(axis=0)), entry['total_norm']))
        stats.append(relative(np.linalg.norm(blocks[1]+blocks[2]), entry['omitted_connected_norm']))
    checks = []
    for i, covariance in enumerate(point_report['covariances']):
        w = np.array(covariance)
        direct = direct_source_pairs(i, w)
        factored = np.array(pilot.source_case((i, 12, 20, w))['blocks'])
        checks.append(dict(pair=i, time_order=12, angles=20,
                           direct=direct.tolist(), factored=factored.tolist(),
                           relative_difference=float(np.linalg.norm(direct-factored)/np.linalg.norm(factored))))
        rows = [np.array(x['blocks']) for x in cases if x['pair'] == i]
        ref = main_report['refinements'][i]
        for key, x, y in (('coarse24_to_48', rows[0], rows[2]),
                          ('time32_to_48', rows[1], rows[2]),
                          ('angle64_to_96', rows[2], rows[3])):
            stats.append(relative(np.linalg.norm(x-y)/np.linalg.norm(y), ref[key]))
    gates = dict(recorded_hashes=not mismatches,
                 direct_source_pair_contraction=max(x['relative_difference'] for x in checks) < 1e-12,
                 saved_norms_and_refinements=max(stats) < 1e-13)
    result = dict(inputs={p: pilot.sha(root/p) for p in (
                      'scripts/holographic_bulk_two_stress_replay.py',
                      'docs/holographic_bulk_two_stress_replay_protocol_20261024.md',
                      'data/derived/holographic-bulk-two-stress-v1/report.json')},
                  checks=checks, max_statistic_relative_difference=max(stats),
                  hash_mismatches=mismatches, gates=gates, all_pass=all(gates.values()),
                  scope='Source-factorization cross-check on a separate coarse grid; saved-report audit; not an independent kernel or continuum/entropy proof')
    write(out/'replay.json', result)
    show({k: v for k, v in result.items() if k != 'checks'})
    return 0 if result['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
