#!/usr/bin/env python3
"""Combine source-uniform Mellin and modular-tail bounds, without F1 runs."""
import json
import time

import mpmath as mp

from holographic_mixed_mellin_budget import ROOT, OUT, budget, domain, absolute, scalar, relative, sha, dump


def constants():
    v = domain()
    dplus = 2*(mp.cosh(2*v['ustar'])+mp.cos(2*v['delta']))
    beta = (mp.pi/2-v['delta']-v['epsilon'])/2
    gA = 2*(1+mp.cos(2*beta))
    gB = 4*mp.sin(v['delta'])**2
    v.update(dplus=dplus, gA=gA, gB=gB,
             bounding_ur=2*mp.log(dplus/gA), bounding_vr=2*mp.log(gB/gA))
    v['K'] = absolute(mp.mpf('.25'), mp.mpf('.25'), v['eta'])[0]
    return v


def tail(L, K):
    sigma = 2*mp.pi*L
    # These finite decimal constants were rounded UP and interval checked
    # in the independent domain review. The evaluation below is not interval.
    return (K*(mp.mpf('3.600399')*mp.exp(-2*sigma)
               +mp.mpf('79.508461')*mp.exp(-mp.mpf('3.5')*sigma))
            +mp.mpf('67.873655')*mp.exp(-3*sigma)
            +(mp.mpf('11719.518')+mp.mpf('2871.139')*sigma)*mp.exp(-4*sigma))


def build():
    start = time.monotonic()
    names = ['scripts/holographic_mixed_combined_budget.py',
             'scripts/holographic_mixed_mellin_budget.py',
             'docs/holographic_mixed_combined_budget_protocol_20261024.md',
             'docs/holographic_mixed_domain_budget_review_20261024.md',
             'docs/holographic_mixed_mellin_budget_review_20261024.md',
             'data/derived/holographic-mixed-mellin-budget-v1/report.json']
    inputs = {p: sha(ROOT/p) for p in names}
    report = json.loads((OUT/'report.json').read_text())
    if not report['all_pass']:
        raise AssertionError('Parent budget failed')
    for p, digest in report['inputs'].items():
        if sha(ROOT/p) != digest:
            raise AssertionError('Parent input changed: '+p)
    by_precision = []
    rows = []
    for precision in (60, 90):
        with mp.workdps(precision):
            v = constants()
            table = []
            for old in report['candidates']:
                b = budget(old['count'], old['step'], old['cutoff'], old['contour'],
                           v['eta'], v['bounding_ur'], v['bounding_vr'])
                for L in (1, 2, 3, 4):
                    mass = mp.tanh(mp.pi*L)/2
                    error = {k: mass*b[k] for k in ('pole', 'mesh', 'window')}
                    error['modular_tail'] = tail(L, v['K'])
                    error['sum'] = mp.fsum(error.values())
                    table.append(error)
                    if precision == 90:
                        n = b['n']
                        rows.append({'count': old['count'], 'step': old['step'],
                            'cutoff': old['cutoff'], 'contour': old['contour'], 'L': L,
                            'selected_shift': scalar(b['shift']),
                            'partial_errors': {k: scalar(x) for k, x in error.items()},
                            'retained_frequency_index': n,
                            'one_complex128_matrix_bytes': 16*(2*n+1)**2,
                            'lattice_entries': (2*n+1)**2,
                            'existing_spectral_term_count': old['count']*(4*n+1)})
            by_precision.append(table)
            if precision == 90:
                saved_constants = {k: scalar(x) for k, x in v.items()}
                saved_tails = [{'L': L, 'bound': scalar(tail(L, v['K']))} for L in (1, 2, 3, 4)]
    with mp.workdps(90):
        refinement = max(relative(a[k], b[k]) for a, b in zip(*by_precision) for k in a)
    choices = []
    for target in (1e-6, 1e-8, 1e-10):
        passing = [r for r in rows if r['partial_errors']['sum']['float'] <= target]
        best = min(passing, key=lambda r: (r['lattice_entries'], r['L'], r['count'])) if passing else None
        choices.append({'partial_target': target, 'passing_candidates': len(passing), 'candidate': best})
    gates = {'parent_passed': report['all_pass'], 'input_hashes': True,
             'precision_refinement': bool(refinement < mp.mpf('1e-40')),
             'positive_components': all(v['float'] > 0 for r in rows for v in r['partial_errors'].values()),
             'tail_decreases': all(a['bound']['float'] > b['bound']['float'] for a, b in zip(saved_tails, saved_tails[1:]))}
    return {'schema': 1, 'inputs': inputs, 'constants': saved_constants,
            'modular_tails': saved_tails, 'rows': rows, 'resource_choices': choices,
            'max_precision_relative_change': scalar(refinement), 'gates': gates,
            'all_pass': all(gates.values()), 'seconds': time.monotonic()-start,
            'scope': 'Formal tree source-integrated Mellin approximation and complete modular-tail errors only',
            'bound_evaluation': '60/90 digits; not outward interval certification',
            'source_quadrature_bounded': False, 'compact_modular_quadrature_bounded': False,
            'normalization_numeric_error_bounded': False, 'floating_error_bounded': False,
            'new_F1_or_Q1_values': False, 'large_lattices_allocated': False,
            'bulk_reconstruction_complete': False, 'finite_G_derivative_control': False}


if __name__ == '__main__':
    if (OUT/'combined.json').exists():
        raise FileExistsError(OUT/'combined.json')
    result = build()
    dump(OUT/'combined.json', result)
    print(json.dumps({'all_pass': result['all_pass'], 'gates': result['gates'],
                      'seconds': result['seconds'], 'resource_choices': result['resource_choices']}))
    raise SystemExit(0 if result['all_pass'] else 2)
