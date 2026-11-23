#!/usr/bin/env python3
"""Offline artifact checks and an alternative c-basis lifetime conversion."""

import argparse
from datetime import datetime, timezone
import itertools
import json
from pathlib import Path
import time

import mpmath as mp

from rn_response_pilot import (ROOT, OUTPUT, CONFIG_HASH, CONTRACT_HASH, baseline_gate,
    digest, load_configuration, response_gate, unpair, write_json)


def verify_manifest(directory):
    manifest = json.loads((directory/'artifacts.json').read_text())
    if set(p.name for p in directory.iterdir()) != set(manifest['files'])|{'artifacts.json'}:
        raise ValueError('Artifact inventory mismatch')
    for name,entry in manifest['files'].items():
        path = directory/name
        if Path(name).name!=name or path.is_symlink() or not path.is_file():
            raise ValueError('Unsafe artifact path')
        if path.stat().st_size!=entry['bytes'] or digest(path)!=entry['sha256']:
            raise ValueError(f'Artifact size/hash mismatch: {name}')
    return len(manifest['files'])


def direct_matching(record):
    omega = unpair(record['omega'])
    c = {int(k):unpair(v['delta_omega']) for k,v in record['responses'].items()}
    lifetime = lambda z: abs(mp.re(omega))*mp.im(z)/mp.im(omega)**2
    # Direct c-basis matching, independent of the runner's d0,d6,d9 conversion.
    return {'dirac':[lifetime(c[5]),lifetime(5*c[4]-26*c[5]+2*c[6]),lifetime(-20*c[7]+56*c[8])],
            'scalar':[lifetime(c[5]),lifetime(-mp.mpf('2.5')*c[4]-2*c[5]-c[6]),lifetime(mp.mpf('2.5')*c[7]+2*c[8])]}


def check_case_finite(row,stage):
    pairs = [row['omega']]
    scalars = []
    if stage=='baseline':
        pairs.extend(row['Y'])
        scalars.extend(row[k] for k in ('collocation_relative_residual','offgrid_relative_residual',
                       'continuation_distance','axial_coefficient_identity','frequency_identity'))
    else:
        scalars.append(row['frequency_identity'])
        for value in row['responses'].values():
            pairs.append(value['delta_omega'])
            pairs.extend(value['zeta'])
            scalars.append(value['linear_relative_residual'])
    if not all(mp.isfinite(unpair(z)) for z in pairs) or not all(mp.isfinite(mp.mpf(s)) for s in scalars):
        raise ValueError('Nonfinite numerical artifact')


def verify(directory):
    started = time.monotonic()
    config = load_configuration()
    count = verify_manifest(directory)
    summary = json.loads((directory/'summary.json').read_text())
    if summary['config_sha256']!=CONFIG_HASH or summary['contract_sha256']!=CONTRACT_HASH:
        raise ValueError('Run inputs do not match frozen pilot')
    for path,expected in summary['code_sha256'].items():
        if digest(ROOT/path)!=expected:
            raise ValueError(f'Run code changed: {path}')
    for stage in ('baseline','response'):
        section = config[stage]
        charges = config['background']['Q'] if stage=='baseline' else section['Q']
        expected = set(itertools.product(config['background']['parities'],section['degrees'],section['decimal_precisions'],charges))
        actual = []
        for path in directory.glob(f'{stage}_*_n*_p*_Q*.json'):
            row = json.loads(path.read_text())
            check_case_finite(row,stage)
            actual.append(tuple(row[k] for k in ('parity','degree','dps','Q')))
        if len(actual)!=len(expected) or set(actual)!=expected:
            raise ValueError(f'{stage} case coverage mismatch')
    reference = json.loads((directory/'reference.json').read_text())
    mp.mp.dps = 65
    reference_check = abs(unpair(reference['omega'])-unpair(config['baseline']['reference_omega']))
    if reference_check>mp.mpf(config['baseline']['reference_difference_max']):
        raise ValueError('Recomputed reference differs from predeclared value')
    base,resp = baseline_gate(config,directory,reference),response_gate(config,directory)
    for name,result in (('baseline',base),('response',resp)):
        if result!=json.loads((directory/f'{name}_gate.json').read_text()):
            raise ValueError(f'{name} saved gate differs from recomputation')
    if not base['pass'] or not resp['pass']:
        raise ValueError('Numerical controls did not pass')
    published = json.loads((directory/'matching.json').read_text())['rows']
    matching_checks = []
    for row in published:
        parity,Q = row['parity'],row['Q']
        direct = []
        for n,p in ((48,55),(36,55),(48,35)):
            raw = json.loads((directory/f'response_{parity}_n{n}_p{p}_Q{Q}.json').read_text())
            direct.append(direct_matching(raw))
        for model in ('dirac','scalar'):
            for i,label in enumerate(('H','A','B')):
                target = mp.mpf(row[f'{model}_H_A_B'][i])
                value = direct[0][model][i]
                difference = abs(value-target)
                # The two maps differ only by tested null directions; no new fitting.
                limit = mp.mpf('1e-5')*max(1,abs(value),abs(target))
                matching_checks.append({'parity':parity,'Q':Q,'model':model,'coefficient':label,
                    'direct_c_basis_value':str(value),'invariant_basis_value':str(target),
                    'map_discrepancy':str(difference),'pass':bool(difference<=limit),
                    'grid_drift_estimate':str(abs(value-direct[1][model][i])),
                    'precision_drift_estimate':str(abs(value-direct[2][model][i]))})
    if not all(r['pass'] for r in matching_checks):
        raise ValueError('Direct matching cross-check failed')
    result = {'status':'OFFLINE_ARTIFACT_AND_ALTERNATIVE_MATCHING_CHECKS_PASS',
        'source_run':str(directory.relative_to(ROOT)),'verified_artifacts':count,
        'source_manifest_sha256':digest(directory/'artifacts.json'),
        'verifier_sha256':digest(Path(__file__)),'reference_difference':str(reference_check),
        'baseline_checks_recomputed':len(base['checks']),'response_checks_recomputed':len(resp['checks']),
        'matching_checks':matching_checks,'elapsed_seconds':time.monotonic()-started,
        'limitation':'Reuses numerical gate code; alternative c-basis bookkeeping is not an independent QNM solver or rigorous error certificate'}
    now = datetime.now(timezone.utc)
    path = OUTPUT/f'verification_{now.strftime("%Y%m%dT%H%M%S%fZ")}.json'
    write_json(path,result)
    print(json.dumps({'report':str(path),'status':result['status'],'verified_artifacts':count,
        'max_matching_discrepancy':str(max(mp.mpf(r['map_discrepancy']) for r in matching_checks))},indent=2))
    return result


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run',type=Path)
    args = parser.parse_args()
    verify(args.run.resolve())
