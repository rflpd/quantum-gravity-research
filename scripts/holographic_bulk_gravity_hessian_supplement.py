"""Diagnose the exact-quadratic exception in the frozen action benchmark."""

import argparse
import json

import mpmath as mp
import sympy as sp

import holographic_bulk_gravity_hessian as gravity
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-gravity-hessian-supplement-v1/report.json'
BASE = 'data/derived/holographic-bulk-gravity-hessian-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_gravity_hessian_supplement_protocol_20261013.md'


def exact_identity():
    e, t, f, h, z = sp.symbols('e t f h z', real=True, nonzero=True)
    quadratic = (e*f+t*h)**2/(8*sp.pi*z)
    step = sp.symbols('step', positive=True)
    difference = sum(i*j*quadratic.subs({e: i*step, t: j*step})
                     for i, j in ((1, 1), (1, -1), (-1, 1), (-1, -1)))/(4*step**2)
    return sp.simplify(difference-f*h/(4*sp.pi*z)) == 0


def make_report():
    base = json.loads((ROOT/BASE).read_text())
    samples = []
    with mp.workdps(80):
        predicted = gravity.hessian_prediction('tracefree')
        for step in map(mp.mpf, ('.001', '.0005', '.00025')):
            values = [gravity.action('tracefree', i*step, j*step)
                      for i, j in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
            actual = (values[0]-values[1]-values[2]+values[3])/(4*step**2)
            samples.append(dict(step=float(step), action_values=[str(v) for v in values],
                                hessian=str(actual), relative_error=float(abs(actual/predicted-1))))
    gates = dict(exact_quadratic=exact_identity(),
        original_other_gates=all(value for key, value in base['gates'].items() if key != 'step_refinement'),
        nonquadratic_refinement=all(r['samples'][2]['relative_error']<r['samples'][1]['relative_error']
            <r['samples'][0]['relative_error'] for r in base['rows'] if r['profile'] != 'tracefree'),
        original_quadratic_precision=all(s['relative_error']<1e-35 for r in base['rows']
            if r['profile']=='tracefree' for s in r['samples']),
        higher_precision=all(s['relative_error']<1e-60 for s in samples))
    paths = [BASE, PROTOCOL, 'scripts/holographic_bulk_gravity_hessian.py',
             'scripts/holographic_bulk_gravity_hessian_supplement.py',
             'tests/test_holographic_bulk_gravity_hessian_supplement.py',
             'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(samples=samples, gates=gates, all_gates_pass=all(gates.values()),
                original_all_gates_pass=base['all_gates_pass'],
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Exact-quadratic refinement diagnosis; original failed report remains failed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full exact-quadratic supplement replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Supplement failed; report preserved')


if __name__ == '__main__':
    main()
