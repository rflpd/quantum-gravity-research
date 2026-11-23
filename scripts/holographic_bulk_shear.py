#!/usr/bin/env python3
"""Independent constant-shear response of the prepared cap trace."""

import argparse
import json
import numpy as np
from scipy.fft import rfft, rfftfreq

import holographic_bulk_cap_source as source
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-shear-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_shear_protocol_20261013.md'


def profile(ell, length, n, distance, shear=0., filtered=True):
    if n % 2 or n < 4:
        raise ValueError('Even Fourier grid required')
    dx = length/n
    u = (np.arange(n)-n//2)*dx
    width = ell*np.exp(shear)
    q = np.exp(-u*u/(2*width*width))/(np.sqrt(2*np.pi)*width)
    if filtered:
        q *= source.cap_filter(u-distance)
    qhat = rfft(q)
    qdot = rfft((u*u/(width*width)-1)*q)
    k = 2*np.pi*rfftfreq(n, d=dx)
    s, y = source.transverse(np.exp(shear)*k, ell)
    weights = np.full(len(k), 2*dx/n)
    weights[0] *= .5
    weights[-1] *= .5
    power = abs(qhat)**2
    prefactor = np.exp(shear)
    value = prefactor*np.dot(weights, s*power)
    operator = prefactor*np.dot(weights, (s+y)*power)
    heat_y = prefactor*np.dot(weights, 2*s*np.real(qhat.conj()*qdot))
    return np.array([value, operator, heat_y, operator+heat_y])


def table(ell, length, n, centers):
    return np.array([profile(ell, length, n, b) for b in centers])


def integrated(centers, values, ns=128, nphi=256):
    # Interpolate only independent columns, then impose the linear sum.
    result = source.integrated(centers, values[:, :3], ns, nphi)
    return np.r_[result, result[1]+result[2]]


def make_report():
    centers = source.distances(513)
    rows, controls = [], []
    for ell in (.16, .08, .04):
        values = table(ell, 64., 32768, centers)
        fine = integrated(centers, values)
        position = integrated(centers[::2], values[::2])
        low_source = integrated(centers, values, 96, 192)
        spacing = integrated(centers[::2], table(ell, 64., 65536, centers[::2]))
        box = integrated(centers[::2], table(ell, 128., 65536, centers[::2]))
        rows.append(dict(ell=ell, fine=fine.tolist(), position=position.tolist(),
            source_coarse=low_source.tolist(), spacing_fine=spacing.tolist(),
            box_fine=box.tolist(),
            position_error=float(max(abs(position-fine))/max(1., fine[0])),
            source_error=float(max(abs(low_source-fine))/max(1., fine[0])),
            spacing_error=float(max(abs(spacing-position))/max(1., fine[0])),
            response=float(np.sqrt(2)*np.pi*fine[3]),
            response_box_change=float(np.sqrt(2)*np.pi*(box[3]-position[3])),
            unfiltered=[profile(ell, size, int(size*512), 0., filtered=False).tolist()
                        for size in (64., 128.)]))
        for b in (source.GAP, .3, .7):
            base = profile(ell, 64., 32768, b)
            differences = []
            for step in (.001, .0005):
                fd = (profile(ell, 64., 32768, b, step)[0]
                      -profile(ell, 64., 32768, b, -step)[0])/(2*step)
                differences.append(dict(step=step, derivative=float(fd),
                    error=float(abs(fd-base[3])/max(1., base[0]))))
            controls.append(dict(ell=ell, distance=float(b), analytic=float(base[3]),
                                 differences=differences))
    gates = dict(
        finite_shear_derivative=all(c['differences'][1]['error'] < 1e-5
            and c['differences'][1]['error'] <= c['differences'][0]['error']+1e-10
            for c in controls),
        source_quadrature=max(r['source_error'] for r in rows) < 1e-5,
        position_table=max(r['position_error'] for r in rows) < 1e-5,
        profile_spacing=max(r['spacing_error'] for r in rows) < 1e-5)
    paths = [PROTOCOL, 'scripts/holographic_bulk_shear.py',
        'tests/test_holographic_bulk_shear.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(rows=rows, controls=controls, gates=gates,
        all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        scope='Constant shear at fixed coordinate source/filter; not finite-momentum Ward completion or physical graviton selection.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full constant-shear replay matches')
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
