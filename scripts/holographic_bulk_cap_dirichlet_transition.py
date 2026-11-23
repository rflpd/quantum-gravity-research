"""Supplement: transition Fourier quadrature for the frozen Dirichlet run."""
import argparse
import json
from unittest.mock import patch

import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_dirichlet as base
from holographic_bulk_cap_loop import CapWeight
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-dirichlet-transition-v1/report.json'
ANCHOR = ROOT/'data/derived/holographic-bulk-cap-dirichlet-v1/report.json'


def make_report():
    anchor = json.loads(ANCHOR.read_text())
    for path,digest in anchor['provenance'].items():
        if sha(ROOT/path)!=digest:
            raise ValueError('Frozen anchor changed: '+path)
    row = anchor['runs'][1]
    def refined(P,ell,source):
        return CapWeight(P,ell,source=source,order=128)
    with patch.object(base,'CapWeight',refined):
        current = base.integrate(tuple(row['config']))
    old,new = np.array(row['real']),np.array(current['real'])
    difference = float(np.linalg.norm(new-old)/np.linalg.norm(old))
    component = (np.abs(new-old)/np.maximum(np.abs(old),1e-12)).tolist()
    gates = dict(transition_refinement=difference<1e-5,
                 real_symmetry=float(np.linalg.norm(current['imag'])/np.linalg.norm(new))<1e-10)
    paths = ['scripts/holographic_bulk_cap_dirichlet_transition.py',
             'docs/holographic_bulk_cap_dirichlet_transition_protocol_20261014.md',
             'scripts/holographic_bulk_cap_dirichlet.py','scripts/holographic_bulk_cap_loop.py',
             str(ANCHOR.relative_to(ROOT))]
    return dict(run=current,relative_difference=difference,component_relative=component,
                gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full Dirichlet transition replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
