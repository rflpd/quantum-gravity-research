#!/usr/bin/env python3
"""Cap-filtered canonical wall stress and nonradial moment checks."""

import argparse
import json
import numpy as np

from holographic_bulk_heat_preparation import GAP, cap_filter
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-wall-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_cap_wall_protocol_20261012.md'


def filter_derivative(y):
    t = (-np.asarray(y)-GAP/2)/(GAP/2)
    inside = (t > 0) & (t < 1)
    safe = np.where(inside, t, .5)
    chi = cap_filter(y)
    return np.where(inside, -2/GAP*chi*(1-chi)
                    * (safe**-2+(1-safe)**-2), 0.)


def spectral_moments(a0, a1, tensor, wall):
    normal = -np.sqrt(2)*np.pi*(a0/wall-a1)
    moment = np.sqrt(2)*2*np.pi*wall*(
        np.eye(2)*(a0/(4*wall)-a1/2)+tensor/2)
    return normal, moment


def profile_check(length, n, filtered=True, wall=.04, ell=.16, by=-.3):
    spacing = length/n
    coordinate = (np.arange(n)-n//2)*spacing
    x, y = coordinate[:, None], coordinate[None, :]
    gaussian = np.exp(-(x*x+(y-by)**2)/(2*ell*ell))/(2*np.pi*ell*ell)
    chi = cap_filter(y) if filtered else np.ones_like(y)
    derivative = filter_derivative(y) if filtered else np.zeros_like(y)
    f = gaussian*chi
    gradients = [-x*f/ell**2, gaussian*(derivative-(y-by)*chi/ell**2)]
    modes = 2*np.pi*np.fft.fftfreq(n, d=spacing)
    kx, ky = modes[:, None], modes[None, :]
    radius = np.sqrt(kx*kx+ky*ky)
    transform = np.fft.fft2(f)
    df = np.fft.ifft2(radius*transform).real
    power = abs(transform)**2*spacing**2/n**2
    a0 = float(np.sum(f*f)*spacing**2)
    a1 = float(np.sum(radius*power))
    inverse_radius = np.divide(1., radius, out=np.zeros_like(radius), where=radius > 0)
    tensor = np.array([[np.sum(ki*kj*inverse_radius*power)
                        for kj in (kx, ky)] for ki in (kx, ky)])
    expected_normal, expected_moment = spectral_moments(a0, a1, tensor, wall)
    c2 = 2*np.pi*wall
    v = f/(2*wall)-df
    normal = -c2/np.sqrt(2)*(v*v-sum(g*g for g in gradients)+.75*f*f/wall**2)
    flux = [-np.sqrt(2)*c2*v*g for g in gradients]
    direct_normal = float(np.sum(normal)*spacing**2)
    direct_moment = np.array([[np.sum(u*component)*spacing**2
                               for component in flux] for u in (x, y)])
    total_flux = np.array([np.sum(component)*spacing**2 for component in flux])
    absolute_flux = sum(np.sum(abs(component))*spacing**2 for component in flux)
    dgrad = [np.fft.ifft2(1j*mode*radius*transform).real for mode in (kx, ky)]
    curl = np.sqrt(2)*c2*(dgrad[0]*gradients[1]-dgrad[1]*gradients[0])
    return dict(length=length, n=n, filtered=filtered, wall=wall, ell=ell, by=by,
        a0=a0, a1=a1, tensor=tensor.tolist(), normal=direct_normal,
        moment=direct_moment.tolist(), expected_normal=float(expected_normal),
        expected_moment=expected_moment.tolist(), total_flux=total_flux.tolist(),
        normal_error=float(abs(direct_normal/expected_normal-1)),
        moment_error=float(np.linalg.norm(direct_moment-expected_moment)/np.linalg.norm(expected_moment)),
        flux_error=float(np.linalg.norm(total_flux)/absolute_flux),
        compatibility_error=float(abs(np.trace(direct_moment)/(-wall*direct_normal)-1)),
        anisotropy=float(abs(tensor[0, 0]-tensor[1, 1])/np.trace(tensor)),
        curl_fraction=float(ell*np.sqrt(np.sum(curl*curl)/sum(np.sum(v*v) for v in flux))))


def moment_vector(row):
    return np.array([row['expected_normal'], row['expected_moment'][0][0],
                     row['expected_moment'][1][1]])


def make_report():
    rows = [profile_check(length, n) for length, n in ((2., 512), (4., 1024), (8., 2048), (4., 512))]
    fine = rows[2]
    domain = float(np.linalg.norm(moment_vector(rows[1])-moment_vector(fine))/np.linalg.norm(moment_vector(fine)))
    resolution = float(np.linalg.norm(moment_vector(rows[3])-moment_vector(rows[1]))/np.linalg.norm(moment_vector(rows[1])))
    gates = dict(normal_moment=fine['normal_error'] < 1e-6,
        flux_moment=fine['moment_error'] < 1e-3, zero_flux=fine['flux_error'] < 1e-8,
        constraint_compatibility=fine['compatibility_error'] < 1e-3,
        domain_refinement=domain < 1e-3, resolution_refinement=resolution < 1e-4,
        nonradial_detected=fine['anisotropy'] > 1e-4 and fine['curl_fraction'] > 1e-3)
    paths = [PROTOCOL, 'scripts/holographic_bulk_cap_wall.py',
        'tests/test_holographic_bulk_cap_wall.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py']
    return dict(rows=rows, domain_refinement=domain, resolution_refinement=resolution,
        gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Single cap-filtered profile and necessary wall moment compatibility, not actual-source integration, quantum boundary variation, global physical metric or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full cap-wall replay matches')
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
