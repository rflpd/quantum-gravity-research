#!/usr/bin/env python3
"""Nonzero-momentum fixed-source transverse boundary response."""

import argparse
import json
import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.linalg import expm

import holographic_bulk_nonuniform_trace as graph
import holographic_bulk_nonuniform_uv as uv
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-transverse-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_transverse_protocol_20261013.md'


def kernels(ky, ell, p, wall, order):
    if p <= 0:
        raise ValueError('This nonzero-momentum protocol requires p > 0')
    nodes, weights = np.polynomial.legendre.leggauss(order)
    edges = sorted(set([0., ell*p/2, ell*p, 4., 10.]))
    u = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b-a)*weights/(2*np.pi*ell) for a, b in zip(edges[:-1], edges[1:])])
    k = u/ell
    alpha = 1+wall*wall*p*p/2
    metric_x = 1-alpha
    ep = graph.divided(u*u, (u+ell*p)**2, ell)
    em = graph.divided(u*u, (u-ell*p)**2, ell)
    cp = 2*metric_x*k*(k+p)+(metric_x+1)*p*p/2
    cm = 2*metric_x*k*(k-p)+(metric_x+1)*p*p/2
    heat_a = (cp*ep+cm*em)/2
    heat_b = ep+em
    gaussian = np.exp(-u*u/2)
    paired = np.exp(-u*u-ell*ell*p*p/4)
    result = np.empty((5, len(ky)))
    for start in range(0, len(ky), 512):
        end = min(start+512, len(ky))
        y = ky[start:end][None, :]
        radius = np.sqrt(k[:, None]**2+y*y)
        rp = np.sqrt((k[:, None]+p/2)**2+y*y)
        rm = np.sqrt((k[:, None]-p/2)**2+y*y)
        shape = np.maximum(rp*rm-(k[:, None]**2-p*p/4+y*y), 0.)
        result[0, start:end] = np.sum((w*2*gaussian*heat_a)[:, None]*radius, axis=0)
        result[1, start:end] = np.sum((w*2*gaussian*heat_b/ell**2)[:, None]*radius, axis=0)
        result[2, start:end] = np.sum((w*paired)[:, None]*(-.5*(rp+rm)), axis=0)
        result[3, start:end] = np.sum((w*paired)[:, None]*(-wall*shape), axis=0)
        result[4, start:end] = np.sum((w*paired)[:, None]*(2*alpha*k[:, None]**2/(rp+rm)), axis=0)
    return result


def table(ell, centers, p=1., wall=.04, length=64., n=32768, order=144):
    if n % 2:
        raise ValueError('Even FFT grid required')
    spacing = length/n
    y = (np.arange(n)-n//2)*spacing
    heat = np.exp(-y*y/(2*ell*ell))/(np.sqrt(2*np.pi)*ell)
    ky = 2*np.pi*rfftfreq(n, d=spacing)
    weights = np.full(len(ky), 2*spacing/n)
    weights[0] *= .5
    weights[-1] *= .5
    kernel = kernels(ky, ell, p, wall, order)
    s = graph.source.transverse(ky, ell)[0]
    rows = []
    for distance in centers:
        q = heat*graph.source.cap_filter(y-distance)
        f = rfft(q)
        dot = rfft((1-y*y/ell**2)*q)
        power = abs(f)**2
        cross = np.real(f.conj()*dot)
        values = [np.dot(weights, power*kernel[0]+cross*kernel[1])]
        values.extend(np.dot(weights*power, kernel[i]) for i in (2, 3, 4))
        values.append(np.dot(weights*power, s))
        rows.append(values)
    return np.asarray(rows)


def mode_matrix(m, coefficients):
    k = np.arange(-m, m+1)
    difference = k[:, None]-k[None, :]
    return sum(value*(difference == mode) for mode, value in coefficients.items())


def tangential_control(m):
    ell = .7
    k = np.arange(-m, m+1)
    q = k[:, None]-k[None, :]
    t = np.where(abs(q) == 1, -(k[:, None]+k[None, :])*q/4, 0.)
    identity = np.eye(len(k))
    generator = np.kron(t, identity)
    j = (np.eye(len(k)**2)+np.kron(mode_matrix(m, {-1:.1, 1:.1}), identity)
         +np.kron(identity, mode_matrix(m, {-2:.075, 2:.075})))
    chi = np.kron(identity, mode_matrix(m, {0:.75, -1:.1, 1:.1}))
    radius = np.sqrt(k[:, None]**2+k[None, :]**2).ravel()
    heat = np.diag(np.exp(-ell*ell*radius*radius/2))
    dn = np.diag(radius)
    comm = lambda a, b: a@b-b@a
    s = chi@heat@j@heat@chi
    ds = chi@(comm(generator, heat)@j@heat+heat@j@comm(generator, heat))@chi
    derivative = float(np.trace(ds@dn+s@comm(generator, dn)))
    ward = float(-np.trace(chi@heat@comm(generator, j)@heat@chi@dn))
    continuum_j = np.kron(mode_matrix(m, {0:.1, -2:-.05, 2:-.05}), identity)
    continuum = float(-np.trace(chi@heat@continuum_j@heat@chi@dn))
    base = float(np.trace(s@dn))
    differences = []
    for step in (.001, .0005):
        values = []
        for sign in (-1, 1):
            unitary = np.kron(expm(sign*step*t), identity)
            hs, ds = unitary@heat@unitary.T, unitary@dn@unitary.T
            values.append(float(np.trace(chi@hs@j@hs@chi@ds)))
        fd = (values[1]-values[0])/(2*step)
        differences.append(dict(step=step, derivative=fd, error=abs(fd-derivative)/max(1., abs(base))))
    return dict(m=m, derivative=derivative, ward=ward, continuum=continuum,
        ward_error=abs(ward-derivative)/max(1., abs(base)),
        continuum_error=abs(continuum-derivative)/max(1., abs(base)), differences=differences)


def divergence(ell, p, wall=.04):
    a = 1+wall*wall*p*p/2
    return uv.divergence(ell, p, wall)-a/(8*np.sqrt(np.pi)*ell**3)


def make_report():
    old = json.loads(graph.OUT.read_text())
    centers = graph.source.distances(513)
    rows, profiles = [], []
    wall, p = .04, 1.
    alpha = 1+wall*wall*p*p/2
    for previous in old['rows']:
        ell = previous['ell']
        values = table(ell, centers)
        fine = graph.integrate(centers, values)
        position = graph.integrate(centers[::2], values[::2])
        source = graph.integrate(centers, values, 96, 192)
        momentum = graph.integrate(centers, table(ell, centers, order=96))
        box = graph.integrate(centers[::2], table(ell, centers[::2], length=128., n=65536))
        expected = sum(previous['fine'])-alpha*fine[4]
        normalization = max(1., sum(abs(x) for x in previous['fine']))
        jomega = previous['jomega']
        subtraction = jomega*divergence(ell, p, wall)
        response = lambda a: float(np.sqrt(2)*np.pi*(np.sum(a[:4])-subtraction))
        rows.append(dict(ell=ell, fine=fine.tolist(), position_coarse=position.tolist(),
            source_coarse=source.tolist(), momentum_coarse=momentum.tolist(), box_fine=box.tolist(),
            transport_prediction=float(expected),
            transport_error=float(abs(np.sum(fine[:4])-expected)/normalization),
            position_error=float(max(abs(position-fine))/normalization),
            source_error=float(max(abs(source-fine))/normalization),
            momentum_error=float(max(abs(momentum-fine))/normalization),
            subtracted=response(fine), box_change=response(box)-response(position),
            plane_limit=float(np.sqrt(2)*np.pi*jomega*uv.finite_limit(p, wall))))
    for p in (.5, 1., 2.):
        direct = table(.16, [.3], p=p)[0]
        old_profile = graph.table(.16, [.3], p=p)[0]
        expected = sum(old_profile)-(1+wall*wall*p*p/2)*direct[4]
        profiles.append(dict(p=p, direct=direct.tolist(), expected=float(expected),
            error=float(abs(sum(direct[:4])-expected)/max(1., sum(abs(old_profile))))))
    controls = [tangential_control(m) for m in (5, 8)]
    gates = {name: max(r[key] for r in rows) < 1e-5 for name, key in (
        ('actual_transport', 'transport_error'), ('source_quadrature', 'source_error'),
        ('source_positions', 'position_error'), ('transverse_quadrature', 'momentum_error'))}
    gates.update(nonzero_profiles=max(r['error'] for r in profiles) < 1e-5,
        finite_tangential=max(c['differences'][1]['error'] for c in controls) < 1e-5,
        matrix_ward=max(c['ward_error'] for c in controls) < 1e-10,
        continuum_source_force=controls[-1]['continuum_error'] < 1e-7)
    paths = [PROTOCOL, 'scripts/holographic_bulk_transverse.py',
        'tests/test_holographic_bulk_transverse.py', 'scripts/holographic_bulk_nonuniform_trace.py',
        'scripts/holographic_bulk_nonuniform_uv.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_cap_wall.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py', str(graph.OUT.relative_to(ROOT)),
        'data/derived/holographic-bulk-nonuniform-uv-v1/report.json',
        'data/derived/holographic-bulk-radial-shape-v1/report.json']
    return dict(rows=rows, profiles=profiles, controls=controls, gates=gates,
        all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        scope='Fixed-source nonzero-p transverse mixed response in the induced-wall prescription; one Ward channel, not full physical metric selection or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full nonzero-momentum transverse replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
