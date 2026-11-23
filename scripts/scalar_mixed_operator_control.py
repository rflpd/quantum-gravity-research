#!/usr/bin/env python3
"""Direct mixed local scalar operator check; no new-physics claim."""

from functools import lru_cache
import itertools
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as poly

import cubic_axial_response_control as cubic
import quartic_response_control as quartic
import quartic_dual_response_control as dual
import local_axial_series as series
import quartic_gr_global_control as gr
import scalar_local_order_comparison as comparison
from geometry_bridge_benchmark import ROOT, digest


def weights(u):
    if not math.isfinite(u) or u < 10:
        raise ValueError('Require finite m*M>=10')
    # Coupling is alpha=lambda/M^4; source dual differs by a factor four.
    return 1/32, -11/(20*u*u), -1/(80*u*u)


@lru_cache(maxsize=4)
def prepared(u):
    w = weights(u)
    sources = [cubic.prepared('d9')[0], quartic.prepared_operator()[0], dual.arrays()]
    for source in sources[1:]:
        for index in (0, 2):
            np.testing.assert_allclose(source[index], sources[0][index], rtol=0, atol=0)
    corrections = []
    for index in (1, 3):
        total = np.array([0.])
        for factor, source in zip(w, sources):
            total = poly.polyadd(total, factor*source[index])
        corrections.append(total)
    return sources[0][0], corrections[0], sources[0][2], corrections[1]


def evaluate(arrays, r, coupling):
    a0, a1, u0, u1 = arrays
    a = poly.polyadd(a0, coupling*a1)
    potential = poly.polyadd(u0, coupling*u1)
    return (poly.polyval(1/r, a), -poly.polyval(1/r, poly.polyder(a))/r**2,
            poly.polyval(1/r, potential))


def mismatch(omega, settings):
    arrays = prepared(settings['u'])
    b = settings['coupling']

    def operator(r):
        return evaluate(arrays, r, b)

    def boundary(omega, ell, epsilon, outer, order):
        p, c = series.horizon(arrays, omega, 6, b)
        inner = p/epsilon + poly.polyval(epsilon, poly.polyder(c))/poly.polyval(epsilon, c)
        c = series.outgoing(arrays, omega, order, b)
        amplitude = poly.polyval(1/outer, c)
        derivative = -poly.polyval(1/outer, poly.polyder(c))/outer**2
        return inner, 1j*omega/operator(outer)[0] + derivative/amplitude

    return gr.mismatch(omega, settings, operator, boundary)


def calculate():
    data = comparison.load_inputs()
    comparison.coefficients(data)
    u = 10.
    k3 = [complex(*r['canonical_derivative']) for r in data['cubic']['rows'] if r['direction']=='d9']
    k1 = [-complex(*r['derivative']) for r in data['quartic1']['rows']]
    k2 = [complex(*r['canonical_response']) for r in data['quartic2']['rows']]
    expected = [a+(11*b+c)/(20*u*u) for a,b,c in itertools.product(k3,k1,k2)]
    base = dict(match=3., epsilon=.01, length=60., angle=.7, order=16, rtol=2e-11, u=u)
    variants = [base, {**base, 'match':4., 'epsilon':.003, 'length':80., 'angle':.9, 'order':18}]
    thresholds = dict(response_difference=5e-6, spread=5e-6, root_residual=1e-7)
    rows = []
    for variant, settings in enumerate(variants):
        for step in (3e-4, 1e-4):
            roots = [gr.solve_case({**settings, 'coupling':sign*step}, mismatch) for sign in (-1,1)]
            response = (complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
            row = dict(variant=variant, step=step, roots=roots,
                       response=[response.real,response.imag],
                       max_difference_from_saved_sums=max(abs(response-e) for e in expected))
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='roots'}), flush=True)
    values = [complex(*r['response']) for r in rows]
    spread = max(abs(a-b) for a in values for b in values)
    passed = (spread < thresholds['spread']
              and all(r['max_difference_from_saved_sums'] < thresholds['response_difference'] for r in rows)
              and all(r['root_success'] and r['matching_residual'] < thresholds['root_residual']
                      for row in rows for r in row['roots']))
    dependencies = ('cubic_axial_response_control.py', 'cubic_axial_operator_control.py',
                    'quartic_response_control.py', 'quartic_liouville_control.py',
                    'quartic_dual_response_control.py', 'local_axial_series.py',
                    'quartic_horizon_refinement.py', 'quartic_gr_global_control.py',
                    'scalar_local_order_comparison.py')
    return dict(status='MIXED_LOCAL_OPERATOR_CONSISTENCY_NOT_NEW_PHYSICS',
                script_sha256=digest(Path(__file__).read_bytes()),
                dependencies={n:digest((ROOT/'scripts'/n).read_bytes()) for n in dependencies},
                inputs=comparison.INPUTS, u=u, source_weights=weights(u),
                coupling='alpha=lambda/M_BH^4; bookkeeping derivative, not assigned physical G/M^2',
                expected_sums=[[z.real,z.imag] for z in expected], rows=rows,
                thresholds=thresholds, spread=spread, all_checks_pass=passed,
                new_physics_claim=False,
                limitations=['Shared source operators, series and root solver; not an independent solver.',
                             'Finite-coupling roots have unspecified higher-order contamination.',
                             'Only local one-loop scalar vacuum terms and the axial ell=2 fundamental mode.',
                             'No nonlocal finite-mass completion, detector forecast or remainder bound.'])


if __name__ == '__main__':
    result = calculate()
    output = ROOT/'data/derived/scalar-mixed-operator-control-v1/report.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)), 'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('Mixed operator check failed; report retained')
