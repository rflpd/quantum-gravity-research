#!/usr/bin/env python3
"""Recheck quantum-extension evidence without equating green gates with novelty."""

import argparse
import itertools
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import holographic_quantum_static as static
import holographic_quench_control as quench
import holographic_relative_entropy as relative
import holographic_moving_entropy as moving
import audit_holographic_quench_replay as replay

ROOT = static.ROOT
OUT = ROOT/'data/derived/holographic-quantum-goal-audit-v1/report.json'


def coverage(rows, keys, expected):
    actual = [tuple(row[key] for key in keys) for row in rows]
    return len(actual)==len(expected) and len(set(actual))==len(actual) and set(actual)==set(expected)


def hashes_match(hashes):
    return all((ROOT/name).is_file() and static.source.sha(ROOT/name)==expected for name,expected in hashes.items())


def command_receipt(arguments, exit_code, marker, unit_tests=False):
    command = [sys.executable]+arguments
    environment = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    result = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, text=True, timeout=240)
    output = result.stdout+result.stderr
    if unit_tests:
        output = re.sub(r'Ran (\d+) tests in [0-9.]+s',r'Ran \1 tests (runtime omitted)',output)
    return dict(command=arguments, exit_code=result.returncode, expected_exit_code=exit_code,
                expected_marker=marker, marker_present=marker in output,
                passed=result.returncode==exit_code and marker in output, output=output)


def calculate():
    paths = dict(static=static.OUT,quench=quench.OUT,relative=relative.OUT,moving=moving.OUT)
    reports = {name:json.loads(path.read_text()) for name,path in paths.items()}
    a,b,c,d = [reports[name] for name in ('static','quench','relative','moving')]
    artifacts = {name:dict(path=str(path.relative_to(ROOT)),sha256=static.source.sha(path)) for name,path in paths.items()}
    checks = {}
    for name, module in (('static',static),('quench',quench)):
        record = reports[name]
        checks[name+'_pins'] = (record['script_sha256']==static.source.sha(Path(module.__file__))
            and record['protocol_sha256']==static.source.sha(module.PROTOCOL)
            and record['source_script_sha256']==static.source.sha(Path(module.source.__file__)))
    checks['nonlinear_dependency_hashes'] = hashes_match(c['hashes']) and hashes_match(d['hashes'])
    checks['static_sources'] = a['sources']==static.source.sources()
    checks['dynamical_sources'] = b['sources']==quench.source.sources() and c['quench_sources']==b['sources']
    checks['new_sources'] = c['source']==relative.source.source() and d['source']==moving.source.source() and d['relative_source']==c['source']
    checks['static_to_quench_dependency'] = b['static_report_sha256']==artifacts['static']['sha256']
    checks['all_retained_numerical_gates'] = all(row['all_checks_pass'] and all(row['checks'].values()) for row in reports.values())
    checks['static_coverage'] = (len(a['quadratures'])==4 and len(a['replicas'])==3
        and all(len(r['direct_sums'])==11 for r in a['replicas']) and a['primary_coefficient_exact']=='1/280')
    expected = set(itertools.product((1.5,2.),(0.,.5,1.5),(0.,.7),(.1,.2)))
    checks['quench_coverage'] = coverage(b['rows'],('delta','t','center','radius'),expected)
    checks['centered_coverage'] = coverage(c['centered'],('radius',),{(.08,),(.04,),(.02,)})
    expected = {(t,x,r) for t,x in ((.5,.7),(1.5,.7),(.5,-.7)) for r in (.08,.04,.02)}
    checks['moving_coverage'] = coverage(d['rows'],('time','center','radius'),expected)
    checks['moving_prediction_arithmetic'] = all(
        abs(row['corrected']-row['leading']*(1+row['d2']*row['radius']**2))<1e-25
        and row['resolved'] and row['improvement']>5 for row in d['rows'])
    checks['nonlinear_remainder_challenge'] = (len(c['centered_scaling'])==2 and all(12<x<20 for x in c['centered_scaling'])
        and len(d['remainder_ratios'])==6 and all(12<x<20 for x in d['remainder_ratios']))
    checks['nonlinear_state_not_gaussian_shortcut'] = (len(c['oscillator_controls'])==4 and len(d['oscillators'])==8
        and len(d['fourier_controls'])==8 and d['normalization_algebra']=='1'
        and d['checks']['complex_oscillator_contractions'] and d['checks']['full_spectral_normalization'])
    checks['scope_flags'] = (not a['novel_physics'] and not a['full_quantum_gravity']
        and not b['full_nonlinear_entropy_computed'] and not b['new_physics']
        and all(not r['full_entropy_computed'] and not r['new_physics'] and not r['novelty_established'] for r in (c,d)))
    preserved = json.loads(replay.OUT.read_text())
    checks['original_replay_failure_retained'] = (preserved['original_verify_status']=='FAIL_PRESERVED_TUPLE_LIST_COMPARISON'
        and preserved['all_checks_pass'] and hashes_match(preserved['artifacts']))

    commands = [
        (['scripts/holographic_quantum_static.py','--verify'],0,'Exact static quantum benchmark replay passed'),
        (['scripts/holographic_quench_control.py','--verify'],1,'AssertionError: Exact quench report replay differs'),
        (['scripts/audit_holographic_quench_replay.py','--verify'],0,'Exact replay-audit receipt matches'),
        (['scripts/holographic_relative_entropy.py','--verify'],0,'Exact nonlinear report replay passed'),
        (['scripts/holographic_moving_entropy.py','--verify'],0,'Exact moving report replay passed'),
        (['scripts/audit_holographic_information_goal.py','--verify'],0,'Exact evidence audit replay passed'),
    ]
    replays = [command_receipt(*command) for command in commands]
    replays.append(command_receipt(['-m','unittest','discover','-s','tests','-p','test_holographic*.py'],0,
                                   'Ran 65 tests (runtime omitted)',unit_tests=True))
    checks['fresh_replays_and_regression_suite'] = all(r['passed'] for r in replays) and replays[-1]['output'].rstrip().endswith('OK')
    documents = ('holographic_quantum_extension_goal_20260930.md','holographic_quantum_feasibility_20260930.md',
                 'holographic_quantum_review_20260930.md','holographic_quantum_requirements_audit_20260930.md',
                 'holographic_entropy_remainder_candidate_20260930.md')
    return dict(status='EVIDENCE_VERIFIED_GOAL_NOT_COMPLETE_OPEN_QUESTION_UNQUALIFIED',
        script_sha256=static.source.sha(Path(__file__)),artifacts=artifacts,
        documents={name:static.source.sha(ROOT/'docs'/name) for name in documents},
        checks={k:bool(v) for k,v in checks.items()},all_evidence_checks_pass=bool(all(checks.values())),
        fresh_replays=replays,goal_complete=False,community_open_question_established=False,
        novelty_established=False,external_review_performed=False,
        limitations=['Integrity, fresh replay and finite coverage do not certify physics or novelty.',
                     'An expected original CLI failure remains failed; its serialized audit is separate.',
                     'The written requirement audit, not these numerical gates, determines incomplete scope.'])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen quantum audit already exists')
    report=calculate()
    serialized=json.dumps(report,indent=2,allow_nan=False)+'\n'
    if args.verify:
        if OUT.read_text()!=serialized:
            raise AssertionError('Quantum evidence audit replay differs')
        print('Exact quantum evidence audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
    print(json.dumps(dict(checks=report['checks'],goal_complete=report['goal_complete']),indent=2))
    if not report['all_evidence_checks_pass']:
        raise AssertionError('Quantum evidence audit gate failed; report retained')
