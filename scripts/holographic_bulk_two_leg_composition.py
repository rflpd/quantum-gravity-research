#!/usr/bin/env python3
"""Transparent multiresolution accounting, preserving failed input reports."""

import argparse
import json

import numpy as np

import holographic_bulk_two_leg_slab as slab
import holographic_bulk_projector_source as auxiliary
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

base = slab.base
OUT = ROOT/'data/derived/holographic-bulk-two-leg-composition-v1/report.json'
INPUTS = ('holographic-bulk-two-leg-slab-v1','holographic-bulk-projector-source-v1',
          'holographic-bulk-projector-spatial-v1')


def checked_report(path,checked):
    report = json.loads(path.read_text())
    for name,digest in report['provenance'].items():
        if sha(ROOT/name) != digest:
            raise AssertionError('Provenance mismatch: '+name)
        checked[name] = digest
    return report


def physical_differences(left,right,scale):
    volumes = abs(base.unpack(left['volumes'])[:2]-base.unpack(right['volumes'])[:2])/scale
    faces = {k:float(abs(base.unpack(left['faces'][k])-base.unpack(right['faces'][k]))/scale)
             for k in right['faces']}
    total = float(abs(base.unpack(left['face_sum'])-base.unpack(right['face_sum']))/scale)
    return dict(volumes=volumes.tolist(),faces=faces,total=total,
                maximum=max(*volumes,*faces.values(),total))


def auxiliary_values(row):
    return base.unpack(row['volume']),-base.unpack(row['faces']['0:0'])[1]


def make_report():
    checked = {}
    paths = [ROOT/f'data/derived/{name}/report.json' for name in INPUTS]
    actual,source,spatial = [checked_report(path,checked) for path in paths]
    reference = actual['summaries']['12']['reference']
    coarse = actual['summaries']['8']['reference']
    low = source['rows'][-1]
    high,probe = spatial['rows']
    assert tuple(source['cap_config']) == slab.CAP == auxiliary.CAP_CONFIG
    assert source['step'] == auxiliary.STEP == .001
    assert actual['epsilon'] == slab.EPS == .08
    assert (low['order'],low['source_order']) == (28,1024)
    assert (high['order'],high['source_order']) == (40,1024)
    assert (probe['order'],probe['source_order']) == (40,1536)
    assert spatial['all_gates_pass']
    scale = reference['scale']
    changes = dict(observation=physical_differences(coarse,reference,scale))
    changes.update({v:physical_differences(actual['summaries']['12'][v],reference,scale)
                    for v in slab.VARIANTS[1:]})
    lo,hi,pr = map(auxiliary_values,(low,high,probe))
    aux_changes = {name:(abs(np.asarray(other)-hi)/scale).tolist()
                   for name,other in (('observation',lo),('probe',pr))}
    initial = base.unpack(reference['initial_current'])
    mismatch = initial-hi[1]
    mismatch_change = float((abs(initial-base.unpack(coarse['initial_current']))+abs(hi[1]-lo[1]))/scale)
    factor = 9/(64*np.pi)
    inherited = {k:actual['gates'][k] for k in
        ('green','node_source','node_probe','node_stencil','node_tt','volume_route','all_faces')}
    gates = dict(inherited,actual_refinements=max(c['maximum'] for c in changes.values())<1e-4,
        auxiliary_refinements=max(v for c in aux_changes.values() for v in c)<1e-4,
        initial_mismatch_refinement=mismatch_change<1e-4)
    provenance = {str(path.relative_to(ROOT)):sha(path) for path in paths}
    for name in ('scripts/holographic_bulk_two_leg_composition.py',
                 'tests/test_holographic_bulk_two_leg_composition.py',
                 'docs/holographic_bulk_two_leg_composition_protocol_20261009.md'):
        provenance[name] = sha(ROOT/name)
    return dict(schema='holographic-bulk-two-leg-composition-v1',common_scale=scale,
        actual_summary=reference,actual_refinements=changes,auxiliary_refinements=aux_changes,
        initial_mismatch_refinement=mismatch_change,
        values=dict(exchange_integral=base.packed(hi[0]),initial_current=base.packed(initial),
            initial_descendant=base.packed(hi[1]),initial_mismatch=base.packed(mismatch),
            exchange_over_G=base.packed(-factor*hi[0]),initial_current_over_G=base.packed(factor*initial),
            initial_mismatch_over_G=base.packed(factor*mismatch)),
        inherited_failed_gates={k:v for k,v in actual['gates'].items() if not v},
        checked_input_provenance=checked,provenance=provenance,gates=gates,all_gates_pass=all(gates.values()),
        scope=dict(posthoc_resolution_composition=True,input_failures_retained=True,
            new_production=False,rigorous_error_bound=False,regulator_removed=False,
            physical_entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Composition provenance and arithmetic replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(dict(gates=report['gates'],mismatch_change=report['initial_mismatch_refinement']),indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Composition gates failed; report preserved')


if __name__ == '__main__':
    main()
