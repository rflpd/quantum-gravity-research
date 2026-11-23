#!/usr/bin/env python3
"""Different amplitude differences and boundary-current check for cubic NS5."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np

import ns5_cubic_response as main


PARENT_SHA = 'b9379bfa48c9fde464f085b23b15b94db66ed8aefe097a8ceb5dc7fe036c0326'
OUT = main.OUT.with_name('amplitude_audit_20260930.json')
PROTOCOL = main.ROOT / 'docs/ns5_cubic_audit_protocol_20260930.md'


def v_case(case):
    n, amplitude, corrected = case
    c = np.array([0., 0., amplitude, 0.])
    if corrected:
        c = main.canonical_input(c)
    fields = main.nonlinear(n, c)
    return dict(n=n, amplitude=amplitude, corrected=corrected,
                endpoint=fields[-1, -1].tolist(), min_x=float(fields[..., 0].min()))


def boundary_check(n, leg):
    nodes, eps = np.linspace(0, .5, n+1), 1e-5
    c = np.zeros(4)
    c[2*leg:2*leg+2] = [.02, .01]
    background = main.boundary(nodes, c, leg)
    tangents = []
    for index in (2*leg, 2*leg+1):
        delta = np.zeros(4)
        delta[index] = eps
        tangents.append((main.boundary(nodes, c+delta, leg)-main.boundary(nodes, c-delta, leg))/(2*eps))
    current = main.canonical.edge_current(background, *tangents, .5/n)
    analytic = main.boundary_form(c[2*leg:2*leg+2], leg)
    return dict(n=n, leg=leg, current=current, analytic=analytic, error=abs(current['total']-analytic))


def calculate(workers):
    if main.base.sha(main.OUT) != PARENT_SHA:
        raise ValueError('Primary cubic report changed')
    parent = json.loads(main.OUT.read_text())
    if main.base.sha(Path(main.__file__)) != parent['script_sha256']:
        raise ValueError('Primary cubic implementation changed')
    main.sources()
    cases = [(n, a, corrected) for n in (256, 512) for a in (.02, .01, .005) for corrected in (False, True)]
    if workers == 1:
        rows = list(map(v_case, cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            rows = list(executor.map(v_case, cases))
    lookup = {(r['n'], r['amplitude'], r['corrected']): r['endpoint'][2] for r in rows}
    old = {(r['n'], r['direction'], r['amplitude'], r['corrected']): r['endpoint'][2] for r in parent['nonlinear']}
    comparisons = []
    for n in (256, 512):
        ref = next(r for r in parent['hierarchies'] if r['n'] == n)
        for indices in ((0, 0, 2), (0, 2, 2)):
            estimates = []
            for a in (.01, .005):
                plus, minus = old[n, 1, a, False], old[n, 2, a, False]
                estimate = ((plus-minus-2*lookup[n, a, False]) if indices == (0, 0, 2)
                            else (plus+minus-2*old[n, 0, a, False]))/a**3
                estimates.append(estimate)
            expected = ref['raw_cubic'][main.TRIPLES.index(indices)]
            extrapolated = (4*estimates[1]-estimates[0])/3
            comparisons.append(dict(n=n, label=''.join(map(str, indices)), expected=expected,
                                    estimates=estimates, extrapolated=extrapolated, error=abs(extrapolated-expected)))
        for corrected in (False, True):
            estimates = [8*(lookup[n, a, corrected]-2*lookup[n, a/2, corrected])/a**3 for a in (.02, .01)]
            expected = ref['canonical_cubic' if corrected else 'raw_cubic'][main.TRIPLES.index((2, 2, 2))]
            extrapolated = (4*estimates[1]-estimates[0])/3
            comparisons.append(dict(n=n, label='222_canonical' if corrected else '222_raw', expected=expected,
                                    estimates=estimates, extrapolated=extrapolated, error=abs(extrapolated-expected)))
    boundaries = [boundary_check(n, leg) for leg in (0, 1) for n in (2048, 4096)]
    checks = dict(amplitude_audit=all(r['error'] < max(1e-5, .001*abs(r['expected'])) for r in comparisons),
                  boundary_audit=all(r['error'] < 1e-5 for r in boundaries if r['n'] == 4096),
                  boundary_refinement=all(boundaries[i+1]['error'] < boundaries[i]['error'] for i in (0, 2)),
                  positive_x=min(r['min_x'] for r in rows) > 0)
    return dict(status='CLASSICAL_MIXED_CUBIC_AND_BOUNDARY_DERIVATIVE_AUDIT', parent_sha256=PARENT_SHA,
                script_sha256=main.base.sha(Path(__file__)), protocol_sha256=main.base.sha(PROTOCOL),
                requested_workers=workers, rows=rows, comparisons=comparisons, boundaries=boundaries,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Reuses primary nonlinear PDE solver; different derivative combinations, not independent solver.',
                             'Boundary current uses independent finite variation rather than analytic focusing jets.',
                             'No quantum-state, new-physics or external-review claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=12, choices=range(1, 13))
    args = parser.parse_args()
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Cubic audit replay differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'comparisons', 'boundaries')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Cubic audit failed; report retained')
