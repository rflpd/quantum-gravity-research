#!/usr/bin/env python3
"""Actual-source finite EH gauge balance with both charges and stress terms."""

import argparse
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_surface as surface
from holographic_bulk_ward import metric

OUT = ROOT/'data/derived/holographic-bulk-gauge-surface-balance-v1/report.json'


def local(r, y, ns=64, nphi=128):
    r, y = np.broadcast_arrays(np.asarray(r), np.asarray(y))
    f, tt, _, _ = surface.scalar_jets(r, y, ns, nphi)
    fv, fr, fy, frr, fry, fyy = np.moveaxis(f, -1, 0)
    tv, tr, ty, _, _, _ = np.moveaxis(tt, -1, 0)
    a = r*r-1
    g = metric(r)
    inv = 1/g
    hf = np.zeros(r.shape+(3, 3))
    hf[..., 0, 0] = tv-r*a*fr+a*fv
    hf[..., 1, 1] = frr+r/a*fr-fv/a
    hf[..., 2, 2] = fyy+r*a*fr-r*r*fv
    hf[..., 1, 2] = hf[..., 2, 1] = fry-fy/r
    conformal = -g[..., :, None]*np.eye(3)*fv[..., None, None]
    # q=0 on the reflection slice, so B'=0 but nabla_t B' is nonzero.
    db = np.zeros(r.shape+(3, 3, 3))
    db[..., 0, :, :] = -g[..., :, None]*np.eye(3)*(2*np.pi*tv)[..., None, None]

    def p(tensor):
        return sum(inv[..., 0]*inv[..., i]*inv[..., j]*(
            tensor[..., i, j]*db[..., j, 0, i]
            - tensor[..., i, j]*db[..., 0, i, j]/2
            - tensor[..., 0, i]*db[..., i, j, j]/2
            - tensor[..., i, i]*db[..., j, 0, j]/2
            + tensor[..., i, i]*db[..., 0, j, j]/2)
            for i in range(3) for j in range(3))

    factor = 4.5*r/(16*np.pi)
    transformed = factor*p(conformal)
    cross = factor*p(hf)
    source_zeta = -4.5*r*hf[..., 0, 0]*tv/(16*a*a)
    source_v = 4.5*r*((tr-r/a*tv)*fr+ty*fy/(a*r*r))/16
    return dict(transformed=transformed, cross=cross,
        source_zeta=source_zeta, source_v=source_v,
        chi2_y=-4.5*r*tv*fr/16, chi2_r=4.5*tv*fy/(16*a*r),
        cross_source_relative_error=np.abs(cross+source_zeta)/np.maximum(np.abs(cross), 1e-30))


def integrated(order, ns=64, nphi=128):
    rn, rw = surface.quadrature(order, surface.SHELL[0])
    yn, yw = surface.quadrature(order, surface.SHELL[1])
    integrals = dict(bare=0., transformed=0., source_zeta=0., source_v=0.)
    faces = {name: dict(inner=0., outer=0., lower_y=0., upper_y=0.) for name in ('chi1', 'chi2')}
    max_cross = 0.
    for r, weight in zip(rn, rw):
        row = local(r, yn, ns, nphi)
        old = surface.field_and_current(r, yn, ns, nphi)
        integrals['bare'] += weight*np.dot(yw, old['density'])
        for key in ('transformed', 'source_zeta', 'source_v'):
            integrals[key] += weight*np.dot(yw, row[key])
        max_cross = max(max_cross, float(np.max(row['cross_source_relative_error'])))
        old_edge = surface.field_and_current(r, np.array(surface.SHELL[1]), ns, nphi)
        new_edge = local(r, np.array(surface.SHELL[1]), ns, nphi)
        for name, value in (('chi1', old_edge['chi_r']), ('chi2', new_edge['chi2_r'])):
            faces[name]['lower_y'] += weight*value[0]
            faces[name]['upper_y'] -= weight*value[1]
    for side, label in enumerate(('inner', 'outer')):
        r = surface.SHELL[0][side]
        faces['chi1'][label] = (2*side-1)*np.dot(yw, surface.field_and_current(r, yn, ns, nphi)['chi_y'])
        faces['chi2'][label] = (2*side-1)*np.dot(yw, local(r, yn, ns, nphi)['chi2_y'])
    boundaries = {key: sum(value.values()) for key, value in faces.items()}
    lhs = integrals['transformed']-integrals['bare']
    rhs = -boundaries['chi1']+boundaries['chi2']-integrals['source_zeta']+integrals['source_v']
    scale = max(abs(lhs), abs(rhs), 1e-30)
    return dict(order=order, source=[ns, nphi], volumes={k: float(v) for k, v in integrals.items()},
        faces={k: {face: float(v) for face, v in values.items()} for k, values in faces.items()},
        boundaries={k: float(v) for k, v in boundaries.items()}, lhs=float(lhs), rhs=float(rhs),
        relative_error=float(abs(lhs-rhs)/scale),
        cross_source_relative_error=max_cross,
        omitted_second_charge_relative_error=float(abs(lhs-rhs+boundaries['chi2'])/scale),
        omitted_stress_relative_error=float(abs(lhs-rhs-integrals['source_zeta']+integrals['source_v'])/scale))


def make_report():
    rows = [integrated(n) for n in (16, 24, 36)]
    source = integrated(36, 40, 80)
    last = rows[-1]
    changes = {key: abs(source['volumes'][key]/value-1) for key, value in last['volumes'].items()}
    changes.update({key: abs(source['boundaries'][key]/value-1) for key, value in last['boundaries'].items()})
    refinement = abs(rows[-2]['lhs']/last['lhs']-1)
    gates = dict(full_gauge_balance=last['relative_error'] < 1e-6,
        cross_source=max(row['cross_source_relative_error'] for row in rows) < 1e-10,
        quadrature_refinement=refinement < 1e-6,
        source_refinement=max(changes.values()) < 1e-6,
        second_charge_nonzero=abs(last['boundaries']['chi2']) > 1e-12,
        second_charge_required=last['omitted_second_charge_relative_error'] > 1e-6,
        stress_required=last['omitted_stress_relative_error'] > 1e-6)
    paths = ['docs/holographic_bulk_gauge_surface_balance_protocol_20261004.md',
        'scripts/holographic_bulk_gauge_surface_balance.py',
        'tests/test_holographic_bulk_gauge_surface_balance.py',
        'scripts/holographic_bulk_surface.py', 'scripts/holographic_bulk_metric.py',
        'scripts/holographic_bulk_ward.py',
        'data/derived/holographic-bulk-gauge-source-v1/report.json']
    return dict(schema='holographic-bulk-gauge-surface-balance-v1',
        provenance={p: sha(ROOT/p) for p in paths}, shell=surface.SHELL,
        checks=rows, source_control=source, source_refinement=changes,
        quadrature_relative_change=refinement, gates=gates, all_gates_pass=all(gates.values()),
        normalization='All volume and charge quantities divided by G; k=-3G/sqrt2',
        scope=dict(actual_finite_slice_transformation=True, all_four_faces=True,
                   full_causal_contour=False, matter_state_transformation=False,
                   physical_selected_diagram=False, full_order_G=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    restored = json.loads(json.dumps(report))
    verify(restored, restored)
    if args.verify:
        verify(json.loads(OUT.read_text()), restored)
        print('Full actual-source gauge-balance replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(restored, stream, indent=2, sort_keys=True)
            stream.write('\n')
        print(OUT)
    print(json.dumps(restored['gates'], indent=2))
    if not restored['all_gates_pass']:
        raise SystemExit('Finite gauge-balance gate failed; report retained')


if __name__ == '__main__':
    main()
