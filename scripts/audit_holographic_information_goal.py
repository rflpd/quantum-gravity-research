#!/usr/bin/env python3
"""Audit retained evidence and coverage; not an automatic physics proof."""

import argparse
import itertools
import json
from pathlib import Path

import holographic_qnec_sources as source


ROOT = source.ROOT
OUT = ROOT/'data/derived/holographic-information-goal-audit-v1/report.json'
SPEC = {
    'btz': ('holographic-btz-information-v1/report.json', 'holographic_btz_information_control.py', 'holographic_information_goal_20260930.md'),
    'linear': ('holographic-qnec-v1/report.json', 'holographic_qnec_control.py', 'holographic_qnec_protocol_20260930.md'),
    'finite': ('holographic-qnec-finite-v1/report.json', 'holographic_qnec_finite.py', 'holographic_qnec_finite_protocol_20260930.md'),
    'jacobi': ('holographic-qnec-jacobi-v1/report.json', 'holographic_qnec_jacobi.py', 'holographic_qnec_jacobi_protocol_20260930.md'),
    'diagnostic': ('holographic-qnec-jacobi-v1/refinement_diagnostic.json', 'holographic_qnec_jacobi_diagnostic.py', 'holographic_qnec_jacobi_diagnostic_20260930.md'),
    'shooting': ('holographic-qnec-jacobi-v1/multiple_shooting.json', 'holographic_qnec_jacobi_shooting.py', 'holographic_qnec_jacobi_shooting_20260930.md'),
}


def calculate():
    reports, artifacts = {}, {}
    checks = {}
    for name, (relative, script, protocol) in SPEC.items():
        path = ROOT/'data/derived'/relative
        row = json.loads(path.read_text())
        reports[name] = row
        artifacts[name] = dict(path=str(path.relative_to(ROOT)), sha256=source.sha(path), bytes=path.stat().st_size,
                               retained_checks=row['checks'], retained_all_checks_pass=row['all_checks_pass'])
        checks[name+'_code_and_protocol'] = (row['script_sha256'] == source.sha(ROOT/'scripts'/script)
                                            and row['protocol_sha256'] == source.sha(ROOT/'docs'/protocol))
    btz, linear, finite, jacobi, diagnostic, shooting = [reports[n] for n in SPEC]
    receipts = source.sources()
    checks['sources'] = (linear['sources'] == receipts and finite['sources'] == receipts
                         and btz['source']['sha256'] == source.sha(ROOT/'data/raw/holographic-btz-information-v1/maldacena_0106112v6.pdf'))
    checks['source_script_and_images'] = (linear['source_script_sha256'] == source.sha(ROOT/'scripts/holographic_qnec_sources.py')
        and all(value == source.sha(source.DERIVED/name) for name, value in linear['source_images'].items()))
    checks['dependency_graph'] = (finite['linear_script_sha256'] == linear['script_sha256']
        and finite['linear_report_sha256'] == artifacts['linear']['sha256']
        and jacobi['finite_script_sha256'] == finite['script_sha256']
        and jacobi['finite_report_sha256'] == artifacts['finite']['sha256']
        and jacobi['linear_script_sha256'] == linear['script_sha256']
        and all(r['jacobi_script_sha256'] == jacobi['script_sha256']
                and r['original_report_sha256'] == artifacts['jacobi']['sha256'] for r in (diagnostic, shooting)))
    arithmetic_path = ROOT/'data/derived/holographic-btz-information-v1/arithmetic_audit_20260930.json'
    arithmetic = json.loads(arithmetic_path.read_text())
    checks['arithmetic_audit_dependencies'] = (arithmetic['report_sha256'] == artifacts['btz']['sha256']
        and arithmetic['script_sha256'] == source.sha(ROOT/'scripts/audit_holographic_btz_information.py')
        and arithmetic['cases'] == 32 and arithmetic['all_checks_pass'])
    btz_expected = set(itertools.product((1., 3.), (2., 5.), (0., .25, 1., 2.), (0., .7)))
    btz_actual = {(r['beta'], r['dimension'], r['time_ratio'], r['angle']) for r in btz['rows']}
    checks['btz_coverage'] = (btz_actual == btz_expected and len(btz['rows']) == 32 and len(btz['states']) == 8
        and len(btz['paths']) == 4 and all([x['ratio'] for x in r['cutoffs']] == [32., 64., 128., 256.] for r in btz['rows']))
    checks['benchmark_checks'] = all(reports[n]['all_checks_pass'] and all(reports[n]['checks'].values()) for n in ('btz', 'linear', 'finite'))
    settings = {(16., -1), (16., 1), (64., 1)}
    expected_cases = {(A, s, e) for A, s in settings for e in (.01, .005, .0025)}
    checks['nonlinear_coverage'] = (len(jacobi['predictions']) == 3 and
        {(r['A'], r['direction']) for r in jacobi['predictions']} == settings and
        len(jacobi['comparisons']) == 9 and {(r['A'], r['direction'], r['epsilon']) for r in jacobi['comparisons']} == expected_cases)
    numerical = []
    for row in jacobi['comparisons']:
        pred = next(p for p in jacobi['predictions'] if (p['A'], p['direction']) == (row['A'], row['direction']))
        expected = pred['q1']+row['epsilon']*pred['q2']
        numerical.append(abs(row['prediction']-expected) < 1e-14 and abs(row['remainder']-(row['actual']-expected)) < 1e-14)
    checks['prediction_arithmetic'] = all(numerical)
    checks['challenge'] = (all(r['improvement_resolved'] and r['improvement'] > 5 for r in jacobi['comparisons'])
        and len(jacobi['scaling']) == 6 and all(r['resolved'] and r['status'] == 'PASS' and 3 < r['ratio'] < 5 for r in jacobi['scaling']))
    checks['original_failures_preserved'] = (not jacobi['all_checks_pass'] and not jacobi['checks']['bvp']
        and all(v for k, v in jacobi['checks'].items() if k != 'bvp')
        and not diagnostic['all_checks_pass'] and not diagnostic['checks']['replacement_convergence'])
    failed = [r for p in jacobi['predictions']+jacobi['thermal_predictions']+[x['prediction'] for x in jacobi['refinements']]
              for r in p['responses'] if r['status'] != 0]
    base = [r for r in shooting['rows'] if r['kind'] == 'base']
    checks['alternate_method_same_cases'] = (len(failed) == 2 and {r['lam'] for r in failed} == {.0005, .001}
        and all(r['A'] == 64. and r['direction'] == 1 and r['cutoff'] == .001 and r['tolerance'] == 1e-11 for r in failed)
        and len(base) == 2 and {r['lam'] for r in base} == {.0005, .001}
        and shooting['all_checks_pass'] and all(shooting['checks'].values())
        and max(abs(v) for r in shooting['rows'] for v in r['collocation_changes'].values()) < 1e-9)
    checks['claim_flags_honest'] = (not jacobi['novelty_established'] and not jacobi['global_hrt_minimality_proven']
        and not jacobi['bulk_quantum_entropy_computed'] and jacobi['uniform_remainder_bound'] is None
        and shooting['original_report_gate_still_failed'] and not shooting['collocation_root_cause_established']
        and not shooting['error_bound_certified'])
    docs = ['holographic_btz_information_results_20260930.md', 'holographic_qnec_results_20260930.md',
            'holographic_qnec_finite_results_20260930.md', 'holographic_qnec_jacobi_results_20260930.md',
            'holographic_qnec_prior_art_20260930.md', 'holographic_information_completion_audit_20260930.md']
    documents = {name: source.sha(ROOT/'docs'/name) for name in docs}
    return dict(status='ARTIFACT_INTEGRITY_AND_COVERAGE_AUDIT_NOT_A_PHYSICS_PROOF',
                script_sha256=source.sha(Path(__file__)), artifacts=artifacts,
                arithmetic_audit_sha256=source.sha(arithmetic_path), documents=documents,
                checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
                original_numerical_reports_all_pass=False, discovery_claim=False,
                new_numerical_replays_performed_by_this_script=False,
                limitations=['Scientific model-control and scope judgments are in the accompanying written audit.',
                             'This tool verifies current artifacts, dependencies and coverage, not mathematical correctness by hashes.',
                             'Failed collocation gates remain failed; alternate-method evidence is separately identified.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Goal evidence audit already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact evidence audit differs')
        print('Exact evidence audit replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(checks=report['checks'], all_checks_pass=report['all_checks_pass']), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Evidence audit failed; receipt retained')
