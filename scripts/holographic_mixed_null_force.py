#!/usr/bin/env python3
"""Actual affine-source G=0 null force; independent mode/spatial controls."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time

import numpy as np

from holographic_mixed_preparation import source as mode_source
from holographic_bulk_fock_constraints import radial_modes

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-mixed-null-force-v1'
D, MASS2, XI = 1.5, -.75, .125
ALPHA = math.pi/4
BALL = math.tan(ALPHA/2)
YS = (0., .5, 1., 2., 4., 6.)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = ['scripts/holographic_mixed_null_force.py',
             'scripts/holographic_mixed_preparation.py',
             'scripts/holographic_bulk_fock_constraints.py',
             'docs/holographic_mixed_null_force_argument_20261024.md',
             'docs/holographic_mixed_null_force_protocol_20261024.md',
             'docs/holographic_mixed_null_shape_literature_review_20261024.md',
             'data/derived/holographic-mixed-wavepacket-v1/report.json']
    return {name: sha(ROOT/name) for name in names}


def rel(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.linalg.norm(a-b)/max(np.linalg.norm(a), np.linalg.norm(b), 1e-300))


def quad(n, lo=0., hi=1.):
    x, w = np.polynomial.legendre.leggauss(n)
    return lo+(hi-lo)*(x+1)/2, (hi-lo)*w/2


def source_grid(T, nt, na):
    t, wt = quad(nt, 0, 2)
    wt *= np.exp(-(1+D)*t-1/t-1/(2-t))
    wt /= np.sum(wt)
    phi = 2*math.pi*np.arange(na)/na
    zeta = np.exp(-T-t[:, None]+1j*phi[None, :])
    w = (1j*(zeta-1)/(zeta+1)).ravel()
    mu = (wt[:, None]*2**D/abs(1+zeta)**(2*D)/na).ravel()
    norm, _ = mode_source(T, nt, 24)
    return w, mu, norm['Zbar']


def coefficients(y, w):
    aa = (BALL**2+abs(w)**2)*math.cosh(y)-2*BALL*w.real*math.sinh(y)
    bb = (abs(w)**2-BALL**2)/2-1j*BALL*w.imag
    return aa, bb


def jets(lam, y, w, mu, norm):
    aa, bb = coefficients(y, w)
    den = aa+np.asarray(lam)[..., None]*bb
    pref = BALL**D/math.sqrt(2*math.pi*norm)
    value = pref*np.sum(mu*den**(-D), axis=-1)
    first = -D*pref*np.sum(mu*bb*den**(-D-1), axis=-1)
    second = D*(D+1)*pref*np.sum(mu*bb**2*den**(-D-2), axis=-1)
    return value, first, second


def flux(y, w, mu, norm, nq):
    q, qw = quad(nq)
    lam = math.cosh(y)*q/(1-q)
    lw = math.cosh(y)*qw/(1-q)**2
    v, vp, vpp = jets(lam, y, w, mu, norm)
    can = 2*abs(vp)**2
    fpp = 4*(abs(vp)**2+np.real(v.conjugate()*vpp))
    imp = can-XI*fpp
    v0, vp0, _ = jets(0., y, w, mu, norm)
    cut = float(8*math.pi*XI*np.real(v0.conjugate()*vp0))
    sc = float(-2*math.pi*np.dot(lw, can))
    si = float(-2*math.pi*np.dot(lw, imp))
    arrays = {'lambda': lam, 'lambda_weights': lw, 'v': v, 'vp': vp,
              'vpp': vpp, 'canonical_stress': can, 'improved_stress': imp,
              'v0': np.asarray(v0), 'vp0': np.asarray(vp0)}
    return sc, si, cut, arrays


def mode_data(T, nt=96, last=24):
    if T is None:
        return np.asarray([1.]), np.asarray([D])
    row, data = mode_source(T, nt, last)
    return data['amplitude_ratios']/math.sqrt(row['Zbar']), data['omega']


def global_jets(t, r, amplitudes, omega):
    t, r = np.broadcast_arrays(t, r)
    n = np.arange(len(amplitudes))
    u, ur = radial_modes(n, n, r[..., None])
    c = amplitudes*np.exp(-1j*t[..., None]*omega)
    return (np.sum(c*u, axis=-1), np.sum(-1j*omega*c*u, axis=-1),
            np.sum(c*ur, axis=-1))


def mode_horizon(lam, y, amplitudes, omega, side=1):
    lam = np.asarray(lam)
    c, s = math.cosh(y), math.sinh(y)
    alpha, beta = (1+BALL**2)/(2*BALL), (1-BALL**2)/(2*BALL)
    emb_u, emb_t, emb_z = alpha*c+beta*lam/2, side*lam/2, beta*c+alpha*lam/2
    r = np.hypot(s, emb_z)
    t = np.arctan2(emb_t, emb_u)
    dt = side*alpha*c/(2*(emb_u**2+emb_t**2))
    dr = alpha*emb_z/(2*r)
    v, vt, vr = global_jets(t, r, amplitudes, omega)
    return v, vt*dt+vr*dr


def local_case(config):
    T, nt, na, nq, y = config
    w, mu, norm = source_grid(T, nt, na)
    sc, si, cut, arrays = flux(y, w, mu, norm, nq)
    probes = np.asarray([0., .5, 2., 10.])
    pv, pd, _ = jets(probes, y, w, mu, norm)
    a, om = mode_data(T)
    mv, md = mode_horizon(probes, y, a, om)
    av, ad = mode_horizon(probes, y, *mode_data(T, last=16))
    bv, bd = mode_horizon(probes, y, a, om, side=-1)
    arrays.update({'source_w': w, 'source_mu': mu, 'Zbar': np.asarray(norm),
                   'probe_lambda': probes, 'probe_v': pv, 'probe_vp': pd,
                   'mode_v': mv, 'mode_vp': md, 'mode_amplitudes': a})
    row = {'T': T, 'nt': nt, 'na': na, 'nq': nq, 'Y': y, 'Zbar': norm,
           'canonical_force': sc, 'improved_force': si, 'cut_force': cut,
           'improved_plus_cut_error': rel(sc, si+cut),
           'missing_cut_relative_change': rel(sc, si),
           'source_mode_value_error': rel(pv, mv),
           'source_mode_derivative_error': rel(pd, md),
           'mode_cutoff_error': max(rel(mv, av), rel(md, ad)),
           'reflection_error': max(rel(bv, mv.conjugate()), rel(bd, md.conjugate())),
           'minimum_canonical_stress': float(np.min(arrays['canonical_stress'])),
           'minimum_source_weight': float(np.min(mu))}
    return row, arrays


def spatial(T, alpha, order, primary=False):
    th, tw = quad(order, 0, math.pi/2)
    s, c = math.sin(alpha), math.cos(alpha)
    u = s*np.sin(th)
    uw = tw*s*np.cos(th)
    r = np.sqrt(1-u*u)/u
    v, vt, vr = global_jets(0., r, *mode_data(None if primary else T))
    ag = 1+r*r
    stress = abs(vt)**2+ag**2*abs(vr)**2+ag*MASS2*abs(v)**2
    phi = np.arccos(np.clip(c/np.sqrt(1-u*u), -1, 1))
    root = s*np.cos(th)
    ks = 4*math.pi/s*uw*stress/u*(root-c*phi)
    ds = 4*math.pi/s**2*uw*stress/u*(phi-c*root)
    return {'K': float(np.sum(ks)), 'derivative': float(np.sum(ds))}, {
        'u': u, 'u_weights': uw, 'stress_tt': stress,
        'K_summands': ks, 'derivative_summands': ds}


def transverse_case(config):
    T, ny = config
    nt, na = (48, 64) if T == 1 else (32, 48)
    w, mu, norm = source_grid(T, nt, na)
    theta, tw = quad(ny, -math.pi/2, math.pi/2)
    yy = np.arctanh(np.sin(theta))
    values = np.asarray([flux(y, w, mu, norm, 64)[0] for y in yy])
    summands = -2/math.sin(ALPHA)*tw*values/np.cos(theta)**2
    return {'T': T, 'ny': ny, 'derivative': float(np.sum(summands))}, {
        'theta': theta, 'theta_weights': tw, 'Y': yy, 'forces': values,
        'derivative_summands': summands}


def primary_controls():
    c, s = math.cos(ALPHA), math.sin(ALPHA)
    pref = -.75*s**3*(c+2)/(1+c)**2
    rows, arrays = [], {}
    for i, y in enumerate(YS):
        sc, si, cut, a = flux(y, np.asarray([-1j]), np.asarray([2**D]), 1., 64)
        target = pref/math.cosh(y)**4
        target_cut = -2*XI*D*s**3*c/math.cosh(y)**4
        rows.append({'Y': y, 'force': sc, 'target': target, 'error': rel(sc, target),
                     'cut_force': cut, 'cut_target': target_cut,
                     'cut_error': rel(cut, target_cut), 'improved_force': si})
        arrays.update({f'p{i}_{k}': v for k, v in a.items()})
    sp, sa = spatial(None, ALPHA, 96, primary=True)
    kt = 3*math.pi*(1-c)**2/(4*s)
    dt = 3*math.pi/4*s*s*(c+2)/(1+c)**2
    flux_derivative = -math.pi*pref/s
    return {'local': rows, 'spatial': sp, 'K_target': kt, 'derivative_target': dt,
            'K_error': rel(sp['K'], kt), 'derivative_error': rel(sp['derivative'], dt),
            'flux_derivative_error': rel(flux_derivative, dt)}, {**arrays, **sa}


def enclosure():
    abig, c0 = .82, .01
    rb = math.tan(abig/2)
    m, r = math.tanh(.5), math.exp(-1)
    delta = math.atan(m*(m*m-rb*rb)/(2*rb))
    mass = (2*math.sin(abig))**D/(1-r)**(2*D)
    bound = mass**4*(2**(-2*D)+(4*math.sin(delta)**2)**(-2*D))
    return {'alpha_big': abig, 'cut_interval': c0,
            'containment_margin': rb-BALL*(1+c0)/(1-c0),
            'gap_margin': m-rb, 'delta_lower': delta, 'B_big': bound,
            'scope': 'geometric and free BKM bound; convexity/domain not numerically proved'}


def save(directory, name, row, arrays):
    path = directory/name
    np.savez_compressed(path, **arrays)
    row.update({'file': name, 'sha256': sha(path)})
    return row


def run(directory, workers):
    directory.mkdir(parents=True, exist_ok=False)
    before, started = inputs(), time.monotonic()
    configs = [(T, nt, na, nq, y) for T in (1., 2., 3., 4.)
               for nt, na, nq in ((16, 24, 32), (24, 32, 48), (32, 48, 64)) for y in YS]
    configs += [(1., nt, na, nq, y) for nt, na, nq in ((48, 64, 64), (32, 48, 96)) for y in YS]
    local, transverse, spatial_rows = [], [], []
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('fork')) as pool:
        for row, arrays in pool.map(local_case, configs):
            name = 'T{T:.0f}-t{nt}-a{na}-q{nq}-Y{Y:g}.npz'.format(**row)
            local.append(save(directory, name, row, arrays))
        print(json.dumps({'local_cases': len(local), 'elapsed': time.monotonic()-started}), flush=True)
        for row, arrays in pool.map(transverse_case, [(T, ny) for T in (1., 2., 3., 4.) for ny in (32, 48)]):
            name = 'transverse-T{T:.0f}-n{ny}.npz'.format(**row)
            transverse.append(save(directory, name, row, arrays))
    for T in (1., 2., 3., 4.):
        for order in (64, 96):
            row, arrays = spatial(T, ALPHA, order)
            row.update({'T': T, 'order': order})
            spatial_rows.append(save(directory, f'spatial-T{T:.0f}-n{order}.npz', row, arrays))
        fine = spatial_rows[-1]
        fine['finite_differences'] = []
        for step in (1e-3, 5e-4):
            lo = spatial(T, ALPHA-step, 96)[0]['K']
            hi = spatial(T, ALPHA+step, 96)[0]['K']
            val = (hi-lo)/(2*step)
            fine['finite_differences'].append({'step': step, 'K_lo': lo, 'K_hi': hi,
                                               'derivative': val, 'error': rel(val, fine['derivative'])})
    primary, arrays = primary_controls()
    save(directory, 'primary.npz', primary, arrays)
    lookup = {(r['T'], r['nt'], r['na'], r['nq'], r['Y']): r for r in local}
    finest = [lookup[(T, *((48, 64, 64) if T == 1 else (32, 48, 64)), y)]
              for T in (1., 2., 3., 4.) for y in YS]
    conv = []
    for T in (1., 2., 3., 4.):
        for y in YS:
            co, fi = lookup[(T, 24, 32, 48, y)], lookup[(T, 32, 48, 64, y)]
            conv.append(rel(co['canonical_force'], fi['canonical_force']))
    extras = [rel(lookup[(1., 32, 48, 64, y)]['canonical_force'],
                  lookup[(1., 48, 64, 64, y)]['canonical_force']) for y in YS]
    horizon = [rel(lookup[(1., 32, 48, 64, y)]['canonical_force'],
                   lookup[(1., 32, 48, 96, y)]['canonical_force']) for y in YS]
    integrated = []
    for T in (1., 2., 3., 4.):
        sp = [r for r in spatial_rows if r['T'] == T]
        tr = [r for r in transverse if r['T'] == T]
        integrated.append({'T': T, 'spatial_derivative': sp[-1]['derivative'],
            'flux_derivative': tr[-1]['derivative'], 'route_error': rel(sp[-1]['derivative'], tr[-1]['derivative']),
            'spatial_refinement': rel(sp[0]['derivative'], sp[1]['derivative']),
            'transverse_refinement': rel(tr[0]['derivative'], tr[1]['derivative']),
            'finite_difference_error': sp[-1]['finite_differences'][-1]['error']})
    old = json.loads((ROOT/'data/derived/holographic-mixed-wavepacket-v1/report.json').read_text())
    # The old report stores complete cases; select matching highest source order below.
    old_rows = old['rows']
    norm_errors = []
    for T in (1., 2., 3., 4.):
        matching = [r for r in old_rows if r['T'] == T]
        ref = max(matching, key=lambda r: (r['time_order'], r['angle_order'], r['modular_order']))
        got = next(r for r in finest if r['T'] == T)
        norm_errors.append(rel(got['Zbar'], ref['Zbar']))
    enc = enclosure()
    gates = {
        'local_source_refinement': max(conv+extras) < 2e-5,
        'horizon_refinement': max(horizon) < 2e-5,
        'actual_source_mode_value': max(r['source_mode_value_error'] for r in finest) < 2e-5,
        'actual_source_mode_derivative': max(r['source_mode_derivative_error'] for r in finest) < 2e-5,
        'mode_cutoff': max(r['mode_cutoff_error'] for r in local) < 1e-10,
        'past_future_reflection': max(r['reflection_error'] for r in local) < 1e-10,
        'canonical_null_positive': min(r['minimum_canonical_stress'] for r in local) >= 0,
        'improved_contact_restores_force': max(r['improved_plus_cut_error'] for r in finest) < 1e-9,
        'omitted_contact_detected': max(r['missing_cut_relative_change'] for r in finest) > 1e-3,
        'primary_local': max(r['error'] for r in primary['local']) < 1e-11,
        'primary_contact': max(r['cut_error'] for r in primary['local']) < 1e-11,
        'primary_spatial': max(primary['K_error'], primary['derivative_error'], primary['flux_derivative_error']) < 1e-10,
        'finite_source_integrated_routes': max(r['route_error'] for r in integrated) < 2e-5,
        'spatial_refinement': max(r['spatial_refinement'] for r in integrated) < 2e-5,
        'transverse_refinement': max(r['transverse_refinement'] for r in integrated) < 2e-5,
        'finite_difference_derivative': max(r['finite_difference_error'] for r in integrated) < 2e-5,
        'prior_source_norm': max(norm_errors) < 1e-8,
        'enclosing_wedge_gap': min(enc['containment_margin'], enc['gap_margin'], enc['delta_lower']) > 0,
        'input_hashes_unchanged': before == inputs()}
    report = {'schema': 'holographic-mixed-null-force-v1',
        'scope': 'G0 canonical mixed-source modular shape force; not complete QES/order-G entropy',
        'workers': workers, 'thread_env': {k: os.environ.get(k) for k in (
            'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')},
        'inputs': before, 'cases': local, 'transverse': transverse, 'spatial': spatial_rows,
        'primary': primary, 'integrated': integrated, 'enclosure': enc,
        'convergence': {'joint_source': conv, 'T1_source': extras, 'T1_horizon': horizon,
                        'prior_norm_errors': norm_errors},
        'seconds': time.monotonic()-started, 'gates': gates, 'all_pass': all(gates.values())}
    (directory/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'seconds': report['seconds'], 'gates': gates}), flush=True)
    return 0 if report['all_pass'] else 2


def replay(directory):
    path = directory/'replay.json'
    if path.exists():
        raise FileExistsError(path)
    report = json.loads((directory/'report.json').read_text())
    records, scalar = [], []
    for row in report['cases']:
        p = directory/row['file']
        with np.load(p) as a:
            can = -2*math.pi*math.fsum(float(w)*2*abs(complex(vp))**2 for w, vp in zip(a['lambda_weights'], a['vp']))
            imp = -2*math.pi*math.fsum(float(w)*(2*abs(complex(vp))**2-XI*4*(abs(complex(vp))**2+
                    (complex(v).conjugate()*complex(vpp)).real)) for w, v, vp, vpp in zip(
                        a['lambda_weights'], a['v'], a['vp'], a['vpp']))
            cut = 8*math.pi*XI*(complex(a['v0']).conjugate()*complex(a['vp0'])).real
            records.append({'file': row['file'], 'hash_ok': sha(p) == row['sha256'],
                            'can_error': rel(can, row['canonical_force']),
                            'imp_error': rel(imp, row['improved_force']), 'cut_error': rel(cut, row['cut_force'])})
            if (row['T'], row['nt'], row['na'], row['nq'], row['Y']) in (
                    (1., 48, 64, 64, 0.), (1., 48, 64, 64, 2.), (4., 32, 48, 64, 1.)):
                for lam, target, target_d in zip(a['probe_lambda'], a['probe_v'], a['probe_vp']):
                    sums, derivs = [], []
                    for ww, mu in zip(a['source_w'], a['source_mu']):
                        ww = complex(ww)
                        aa = (BALL*BALL+abs(ww)**2)*math.cosh(row['Y'])-2*BALL*ww.real*math.sinh(row['Y'])
                        bb = (abs(ww)**2-BALL*BALL)/2-1j*BALL*ww.imag
                        den = aa+float(lam)*bb
                        sums.append(float(mu)*den**(-D))
                        derivs.append(-D*float(mu)*bb*den**(-D-1))
                    def total(vals):
                        return complex(math.fsum(z.real for z in vals), math.fsum(z.imag for z in vals))
                    pref = BALL**D/math.sqrt(2*math.pi*float(a['Zbar']))
                    scalar.append({'file': row['file'], 'lambda': float(lam),
                                   'v_error': rel(pref*total(sums), target),
                                   'vp_error': rel(pref*total(derivs), target_d)})
    other = []
    for row in report['spatial']+report['transverse']:
        p = directory/row['file']
        with np.load(p) as a:
            value = math.fsum(map(float, a['derivative_summands']))
            other.append({'file': row['file'], 'hash_ok': sha(p) == row['sha256'],
                          'derivative_error': rel(value, row['derivative'])})
    gates = {'all_output_hashes': all(r['hash_ok'] for r in records+other) and
             sha(directory/report['primary']['file']) == report['primary']['sha256'],
             'all_inputs': inputs() == report['inputs'],
             'local_sums': max(max(r['can_error'], r['imp_error'], r['cut_error']) for r in records) < 1e-12,
             'scalar_source': max(max(r['v_error'], r['vp_error']) for r in scalar) < 1e-12,
             'integrated_sums': max(r['derivative_error'] for r in other) < 1e-12}
    result = {'schema': 'holographic-mixed-null-force-replay-v1', 'report_sha256': sha(directory/'report.json'),
              'local': records, 'scalar': scalar, 'integrated': other, 'gates': gates, 'all_pass': all(gates.values())}
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'gates': gates, 'max_scalar_error': max(max(r['v_error'], r['vp_error']) for r in scalar)}))
    return 0 if result['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in [1,32]')
    raise SystemExit(replay(args.out) if args.replay else run(args.out, args.workers))
