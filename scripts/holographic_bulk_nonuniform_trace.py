#!/usr/bin/env python3
"""Actual cap-source heat and physical DN response to cos(p*x)."""

import argparse
import json
import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.interpolate import PchipInterpolator

import holographic_bulk_cap_source as source
from holographic_bulk_cap_wall import filter_derivative
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-nonuniform-trace-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_nonuniform_trace_protocol_20261012.md'


def divided(u, v, ell):
    difference = abs(u-v)
    ratio = np.divide(-np.expm1(-difference/2), difference,
                      out=np.full(np.broadcast(u, v).shape, .5), where=difference > 0)
    return ell**2*np.exp(-np.minimum(u, v)/2)*ratio


def transverse(ky, ell, p, wall, order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    edges = sorted(set([0., ell*p/2, ell*p, 4., 10.]))
    u = np.concatenate([(left+right)/2+(right-left)*nodes/2 for left, right in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(right-left)*weights/(2*np.pi*ell) for left, right in zip(edges[:-1], edges[1:])])
    k = u/ell
    plus, minus = (u+ell*p)**2, (u-ell*p)**2
    ep, em = divided(u*u, plus, ell), divided(u*u, minus, ell)
    a = ((u*u+plus)*ep+(u*u+minus)*em)/(2*ell*ell)
    b = ep+em
    gaussian = np.exp(-u*u/2)
    pair_gaussian = np.exp(-u*u-ell*ell*p*p/4)
    result = np.empty((4, len(ky)))
    for start in range(0, len(ky), 512):
        end = min(start+512, len(ky))
        y = ky[start:end][None, :]
        radius = np.sqrt(k[:, None]**2+y*y)
        rp = np.sqrt((k[:, None]+p/2)**2+y*y)
        rm = np.sqrt((k[:, None]-p/2)**2+y*y)
        shape = np.maximum(rp*rm-(k[:, None]**2-p*p/4+y*y), 0.)
        result[0, start:end] = np.sum((w*2*gaussian*a)[:, None]*radius, axis=0)
        result[1, start:end] = np.sum((w*2*gaussian*b/ell**2)[:, None]*radius, axis=0)
        result[2, start:end] = np.sum((w*pair_gaussian)[:, None]*(-.5*(rp+rm)), axis=0)
        result[3, start:end] = np.sum((w*pair_gaussian)[:, None]*(-wall*shape), axis=0)
    return result


def table(ell, centers, p=1., wall=.04, length=64., n=32768, order=144):
    spacing = length/n
    y = (np.arange(n)-n//2)*spacing
    h = np.exp(-y*y/(2*ell*ell))/(np.sqrt(2*np.pi)*ell)
    kernels = transverse(2*np.pi*rfftfreq(n, d=spacing), ell, p, wall, order)
    weights = np.full(n//2+1, 2*spacing/n)
    weights[0] *= .5
    weights[-1] *= .5
    rows = []
    for distance in centers:
        q = h*source.cap_filter(y-distance)
        transform = rfft(q)
        dot = rfft((1-y*y/(ell*ell))*q)
        power = abs(transform)**2
        cross = np.real(np.conj(transform)*dot)
        heat = np.dot(weights, power*kernels[0]+cross*kernels[1])
        rows.append([heat, np.dot(weights*power, kernels[2]), np.dot(weights*power, kernels[3])])
    return np.asarray(rows)


def integrate(centers, values, ns=128, nphi=256, p=1.):
    bx, eta, weights = source.prepared.source_grid(ns, nphi)
    sampled = PchipInterpolator(centers, values, axis=0, extrapolate=False)(abs(eta))
    result = 2*np.einsum('n,nj->j', weights*np.cos(p*bx), sampled)
    if not np.all(np.isfinite(result)):
        raise ValueError('Invalid source interpolation')
    return result


def realspace_control():
    length, n, ell, distance, wall = 4*np.pi, 4096, .16, .3, .04
    spacing = length/n
    coordinate = (np.arange(n)-n//2)*spacing
    x, y = coordinate[:, None], coordinate[None, :]
    h = np.exp(-(x*x+y*y)/(2*ell*ell))/(2*np.pi*ell*ell)
    chi = source.cap_filter(y-distance)
    f = h*chi
    fx = -x*f/ell**2
    fy = h*(filter_derivative(y-distance)-y*chi/ell**2)
    modes = 2*np.pi*np.fft.fftfreq(n, d=spacing)
    radius = np.sqrt(modes[:, None]**2+modes[None, :]**2)
    df = np.fft.ifft2(radius*np.fft.fft2(f)).real
    omega = np.cos(x)
    return np.array([-np.sum(omega*f*df)*spacing**2,
                     -wall*np.sum(omega*(df*df-fx*fx-fy*fy))*spacing**2])


def make_report():
    centers = source.distances(513)
    rows = []
    for ell in (.16, .08, .04):
        values = table(ell, centers)
        fine = integrate(centers, values)
        source_low = integrate(centers, values, 96, 192)
        position_low = integrate(centers[::2], values[::2])
        momentum_low = integrate(centers, table(ell, centers, order=96))
        domain_low = integrate(centers, table(ell, centers, length=32., n=16384))
        bx, _, weights = source.prepared.source_grid(128, 256)
        jomega = float(2*np.dot(weights, np.cos(bx)))
        identity = jomega/(4*np.sqrt(np.pi)*ell**3)
        rows.append(dict(ell=ell, fine=fine.tolist(), source_coarse=source_low.tolist(),
            position_coarse=position_low.tolist(), momentum_coarse=momentum_low.tolist(),
            domain_coarse=domain_low.tolist(), source_errors=source.relative(source_low, fine),
            position_errors=source.relative(position_low, fine), momentum_errors=source.relative(momentum_low, fine),
            domain_errors=source.relative(domain_low, fine), jomega=jomega,
            bare_response=float(np.sqrt(2)*np.pi*np.sum(fine)),
            identity_subtracted=float(np.sqrt(2)*np.pi*(np.sum(fine)-identity))))
    uniform = integrate(centers, table(.16, centers, p=0.), p=0.)
    old = json.loads((ROOT/'data/derived/holographic-bulk-cap-weyl-v1/report.json').read_text())['rows'][0]
    expected = np.array([old['v'], -old['f'], 0.])
    uniform_errors = source.relative(uniform[:2], expected[:2])
    profile = table(.16, [.3])[0, 1:]
    realspace = realspace_control()
    real_errors = source.relative(realspace, profile)
    gates = {name: max(max(r[key]) for r in rows) < threshold for name, key, threshold in (
        ('source_quadrature', 'source_errors', 1e-6), ('position_table', 'position_errors', 1e-5),
        ('transverse_quadrature', 'momentum_errors', 1e-5), ('y_domain', 'domain_errors', 5e-4))}
    gates.update(uniform_limit=max(uniform_errors) < 1e-5 and abs(uniform[2]) < 1e-10,
                 dn_realspace=max(real_errors) < 1e-2)
    gates = {key: bool(value) for key, value in gates.items()}
    paths = [PROTOCOL, 'scripts/holographic_bulk_nonuniform_trace.py',
        'tests/test_holographic_bulk_nonuniform_trace.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_cap_wall.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py', 'data/derived/holographic-bulk-cap-weyl-v1/report.json',
        'data/derived/holographic-bulk-physical-dn-v1/report.json']
    return dict(rows=rows, uniform=uniform.tolist(), uniform_expected=expected.tolist(),
        uniform_errors=uniform_errors, profile=profile.tolist(), realspace=realspace.tolist(),
        realspace_errors=real_errors, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Actual-source physical nonuniform finite-part trace with both heat legs; contact transport and nonuniform renormalization not completed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full physical nonuniform trace replay matches')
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
