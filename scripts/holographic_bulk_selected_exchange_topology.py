#!/usr/bin/env python3
"""Enumerate the specified order-kappa covariant exchange topology, not amplitudes."""
import argparse
import hashlib
import itertools
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'data/derived/holographic-bulk-selected-tree-entry-20261025/topology-v1.json'
INPUTS = [
    'docs/holographic_bulk_selected_tree_entry_protocol_20261025.md',
    'docs/holographic_bulk_joint_metric_resolvent_review_20261025.md',
    'docs/holographic_bulk_cut_reduction_review_20261025.md',
    'docs/holographic_bulk_finite_regulator_tt_domain_review_20261015.md',
    'scripts/holographic_bulk_selected_exchange_topology.py',
]


def pairings(slots):
    if not slots:
        yield ()
        return
    if len(slots) % 2:
        return
    first = slots[0]
    for i in range(1, len(slots)):
        for rest in pairings(slots[1:i] + slots[i+1:]):
            yield ((first, slots[i]),) + rest


def components(vertices, edges):
    parent = {v: v for v in vertices}
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for a, b in edges:
        parent[root(a)] = root(b)
    return {v: root(v) for v in vertices}


def enumerate_graphs():
    # (coupling order, scalar slots, metric slots, ghost pairs)
    kinds = {
        'V': (1, 2, 1, 0), 'W': (2, 2, 2, 0),
        'H3': (1, 0, 3, 0), 'H4': (2, 0, 4, 0),
        'G1': (1, 0, 1, 1), 'G2': (2, 0, 2, 1),
    }
    one = [k for k, v in kinds.items() if v[0] == 1]
    two = [k for k, v in kinds.items() if v[0] == 2]
    bulk_lists = [()] + [(k,) for k in kinds]
    bulk_lists += list(itertools.combinations_with_replacement(one, 2))
    selected = Counter()
    connected = Counter()
    witness = {}
    visited = 0
    unwanted_stress_bridges = 0
    connected_stress_bridges = 0
    selected_metric_counts = set()
    for kb, kc in itertools.product(range(3), repeat=2):
        for bulk in bulk_lists:
            if kb + kc + sum(kinds[k][0] for k in bulk) != 2:
                continue
            data = {'b': (2, kb, 0), 'c': (2, kc, 0)}
            for i, kind in enumerate(bulk):
                data[kind + str(i)] = kinds[kind][1:]
            phi = tuple((v, i) for v, d in data.items() for i in range(d[0]))
            metric = tuple((v, i) for v, d in data.items() for i in range(d[1]))
            ghosts = tuple((v, i) for v, d in data.items() for i in range(d[2]))
            config = f'b{kb}:c{kc}:' + ','.join(bulk)
            for pp, hp, ghost_perm in itertools.product(
                    pairings(phi), pairings(metric), itertools.permutations(ghosts)):
                visited += 1
                pe = [(a[0], b[0]) for a, b in pp]
                he = [(a[0], b[0]) for a, b in hp]
                ge = [(a[0], b[0]) for a, b in zip(ghosts, ghost_perm)]
                all_c = components(data, pe + he + ge)
                if len(set(all_c.values())) != 1:
                    continue
                connected[config] += 1
                if any(a.startswith('V') and b.startswith('V') for a, b in pe):
                    connected_stress_bridges += 1
                phi_c = components(data, pe)
                if phi_c['b'] == phi_c['c']:
                    continue
                selected[config] += 1
                selected_metric_counts.add(len(he))
                if any(a.startswith('V') and b.startswith('V') for a, b in pe):
                    unwanted_stress_bridges += 1
                witness.setdefault(config, {'scalar_edges': pe, 'metric_edges': he,
                                            'ghost_edges': ge})
    expected = {'b0:c0:V,V', 'b1:c0:V', 'b0:c1:V', 'b1:c1:'}
    checks = {
        'only_four_completed_source_structures': set(selected) == expected,
        'one_metric_line_per_selected_graph': selected_metric_counts == {1},
        'no_stress_to_stress_scalar_line_in_selected_graph': unwanted_stress_bridges == 0,
        'adverse_full_connected_sector_has_stress_bridges': connected_stress_bridges > 0,
        'adverse_full_sector_contains_seagull': connected['b0:c0:W'] > 0,
        'adverse_full_sector_contains_second_source_row': connected['b2:c0:'] > 0,
        'adverse_drop_all_source_rows_leaves_only_bulk_bulk':
            {k for k in selected if k.startswith('b0:c0:')} == {'b0:c0:V,V'},
        'bulk_bulk_has_eight_labelled_scalar_contractions': selected['b0:c0:V,V'] == 8,
        'row_bulk_has_two_labelled_scalar_contractions': selected['b1:c0:V'] == 2,
        'bulk_row_has_two_labelled_scalar_contractions': selected['b0:c1:V'] == 2,
        'row_row_has_one_labelled_scalar_contraction': selected['b1:c1:'] == 1,
    }
    return {'created_utc': datetime.now(timezone.utc).isoformat(),
            'all_pass': all(checks.values()), 'checks': checks,
            'visited_pairings': visited, 'selected_counts': dict(selected),
            'connected_counts': dict(connected), 'witnesses': witness,
            'scope': 'Labelled Wick topologies in the original covariant action. Counts omit symmetry factors and do not give amplitudes or a continuum entropy coefficient.',
            'numerical_source_campaign': False,
            'input_hashes': {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['check', 'freeze', 'verify'])
    args = parser.parse_args()
    if args.mode == 'verify':
        result = json.loads(REPORT.read_text())
        ok = result['all_pass'] and all(result['checks'].values()) and all(
            hashlib.sha256((ROOT/p).read_bytes()).hexdigest() == h
            for p, h in result['input_hashes'].items())
        print(json.dumps({'all_pass': ok, 'checks': len(result['checks']),
                          'input_hashes': len(result['input_hashes'])}))
        return 0 if ok else 1
    if args.mode == 'freeze' and REPORT.exists():
        raise SystemExit('Frozen report already exists; refusing overwrite.')
    result = enumerate_graphs()
    if args.mode == 'freeze' and result['all_pass']:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ('all_pass', 'checks', 'visited_pairings',
                                            'selected_counts', 'connected_counts')}, indent=2))
    return 0 if result['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
