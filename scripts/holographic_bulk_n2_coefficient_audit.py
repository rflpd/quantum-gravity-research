#!/usr/bin/env python3
"""Freeze n=2 coefficient evidence; integrity is not proof checking."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT/'data/derived/holographic-n2-coefficient-audit-20261030'
REPORT = DEST/'report-v1.json'
PRIOR = 'data/derived/holographic-fold-response-audit-20261030/report-v1.json'
REVIEWS = ['docs/holographic_bulk_n2_critical_image_review_20261030.md',
           'docs/holographic_bulk_n2_coefficient_formula_review_20261030.md']
RESULT = 'docs/holographic_bulk_n2_coefficient_results_20261030.md'
CHECK = 'data/derived/holographic-n2-coefficient-20261030/controls-v2.json'
TRACE = 'data/derived/holographic-n2-coefficient-20261030/geometry-v1.json'
SUMMARY = 'data/derived/holographic-n2-coefficient-20261030/summary-v1.json'
HEADS = ['AGENT_HANDOFF.md', 'docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(p):
    return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()


def valid(items):
    return all((ROOT/p).is_file() and sha(p) == h for p, h in items.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['freeze', 'verify'])
    mode = parser.parse_args().mode
    if mode == 'verify':
        report = json.loads(REPORT.read_text())
        gates = dict(recorded=report['all_pass'] and all(report['gates'].values()),
                     immutable_hashes=valid(report['hashes']), snapshots=valid(report['snapshots']))
        print(json.dumps(dict(all_pass=all(gates.values()), gates=gates,
                              hashes=len(report['hashes']), snapshots=len(report['snapshots'])), indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():
        raise SystemExit('Refusing frozen overwrite')
    prior = json.loads((ROOT/PRIOR).read_text())
    check = json.loads((ROOT/CHECK).read_text())
    trace = json.loads((ROOT/TRACE).read_text())
    summary = json.loads((ROOT/SUMMARY).read_text())
    runs = [json.loads((ROOT/p).read_text()) for p in summary['input_sha256']]
    gates = dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_537_hashes=len(prior['hashes']) == 537 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in (ROOT/RESULT).read_text() for p in REVIEWS),
        formula_script_receipt=sha('scripts/holographic_bulk_n2_coefficient.py') in (ROOT/REVIEWS[1]).read_text(),
        seven_formula_controls=len(check['gates']) == 7 and check['all_pass'] and all(check['gates'].values()),
        check_inputs=valid(check['input_sha256']),
        thirteen_geometry_controls=len(trace['gates']) == 13 and trace['all_pass'] and all(trace['gates'].values()),
        trace_inputs=valid(trace['input_sha256']),
        numerical_inputs=all(valid(r['input_sha256']) for r in runs),
        nine_signed_runs_and_absolute=len(summary['rows']) == 9 and len(runs) == 10,
        summary_receipts=valid(summary['input_sha256']) and summary['sign_certified'] is False)
    if not all(gates.values()):
        print(json.dumps(gates, indent=2))
        return 1
    paths = set(prior['hashes']) | set(check['input_sha256']) | set(trace['input_sha256']) | set(REVIEWS) | {
        SUMMARY, 'scripts/holographic_bulk_n2_absolute_diagnostic.py',
        'data/derived/holographic-n2-coefficient-20261030/controls-v1.json',
        *summary['input_sha256'],
        TRACE, 'docs/holographic_bulk_integer_focal_closeout_20261030.md',
        PRIOR, RESULT, CHECK, str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots = {}
    for name in HEADS:
        dest = DEST/'snapshot-v1'/name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as handle:
            handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))] = sha(dest)
    report = dict(created_utc=datetime.now(timezone.utc).isoformat(), all_pass=True,
        gates=gates, hashes={p: sha(p) for p in sorted(paths)}, snapshots=snapshots,
        scope='Integrity only. Unique n=2 critical image, accepted coefficient formula and positive converged numerical diagnostics. No certified sign/error bound or complete graviton exchange.',
        integer_global_source_inverse_rejected=True,
        smooth_compact_metric_mean_review_complete=True,
        actual_fold_coefficient_decided=False,
        critical_image_unique_at_witness=True,
        coefficient_numerically_evaluated=True,
        coefficient_sign_certified=False,
        full_graviton_exchange_convergence_proved=False,
        scalar_state_invalidity_claim=False, full_metric_dual_bounded=False,
        physical_selected_EL_computed=False, physical_entropy_computed=False,
        missing_single_real_scalar_matter_computed=False,
        full_goal_complete=False, new_physics_claim=False)
    with REPORT.open('x') as handle:
        json.dump(report, handle, indent=2)
        handle.write('\n')
    print(json.dumps(dict(all_pass=True, hashes=len(paths), snapshots=len(snapshots)), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
