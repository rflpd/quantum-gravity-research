#!/usr/bin/env python3
"""Rectangular finite-window diagnostics of the original opposite-cap mean.

Derived from holographic_bulk_mean_window.py; frozen v1 evidence is read only.
Production requires docs/holographic_bulk_mean_rectangular_protocol_20261024.md.
Example stages (each output directory must be new)::

    build --length 32 --hy 0.03125 --tag rect-v2
    build --length 48 --hy 0.03125 --tag rect-v2
    preflight --hy 0.03125 --tag rect-v2
    integrate --hy 0.03125 --tag rect-v2

Outputs live under data/derived/holographic-bulk-mean-rectangular-{stage}-{tag},
with pack stages named pack-L32 and pack-L48. No production runs on import.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import re
import time

# Default to one numerical thread; the separate build may explicitly use 16.
# Preflight/integration callers set these to 1, inherited by spawned workers.
# Every FFT also explicitly uses workers=1.
THREAD_VARS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')
for _name in THREAD_VARS:
    os.environ.setdefault(_name, '1')

import numpy as np
from scipy.fft import fft2, ifft2, fftfreq, fftshift, ifftshift
from scipy.special import expit

from holographic_bulk_metric import source_grid
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_json_records import write


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data/derived'
PROTOCOL = 'docs/holographic_bulk_mean_rectangular_protocol_20261024.md'
FROZEN_PREFLIGHT = 'data/derived/holographic-bulk-mean-preflight-v1/report.json'
RESOLUTION_REPORT = 'data/derived/holographic-bulk-mean-resolution-v1/report.json'
TRANSITION_REPORT = 'data/derived/holographic-bulk-mean-transition-v1/report.json'
TRANSITION_PROTOCOL = 'docs/holographic_bulk_mean_transition_protocol_20261024.md'
SOURCE_MODES = 'data/derived/holographic-bulk-source-modes-v1/modes-8.npz'
HX = 1 / 16
R = 6.
KAPPA = 8 * math.pi
BLOCK = 8
LENGTHS = (32, 48)
BOUNDARY_LENGTHS = (32, 48, 64)
RADIAL_ORDERS = (8, 12)
Z_PANELS = (0., .04, .1, .2, .4, .8, 1.6, 3.2, 4.)
POINTS = ((.06, .125, -.375), (.6, .1875, -.375), (.015, 0., -.1875))
REFERENCE_Y_ORDERS = (16, 16, 24)
REPLAY_POINTS = ((0, 0), (1, 0), (0, 1), (2, 2))
POINT_LIMIT = 5e-3
REFINED_POINT_LIMIT = 1e-3
PACK = None


def sha(path):
    """Hash large Fourier packs without reading the entire file into memory."""
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def inputs():
    # The protocol is deliberately required here, not at import/compile time.
    if not (ROOT / PROTOCOL).is_file():
        raise FileNotFoundError(f'Production requires {ROOT / PROTOCOL}')
    from holographic_bulk_source_modes import inputs as prior
    result = prior()
    names = (
        'scripts/holographic_bulk_mean_rectangular.py', PROTOCOL,
        'scripts/holographic_bulk_mean_window.py',
        'docs/holographic_bulk_mean_window_protocol_20261024.md',
        'scripts/holographic_bulk_radial_source_contraction.py',
        'scripts/holographic_bulk_radial_symmetric.py',
        'docs/holographic_bulk_radial_hilbert_review_20261024.md',
        'docs/holographic_bulk_radial_boundary_review_20261024.md',
        SOURCE_MODES, FROZEN_PREFLIGHT, RESOLUTION_REPORT,
        TRANSITION_PROTOCOL, TRANSITION_REPORT,
    )
    result.update({name: sha(ROOT / name) for name in names})
    return result


def unchanged(snapshot):
    return all((ROOT / name).is_file() and sha(ROOT / name) == digest
               for name, digest in snapshot.items())


def frozen_failure():
    """Retain the failed initial control as evidence, never as a new pass."""
    report = json.loads((ROOT / FROZEN_PREFLIGHT).read_text())
    return {'path': FROZEN_PREFLIGHT, 'sha256': sha(ROOT / FROZEN_PREFLIGHT),
            'all_pass': report['all_pass'], 'gates': report['gates'],
            'rows': report['rows'], 'overwritten': False}


def relative(a, b):
    return float(np.linalg.norm(np.asarray(a) - b)
                 / max(np.linalg.norm(a), np.linalg.norm(b), 1e-20))


def integer_steps(distance, mesh):
    if not math.isfinite(mesh) or mesh <= 0:
        raise ValueError('Mesh must be finite and positive')
    ratio = distance / mesh
    if not math.isfinite(ratio) or not math.isclose(
            ratio, round(ratio), rel_tol=0., abs_tol=1e-9):
        raise ValueError(f'{distance} is not an integer multiple of mesh {mesh}')
    return round(ratio)


def grid_shape(length, hx, hy):
    nx, ny = integer_steps(length, hx), integer_steps(length, hy)
    if length <= 2 * R or nx % 2 or ny % 2:
        raise ValueError('Require an even grid on each axis and length > 12')
    return nx, ny


def configuration(hy, tag):
    if not isinstance(tag, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', tag):
        raise ValueError('Tag must be 1-80 letters, digits, underscores or hyphens')
    hy = float(hy)
    for length in BOUNDARY_LENGTHS:
        grid_shape(length, HX, hy)
    integer_steps(R, HX)
    integer_steps(R, hy)
    for x, y in tuple((p[1], p[2]) for p in POINTS) + REPLAY_POINTS:
        integer_steps(x, HX)
        integer_steps(y, hy)
    return {'label': tag, 'hx': HX, 'hy': hy}


def output_path(stage, tag, length=None):
    if not isinstance(tag, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', tag):
        raise ValueError('Invalid output tag')
    if stage == 'pack' and length in LENGTHS:
        suffix = f'pack-L{length}'
    elif stage in ('preflight', 'window') and length is None:
        suffix = stage
    else:
        raise ValueError('Invalid output stage or scalar length')
    return BASE / f'holographic-bulk-mean-rectangular-{suffix}-{tag}'


def crop_geometry(nx, ny, hx, hy):
    half_x, half_y = integer_steps(R, hx), integer_steps(R, hy)
    crop_x = slice(nx // 2 - half_x, nx // 2 + half_x + 1)
    crop_y = slice(ny // 2 - half_y, ny // 2 + half_y + 1)
    if crop_x.start < 0 or crop_y.start < 0 or crop_x.stop > nx or crop_y.stop > ny:
        raise ValueError('Closed spatial window does not fit in this grid')
    coords_x = np.arange(-half_x, half_x + 1) * hx
    coords_y = np.arange(-half_y, half_y + 1) * hy
    return crop_x, crop_y, coords_x, coords_y


def sample_index(x, y, hx, hy):
    if abs(x) > R or abs(y) > R:
        raise ValueError('Sample is outside the spatial crop')
    return integer_steps(R, hx) + integer_steps(x, hx), integer_steps(R, hy) + integer_steps(y, hy)


def hermitian_projection(modes):
    """Drop both Nyquist lines, then project each complete rectangular mode.

    Correction norms refer to the amplitudes AFTER the explicit Nyquist drop.
    Returning squared norms permits a true global norm over independent blocks.
    """
    _, nx, ny = modes.shape
    if nx % 2 or ny % 2:
        raise ValueError('Both Fourier dimensions must be even')
    modes[:, nx // 2, :] = 0
    modes[:, :, ny // 2] = 0
    neg_x, neg_y = (-np.arange(nx)) % nx, (-np.arange(ny)) % ny
    partner = np.conjugate(modes[:, neg_x, :][:, :, neg_y])
    projected = (modes + partner) / 2
    norm2 = lambda a: np.sum(np.abs(a)**2, axis=(-2, -1))
    stats = {'before_squared': norm2(modes), 'after_squared': norm2(projected),
             'correction_squared': norm2(projected - modes),
             'conjugacy_before_squared': norm2(modes - partner)}
    partner = np.conjugate(projected[:, neg_x, :][:, :, neg_y])
    stats['conjugacy_after_squared'] = norm2(projected - partner)
    stats['exact'] = bool(np.array_equal(projected, partner))
    return projected, stats


def build(length, hy, tag):
    start = time.monotonic()
    config = configuration(hy, tag)
    if length not in LENGTHS:
        raise ValueError('Scalar length must be 32 or 48')
    before = inputs()
    out = output_path('pack', tag, length)
    out.mkdir(parents=True, exist_ok=False)
    nx, ny = grid_shape(length, config['hx'], config['hy'])
    freq_x = 2 * np.pi * fftfreq(nx, d=config['hx'])
    freq_y = 2 * np.pi * fftfreq(ny, d=config['hy'])
    bx, by, j = source_grid(8, 16)
    with np.load(ROOT / SOURCE_MODES, allow_pickle=False) as saved:
        coeff = saved['coefficients']
    if coeff.shape != (len(j), len(j)) or not np.isfinite(coeff).all():
        raise ValueError('Require complete finite source8 coefficients, without truncation')
    cx = np.exp(-.5 * .16**2 * freq_x**2 - 1j * bx[:, None] * freq_x)
    fy = cap_transform(freq_y, by, order=64)
    destination = out / 'fourier-modes.npy'
    # Reserve the artifact exclusively before opening its memmap for writing.
    with destination.open('xb'):
        pass
    modes_file = np.lib.format.open_memmap(destination, mode='w+', dtype=np.complex128,
                                          shape=(len(j), nx, ny))
    stats = []
    for begin in range(0, len(j), BLOCK):
        end = min(begin + BLOCK, len(j))
        # Rotate the FULL product dictionary, never the x and y factors separately.
        left = (coeff[:, begin:end, None] * cx[:, None, :]).transpose(1, 2, 0)
        block = (left.reshape((end - begin) * nx, len(j)) @ fy).reshape(end - begin, nx, ny)
        block, diagnostics = hermitian_projection(block)
        if not np.isfinite(block).all():
            raise ValueError('Nonfinite source Fourier amplitudes')
        modes_file[begin:end] = block
        stats.append(diagnostics)
    modes_file.flush()
    del modes_file, block, left
    sums = {key: np.concatenate([s[key] for s in stats]) for key in stats[0] if key != 'exact'}
    denominator = np.maximum(np.maximum(np.sqrt(sums['before_squared']),
                                        np.sqrt(sums['after_squared'])), 1e-30)
    corrections = np.sqrt(sums['correction_squared']) / denominator
    global_denominator = max(math.sqrt(float(sums['before_squared'].sum())),
                             math.sqrt(float(sums['after_squared'].sum())), 1e-30)
    herm = math.sqrt(float(sums['conjugacy_after_squared'].sum())) / global_denominator
    projection = {
        'formula': '(F + conj(F[-ix mod Nx, -iy mod Ny])) / 2',
        'reference': 'Full source8 amplitudes after dropping both Nyquist lines',
        'relative_correction': math.sqrt(float(sums['correction_squared'].sum())) / global_denominator,
        'max_per_mode_relative_correction': float(corrections.max()),
        'per_mode_relative_correction': corrections.tolist(),
        'conjugacy_before': math.sqrt(float(sums['conjugacy_before_squared'].sum())) / global_denominator,
        'exact_discrete_hermitian': all(s['exact'] for s in stats),
    }
    p = np.hypot(freq_x[:, None], freq_y[None, :])
    unique, inverse = np.unique(p, return_inverse=True)
    outer = cross_kernel(.4, unique, CollarWeight(.04, .4, 36))[0]
    with (out / 'kernel.npz').open('xb') as stream:
        np.savez(stream, freq_x=freq_x, freq_y=freq_y, unique=unique,
                 inverse=inverse, outer=outer,
                 coords_x=(np.arange(nx) - nx // 2) * config['hx'],
                 coords_y=(np.arange(ny) - ny // 2) * config['hy'])
    gates = {'pack_conjugacy': herm < 1e-12,
             'hermitian_correction_small': projection['relative_correction'] < 1e-12,
             'exact_discrete_hermitian': projection['exact_discrete_hermitian'],
             'finite_kernel': bool(np.isfinite(outer).all()),
             'inputs_unchanged': unchanged(before)}
    report = {**config, 'length': length, 'grid_shape': [nx, ny], 'Nx': nx, 'Ny': ny,
              'source_order': 8, 'mode_count': len(j), 'all_modes_retained': True,
              'nyquist_lines_dropped': True, 'conjugacy_error': herm,
              'hermitian_projection': projection, 'mode_block_size': BLOCK,
              'fourier_normalization': nx * ny / length**2,
              'inputs': before, 'inputs_unchanged': gates['inputs_unchanged'],
              'gates': gates, 'all_pass': all(gates.values()),
              'frozen_v1_failure': frozen_failure(), 'seconds': time.monotonic() - start,
              'artifacts': {f.name: sha(f) for f in sorted(out.iterdir()) if f.is_file()}}
    write(out / 'report.json', report)
    print({'built': str(out), 'grid_shape': report['grid_shape'], 'hx': config['hx'],
           'hy': config['hy'], 'label': tag, 'seconds': report['seconds'],
           'conjugacy': herm, 'hermitian_projection': projection}, flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


def validate_pack_report(report, length, config):
    if any(report.get(key) != value for key, value in config.items()):
        raise ValueError('Pack label or mesh differs from requested configuration')
    shape = list(grid_shape(length, config['hx'], config['hy']))
    if report.get('length') != length or report.get('grid_shape') != shape:
        raise ValueError('Pack dimensions differ from requested physical period')
    if (report.get('all_pass') is not True or report.get('inputs_unchanged') is not True
            or report.get('source_order') != 8 or report.get('mode_count') != 128
            or report.get('all_modes_retained') is not True
            or report.get('nyquist_lines_dropped') is not True
            or not report.get('conjugacy_error', math.inf) < 1e-12
            or report.get('hermitian_projection', {}).get('exact_discrete_hermitian') is not True
            or not report.get('hermitian_projection', {}).get('relative_correction', math.inf) < 1e-12
            or report.get('gates', {}).get('hermitian_correction_small') is not True
            or not report.get('gates') or not all(v is True for v in report['gates'].values())):
        raise ValueError('Pack has missing or failed source/reality/provenance gates')


def verify_packs(config, snapshot):
    """Verify each artifact once in the parent, and bind it into the snapshot."""
    base_inputs = dict(snapshot)
    reports = {}
    for length in LENGTHS:
        path = output_path('pack', config['label'], length)
        report_path = path / 'report.json'
        digest = sha(report_path)
        report = json.loads(report_path.read_text())
        validate_pack_report(report, length, config)
        if report.get('inputs') != base_inputs or sha(report_path) != digest:
            raise ValueError(f'Pack inputs changed: {path}')
        if set(report.get('artifacts', {})) != {'fourier-modes.npy', 'kernel.npz'}:
            raise ValueError(f'Unexpected pack artifacts: {path}')
        snapshot[str(report_path.relative_to(ROOT))] = digest
        for name, expected in report['artifacts'].items():
            artifact = path / name
            if sha(artifact) != expected:
                raise ValueError(f'Pack artifact hash mismatch: {artifact}')
            snapshot[str(artifact.relative_to(ROOT))] = expected
        reports[length] = report
    return reports


def initialize(path):
    """Worker setup; parent verifies hashes before starting the worker pool."""
    global PACK
    path = Path(path)
    report = json.loads((path / 'report.json').read_text())
    config = configuration(report['hy'], report['label'])
    validate_pack_report(report, report['length'], config)
    nx, ny = report['grid_shape']
    modes = np.load(path / 'fourier-modes.npy', mmap_mode='r', allow_pickle=False)
    with np.load(path / 'kernel.npz', allow_pickle=False) as saved:
        data = {key: saved[key] for key in saved.files}
    if (modes.shape != (report['mode_count'], nx, ny)
            or modes.dtype != np.dtype(np.complex128)
            or not np.array_equal(data['freq_x'], 2 * np.pi * fftfreq(nx, d=config['hx']))
            or not np.array_equal(data['freq_y'], 2 * np.pi * fftfreq(ny, d=config['hy']))
            or data['inverse'].size != nx * ny or data['unique'].ndim != 1
            or data['outer'].shape != data['unique'].shape
            or data['inverse'].min() < 0 or data['inverse'].max() >= len(data['unique'])):
        raise ValueError('Pack arrays do not match the declared rectangular grid')
    PACK = {'report': report, 'modes': modes, **data, 'weight': CollarWeight(.04, .4, 36)}


def spatial(z):
    if PACK is None:
        raise RuntimeError('Initialize a verified rectangular pack first')
    if not math.isfinite(z) or z <= 0:
        raise ValueError('Observation requires finite z > 0')
    data = PACK
    report = data['report']
    nx, ny = report['grid_shape']
    length = report['length']
    freq_x, freq_y, unique = data['freq_x'], data['freq_y'], data['unique']
    if z > .4:
        pu = data['outer'] * np.exp(-unique * (z - .4))
        pzu = -unique * pu
    else:
        pu, pzu = cross_kernel(z, unique, data['weight'])
    P = pu[data['inverse']].reshape(nx, ny)
    Pz = pzu[data['inverse']].reshape(nx, ny) + P / (2 * z)
    crop_x, crop_y, coords_x, coords_y = crop_geometry(nx, ny, report['hx'], report['hy'])
    value = np.zeros((3, len(coords_x), len(coords_y)))
    imag = 0.
    scale = nx * ny / length**2 * math.sqrt(z)
    for begin in range(0, len(data['modes']), BLOCK):
        modes = data['modes'][begin:begin + BLOCK]

        def transform(mult):
            nonlocal imag
            raw = fftshift(ifft2(modes * mult, axes=(-2, -1), workers=1),
                           axes=(-2, -1))[:, crop_x, crop_y] * scale
            leakage = float(np.linalg.norm(raw.imag) / max(np.linalg.norm(raw.real), 1e-30))
            if not np.isfinite(raw).all() or not math.isfinite(leakage):
                raise ValueError('Nonfinite scalar field or derivative')
            imag = max(imag, leakage)
            return np.ascontiguousarray(raw.real)

        field = transform(P)
        gz = transform(Pz)
        gx = transform(P * (1j * freq_x[:, None]))
        gy = transform(P * (1j * freq_y[None, :]))
        c = -math.sqrt(2)
        common = -gz * gz + .75 * field * field / z**2
        value[0] += c * .5 * np.sum(gx * gx - gy * gy + common, axis=0)
        value[1] += c * np.sum(gx * gy, axis=0)
        value[2] += c * .5 * np.sum(gy * gy - gx * gx + common, axis=0)
    return value, imag


def preflight(hy, tag):
    start = time.monotonic()
    config = configuration(hy, tag)
    before = inputs()
    packs = verify_packs(config, before)
    out = output_path('preflight', tag)
    out.mkdir(parents=True, exist_ok=False)
    # RefinedPreparation fixes kcut=48/order12 and qcut=512; the third point
    # uses y-order24 from the independent adverse cap-transition diagnostic.
    calc, previous_order = None, None
    refs = []
    for point, reference_order in zip(POINTS, REFERENCE_Y_ORDERS):
        if reference_order != previous_order:
            calc = RefinedPreparation(source=8, order=reference_order, radial_order=36, transition=64)
            calc.weights[len(calc.weights) // 2:] = 0
            previous_order = reference_order
        tensor = calc.stress(*point)[0]
        refs.append(np.array((tensor[1, 1], tensor[1, 2], tensor[2, 2])))
    del calc
    rows = []
    for length in LENGTHS:
        initialize(output_path('pack', tag, length))
        for point, ref, reference_order in zip(POINTS, refs, REFERENCE_Y_ORDERS):
            value, imag = spatial(point[0])
            ix, iy = sample_index(point[1], point[2], config['hx'], config['hy'])
            measured = value[:, ix, iy]
            rows.append({'length': length, 'grid_shape': packs[length]['grid_shape'],
                         'point': point, 'grid_index': [ix, iy], 'reference': ref.tolist(),
                         'reference_y_order': reference_order, 'reference_qcut': 512,
                         'periodic_sample': measured.tolist(), 'relative_error': relative(measured, ref),
                         'imaginary_leakage': imag})
    gates = {
        'point_comparison': all(r['relative_error'] < POINT_LIMIT for r in rows),
        'point_comparison_refined': all(r['relative_error'] < REFINED_POINT_LIMIT for r in rows),
        'imaginary_leakage': all(r['imaginary_leakage'] < 1e-10 for r in rows),
        'pack_conjugacy': all(packs[length]['conjugacy_error'] < 1e-12 for length in LENGTHS),
        'inputs_unchanged': unchanged(before),
    }
    report = {**config, 'inputs': before, 'rows': rows, 'gates': gates,
              'all_pass': all(gates.values()), 'point_comparison_limit': POINT_LIMIT,
              'point_comparison_refined_limit': REFINED_POINT_LIMIT,
              'reference': {'class': 'RefinedPreparation', 'source': 8, 'qcut': 512,
                            'q_orders_by_point': REFERENCE_Y_ORDERS, 'points': POINTS,
                            'kcut': 48, 'k_order': 12,
                            'radial_order': 36, 'transition': 64},
              'frozen_v1_failure': frozen_failure(), 'seconds': time.monotonic() - start,
              'scope': 'Interior samples only; no global periodic H3 source'}
    write(out / 'report.json', report)
    print(report, flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


def require_preflight(config, snapshot):
    path = output_path('preflight', config['label']) / 'report.json'
    digest = sha(path)
    report = json.loads(path.read_text())
    expected_gates = ('point_comparison', 'point_comparison_refined', 'imaginary_leakage',
                      'pack_conjugacy', 'inputs_unchanged')
    if (any(report.get(key) != value for key, value in config.items())
            or report.get('inputs') != snapshot or sha(path) != digest
            or report.get('all_pass') is not True
            or any(report.get('gates', {}).get(key) is not True for key in expected_gates)
            or report.get('point_comparison_limit') != POINT_LIMIT
            or report.get('point_comparison_refined_limit') != REFINED_POINT_LIMIT):
        raise RuntimeError('Integration requires its own passed preflight with unchanged mesh, label, inputs and packs')
    expected_rows = [(length, point, order) for length in LENGTHS
                     for point, order in zip(POINTS, REFERENCE_Y_ORDERS)]
    rows = report.get('rows', [])
    if len(rows) != len(expected_rows):
        raise RuntimeError('Preflight must contain all three points for both scalar periods')
    for row, (length, point, order) in zip(rows, expected_rows):
        if (row.get('length') != length or tuple(row.get('point', ())) != point
                or row.get('reference_y_order') != order or row.get('reference_qcut') != 512
                or not row.get('relative_error', math.inf) < REFINED_POINT_LIMIT
                or not row.get('imaginary_leakage', math.inf) < 1e-10):
            raise RuntimeError('Preflight point or reality gate is missing or failed')
    snapshot[str(path.relative_to(ROOT))] = digest


def reflected(A):
    B = A[..., ::-1].copy()
    B[..., 1, :, :] *= -1
    return B


def reverse_spatial(A):
    return np.stack((A[..., 2, :, :], -A[..., 1, :, :], A[..., 0, :, :]), axis=-3)


def contract(A, B, hx, hy):
    return np.sum(A[..., 0, :, :] * B[..., 0, :, :]
                  + 2 * A[..., 1, :, :] * B[..., 1, :, :]
                  + A[..., 2, :, :] * B[..., 2, :, :], axis=(-2, -1)) * hx * hy


def boundary(Q, length, hx, hy):
    nx, ny = grid_shape(length, hx, hy)
    crop_x, crop_y, coords_x, coords_y = crop_geometry(nx, ny, hx, hy)
    if Q.shape != (3, len(coords_x), len(coords_y)):
        raise ValueError('Boundary Q shape does not match the rectangular crop')
    big = np.zeros((3, nx, ny))
    big[:, crop_x, crop_y] = Q
    plus = np.zeros_like(big)
    plus[:, crop_x, crop_y] = reflected(Q)
    F = fft2(ifftshift(big, axes=(-2, -1)), axes=(-2, -1), workers=1) * hx * hy
    Fb = fft2(ifftshift(plus, axes=(-2, -1)), axes=(-2, -1), workers=1) * hx * hy
    k = 2 * np.pi * fftfreq(nx, d=hx)[:, None]
    q = 2 * np.pi * fftfreq(ny, d=hy)[None, :]
    p2 = k * k + q * q
    safe = np.where(p2 == 0, 1, p2)
    projection = lambda f: (q * q * f[0] - 2 * k * q * f[1] + k * k * f[2]) / safe
    value = np.sum(p2 * np.conjugate(projection(F)) * projection(Fb)) / (2 * KAPPA * length**2)
    return {'real': float(value.real), 'imag': float(value.imag),
            'length': length, 'grid_shape': [nx, ny], 'hx': hx, 'hy': hy}


def convolution(source, z, w):
    """Original min/max cumulative radial sum, retaining the diagonal once."""
    shape = (len(z),) + (1,) * (source.ndim - 1)
    zz, ww = z.reshape(shape), w.reshape(shape)
    weighted = ww * source / zz
    return (np.cumsum(ww * zz * source, axis=0) / zz
            + zz * (np.cumsum(weighted[::-1], axis=0)[::-1] - weighted))


def integrate(hy, tag, workers=32):
    start = time.monotonic()
    config = configuration(hy, tag)
    if isinstance(workers, bool) or not isinstance(workers, int) or not 1 <= workers <= 32:
        raise ValueError('Worker count must be an integer in [1, 32]')
    before = inputs()
    packs = verify_packs(config, before)
    require_preflight(config, before)
    out = output_path('window', tag)
    out.mkdir(parents=True, exist_ok=False)
    hx, hy = config['hx'], config['hy']
    nx, ny = grid_shape(LENGTHS[0], hx, hy)
    _, _, coords_x, coords_y = crop_geometry(nx, ny, hx, hy)
    rr = np.hypot(coords_x[:, None], coords_y[None, :])
    t = (rr - 4) / 2
    safe = np.where((t > 0) & (t < 1), t, .5)
    window = np.where(t <= 0, 1., np.where(t >= 1, 0., expit(1 / safe - 1 / (1 - safe))))
    rows = []
    for length in LENGTHS:
        pack = output_path('pack', tag, length)
        with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('spawn'),
                                 initializer=initialize, initargs=(str(pack),)) as pool:
            for order in RADIAL_ORDERS:
                z, w = grid(Z_PANELS, [order] * (len(Z_PANELS) - 1))
                samples = list(pool.map(spatial, z))
                A = np.stack([v[0] for v in samples])
                leakage = max(v[1] for v in samples)
                del samples
                with (out / f'stress-L{length}-n{order}.npz').open('xb') as stream:
                    np.savez_compressed(stream, z=z, w=w, ket=A, coords_x=coords_x,
                                        coords_y=coords_y, hx=hx, hy=hy, label=tag)
                A *= window
                B = reflected(A)
                zz, ww = z[:, None, None, None], w[:, None, None, None]
                Y = convolution(B, z, w)
                radial = -KAPPA * float(np.sum(w * contract(A, reverse_spatial(Y), hx, hy)))
                swapped = -KAPPA * float(np.sum(w * contract(B, reverse_spatial(convolution(A, z, w)), hx, hy)))
                Q = KAPPA * np.sum(ww * zz * reverse_spatial(A), axis=0)
                bs = {str(L): boundary(Q, L, hx, hy) for L in BOUNDARY_LENGTHS}
                kernel = np.minimum(z[:, None], z[None, :]) / np.maximum(z[:, None], z[None, :])
                checks, offsets = [], []
                for x, y in REPLAY_POINTS:
                    ix, iy = sample_index(x, y, hx, hy)
                    direct = np.einsum('ij,j,jc->ic', kernel, w, B[:, :, ix, iy])
                    checks.append(relative(direct, Y[:, :, ix, iy]))
                    offsets.append({'point': [x, y], 'grid_index': [ix, iy]})
                row = {**config, 'scalar_period': length, 'grid_shape': packs[length]['grid_shape'],
                       'crop_shape': [len(coords_x), len(coords_y)],
                       'radial_order': order, 'radial_nodes': len(z),
                       'radial': radial, 'radial_swapped': swapped,
                       'radial_reciprocity': relative(radial, swapped), 'boundary': bs,
                       'completed': {L: radial + d['real'] for L, d in bs.items()},
                       'omitted_boundary_value': radial, 'dense_replay_errors': checks,
                       'dense_replay_offsets': offsets, 'imaginary_field_leakage': leakage}
                rows.append(row)
                write(out / f'case-L{length}-n{order}.json', row)
                print('Integrated rectangular finite diagnostic', tag, length, order, row['completed'], flush=True)
                del A, B, Y, Q
    gates = {
        'finite': all(np.isfinite(v) for row in rows for v in row['completed'].values()),
        'radial_reciprocity': all(row['radial_reciprocity'] < 1e-10 for row in rows),
        'field_reality': all(row['imaginary_field_leakage'] < 1e-10 for row in rows),
        'boundary_reality': all(abs(v['imag']) / (1 + abs(v['real'])) < 1e-10
                                for row in rows for v in row['boundary'].values()),
        'dense_radial_replay': all(error < 1e-11 for row in rows for error in row['dense_replay_errors']),
        'inputs_unchanged': unchanged(before),
    }
    report = {**config, 'inputs': before, 'rows': rows, 'gates': gates, 'all_pass': all(gates.values()),
              'workers': workers, 'fft_threads_per_worker': 1, 'numerical_threads_per_worker': 1,
              'mode_block_size': BLOCK, 'seconds': time.monotonic() - start,
              'artifacts': {f.name: sha(f) for f in sorted(out.iterdir()) if f.is_file()},
              'frozen_v1_failure': frozen_failure(),
              'target': 'Raw original opposite-cap mean B(Tminus,Tplus), G=1',
              'scope': 'Finite-window/box/source-quadrature diagnostic only',
              'source_order': 8, 'all_source_modes_retained': True,
              'z_max': 4, 'z_panels': Z_PANELS, 'radial_orders': RADIAL_ORDERS,
              'window_inner_radius': 4, 'window_outer_radius': 6,
              'crop_shape': [len(coords_x), len(coords_y)],
              'full_continuum_response_certified': False,
              'modular_volume_surface_complete': False, 'entropy_complete': False}
    write(out / 'report.json', report)
    print(report, flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


def mesh_argument(value):
    try:
        result = float(Fraction(value))
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        raise argparse.ArgumentTypeError('Mesh must be a positive number or fraction') from exc
    if not math.isfinite(result) or result <= 0:
        raise argparse.ArgumentTypeError('Mesh must be finite and positive')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    stages = parser.add_subparsers(dest='command', required=True)
    for command in ('build', 'preflight', 'integrate'):
        stage = stages.add_parser(command)
        stage.add_argument('--hy', required=True, type=mesh_argument, help='y mesh (selected: 0.03125); x mesh is 1/16')
        stage.add_argument('--tag', required=True, help='Exclusive output label, e.g. rect-v2')
        if command == 'build':
            stage.add_argument('--length', required=True, type=int, choices=LENGTHS)
        if command == 'integrate':
            stage.add_argument('--workers', type=int, choices=range(1, 33), default=32)
    args = parser.parse_args()
    try:
        configuration(args.hy, args.tag)
    except ValueError as exc:
        parser.error(str(exc))
    if args.command == 'build':
        build(args.length, args.hy, args.tag)
    elif args.command == 'preflight':
        preflight(args.hy, args.tag)
    else:
        integrate(args.hy, args.tag, args.workers)


if __name__ == '__main__':
    main()
