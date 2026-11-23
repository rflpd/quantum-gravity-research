#!/usr/bin/env python3
"""Freeze provenance for the reviewed local replica cap composition."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'data/derived/holographic-bulk-local-replica-cap-audit-20261028'
REPORT = DEST / 'report-v1.json'
PRIOR = 'data/derived/holographic-bulk-replica-initial-ledger-audit-20261028/report-v1.json'
LOCAL = 'docs/holographic_bulk_local_translation_resolvent_candidate_20261028.md'
ASSEMBLY = 'docs/holographic_bulk_replica_cap_mean_chain_argument_20261028.md'
REVIEWS = [
    'docs/holographic_bulk_source_adapted_tangential_domain_review_20261028.md',
    'docs/holographic_bulk_unrestricted_integer_profile_review_20261028.md',
]
RESULT = 'docs/holographic_bulk_local_replica_cap_results_20261028.md'
CHECK = 'data/derived/holographic-local-replica-cap-20261028/checks-v1.json'
HEADS = ['AGENT_HANDOFF.md', 'docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def valid(items):
    return all((ROOT / p).is_file() and sha(p) == h for p, h in items.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['freeze', 'verify'])
    if parser.parse_args().mode == 'verify':
        report = json.loads(REPORT.read_text())
        gates = {'recorded': report['all_pass'] and all(report['gates'].values()),
                 'immutable_hashes': valid(report['hashes']),
                 'snapshots': valid(report['snapshots'])}
        print(json.dumps({'all_pass': all(gates.values()), 'gates': gates,
                          'hashes': len(report['hashes']),
                          'snapshots': len(report['snapshots'])}, indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():
        raise SystemExit('Refusing frozen overwrite')
    prior = json.loads((ROOT / PRIOR).read_text())
    check = json.loads((ROOT / CHECK).read_text())
    gates = {
        'prior_recorded': prior['all_pass'] and all(prior['gates'].values()),
        'prior_445_hashes': len(prior['hashes']) == 445 and valid(prior['hashes']),
        'prior_snapshots': valid(prior['snapshots']),
        'scoped_review_receipts': all(
            sha(p) in (ROOT / r).read_text()
            for p in [LOCAL, ASSEMBLY] for r in REVIEWS),
        'integrator_final_receipts': all(
            sha(p) in (ROOT / RESULT).read_text()
            for p in [LOCAL, ASSEMBLY, *REVIEWS]),
        'fourteen_controls': len(check['gates']) == 14 and check['all_pass']
                             and all(check['gates'].values()),
        'check_inputs': valid(check['input_sha256']),
    }
    if not all(gates.values()):
        print(json.dumps(gates, indent=2))
        return 1
    paths = set(prior['hashes']) | set(check['input_sha256'])
    paths.update([PRIOR, LOCAL, ASSEMBLY, *REVIEWS, RESULT, CHECK,
                  str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots = {}
    for name in HEADS:
        dest = DEST / 'snapshot-v1' / name
        if dest.exists():
            raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((ROOT / name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))] = sha(dest)
    report = {
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'all_pass': True, 'gates': gates,
        'hashes': {p: sha(p) for p in sorted(paths)}, 'snapshots': snapshots,
        'scope': 'Integrity/provenance only. Complementary internal reviews '
                 'of local coefficient secants and unrestricted profiles, '
                 'composed with inherited auxiliary lift and direct-row '
                 'premises. No physical entropy or new-physics claim.',
        'local_replica_coefficient_conormal_secants_reviewed': True,
        'unrestricted_integer_profiles_reviewed': True,
        'auxiliary_cap_endpoint_norm_derivative_composed': True,
        'selected_direct_mean_product_rule_composed': True,
        'physical_gravitational_cut_constructed': False,
        'physical_selected_EL_computed': False,
        'physical_entropy_computed': False,
        'missing_single_real_scalar_matter_computed': False,
        'full_goal_complete': False, 'new_physics_claim': False,
    }
    REPORT.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'all_pass': True, 'hashes': len(paths),
                      'snapshots': len(snapshots)}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
