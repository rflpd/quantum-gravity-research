#!/usr/bin/env python3
"""Check frozen coverage, recompute acceptance, optionally replay the solver."""

import argparse
from datetime import datetime, timezone
import itertools
import json
from pathlib import Path
from massive_horizon_channel_gate import ROOT,sha
import scalar_smeared_response_pilot as pilot

REPORT = ROOT/'data/derived/scalar-smeared-response-v1/report.json'
EXPECTED = '3ee49a06cbffc1bff057fbae0b42e359612af75cab09b8bedfc37767361fcc49'


def audit(replay=False):
    raw = REPORT.read_bytes()
    if sha(raw)!=EXPECTED:
        raise ValueError('Frozen response report changed')
    d = json.loads(raw)
    script_ok = sha((ROOT/'scripts/scalar_smeared_response_pilot.py').read_bytes())==d['script_sha256']
    dependencies_ok = all(sha((ROOT/'scripts'/n).read_bytes())==h for n,h in d['dependencies'].items())
    fields = ('frequency_nodes','radial_variant','time_nodes','space_nodes','interpolation_nodes','causal_grid')
    observed = [tuple(r[k] for k in fields) for r in d['rows']]
    expected = list(itertools.product((8,12),(0,1),(64,96),(48,64),(6,8),(256,512)))
    coverage = len(observed)==64 and set(observed)==set(expected)
    acceptance = []
    for k in range(4):
        values = [r['partner_imaginary_commutators'][k] if k<3 else r['imaginary_commutator'] for r in d['rows']]
        spread = max(abs(v-values[-1]) for v in values)
        tolerance = 1e-14+2e-4*abs(values[-1])
        acceptance.append(spread<tolerance and spread==d['comparisons'][k]['spread']
                          and tolerance==d['comparisons'][k]['tolerance'])
    signs = all(r['susceptibility']==-r['imaginary_commutator']
                and sum(r['partner_imaginary_commutators'])==r['imaginary_commutator'] for r in d['rows'])
    replay_checks = None
    if replay:
        fresh = pilot.calculate()
        keys = ('rows','comparisons','reference','settings','direct_fixture','radial_endpoint_error',
                'inputs','dependencies','script_sha256')
        replay_checks = {k:d[k]==fresh[k] for k in keys}
        replay_checks['fresh_acceptance'] = fresh['all_checks_pass']
    passed = (script_ok and dependencies_ok and coverage and signs and all(acceptance)
              and d['radial_endpoint_error']<1e-10 and d['direct_fixture']['error']<1e-11
              and (replay_checks is None or all(replay_checks.values())))
    return dict(audited_utc=datetime.now(timezone.utc).isoformat(),report_sha256=EXPECTED,
                script_matches=script_ok,dependencies_match=dependencies_ok,coverage_64=coverage,
                component_acceptance=acceptance,sign_and_sum_checks=signs,replay=replay_checks,
                all_checks_pass=bool(passed),scope='Same-code reproducibility and coverage, not independent physics.')


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args = parser.parse_args()
    report = audit(args.replay)
    out = ROOT/'data/derived/scalar-smeared-response-v1'/('replay_audit_20260930.json' if args.replay else 'coverage_audit_20260930.json')
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Response audit failed')
