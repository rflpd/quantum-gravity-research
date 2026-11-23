#!/usr/bin/env python3
"""Frozen original-source initial-face diagnostic; retains failures and hashes."""
import os
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[name] = '1'

import argparse
import hashlib
import json
import math
import multiprocessing as mp
from pathlib import Path
import time
import traceback
import numpy as np
from numpy.polynomial.legendre import leggauss

from holographic_bulk_scalar_spectral import wc, cap_laplace, ELL, EPS, R
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = 'docs/holographic_bulk_halfcap_initial_protocol_20261025.md'
RULES = {'coarse': (16, 24, 16, 64), 'fine': (24, 32, 24, 96)}
SOURCES = ((47, 'ket', 1.), (83, 'reflected_bra', -1.))
ENERGIES = (1., 3.)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path, data):
    with path.open('x') as f:
        json.dump(data, f, indent=2, allow_nan=False)
        f.write('\n')


def grid(edges, order):
    edges = np.array(sorted(set(edges)), dtype=float)
    nodes, weights = leggauss(order)
    width = np.diff(edges)
    return ((edges[:-1, None]+(nodes+1)*width[:, None]/2).ravel(),
            (weights*width[:, None]/2).ravel())


def radial_tail(energy):
    upper = 32/energy
    r = R/upper
    c0 = 3*(1+r)**2/(16*(1-r)**5)
    cz = 3*(5+r)**2/(64*(1-r)**5)
    ct = 45*(1+r)**2/(32*(1-r)**7)
    aa = math.sqrt(2*ct*cz)
    bb = math.sqrt(2)*ct+math.sqrt(2)/2*(2*ct+cz+.75*c0)
    s = energy*upper
    norm = 1/(energy*math.sqrt(2*energy))
    return norm*math.exp(-s)/energy*(1+s+s*s/2)*(
        energy*aa/upper**4+bb*(1+s*s/2)/upper**5)


def evaluate(task):
    index, source_type, reflection, energy, rule, destination = task
    started = time.monotonic()
    out = Path(destination)
    tag = f'{source_type}-{index:03}-E{int(energy)}-{rule}'
    nl, nv, nz, nc = RULES[rule]
    bx_all, by_all, measure = source_grid(8, 16)
    bx, by = float(bx_all[index]), float(by_all[index])
    edges = (0., .05, .2, .5, 1., 2., 4., 8., 16., 32., 48., energy/2)
    ls, wl = grid([v*sign for v in edges for sign in (-1, 1)], nl)
    p = ls-energy/2
    pp = p[::-1]
    assert np.max(abs(pp+p+energy)) < 1e-13
    nu, wn = grid([0., .125, .5]+list(np.arange(1., 513.)), nv)
    upper = 32/energy
    z, wz = grid([0., upper]+[v for v in (.04, .1, .2, .4, 1., 2., 4., 8., 16.) if v<upper], nz)
    normalization = CollarWeight(EPS, R, 96).normalization
    spectral_energy = np.sqrt(p[:, None]**2+nu[None, :]**2)
    cap = np.empty_like(spectral_energy)
    flat_e, flat_cap = spectral_energy.ravel(), cap.ravel()
    # Stable cap integration in bounded-memory batches.
    for start in range(0, flat_e.size, 8192):
        end = min(flat_e.size, start+8192)
        flat_cap[start:end] = cap_laplace(flat_e[start:end], [by], nc)[:, 0]
    amp = (np.exp(-ELL**2*p[:, None]**2/2)*cap*
           (wn*nu*wc(nu, normalization))[None, :])
    sine = np.sin(nu[:, None]*z[None, :])
    cosine_derivative = nu[:, None]*np.cos(nu[:, None]*z[None, :])
    scalar_amp = amp/spectral_energy
    phi = math.sqrt(1.)*np.sqrt(z)[None, :]*(scalar_amp@sine)
    dz_phi = phi/(2*z)[None, :]+np.sqrt(z)[None, :]*(scalar_amp@cosine_derivative)
    dy_phi = -reflection*np.sqrt(z)[None, :]*(amp@sine)
    # Convolution pairs p and -E-p; bilinear products, not absolute squares.
    wp = wl/(2*np.pi)
    yz = math.sqrt(2)*np.einsum('p,pz->z', wp,
        (dy_phi*dz_phi[::-1]+dz_phi*dy_phi[::-1])/2)
    yx = 1j*math.sqrt(2)*np.einsum('p,pz->z', wp,
        (pp[:, None]*dy_phi*phi[::-1]+p[:, None]*phi*dy_phi[::-1])/2)
    yy = math.sqrt(2)/2*np.einsum('p,pz->z', wp,
        dy_phi*dy_phi[::-1]-dz_phi*dz_phi[::-1]
        +(p*pp)[:, None]*phi*phi[::-1]+.75*phi*phi[::-1]/z[None, :]**2)
    s = energy*z
    cutoff = np.exp(-s)*(1+s+s*s/2)
    norm = 1/(energy*math.sqrt(2*energy))
    phase = np.exp(1j*energy*bx)
    integrands = []
    components = []
    for beta in (1, -1):
        terms = norm*phase*cutoff[None, :]*np.stack([
            beta*energy*yz,
            -1j*beta*(1+s*s/2)*yx/z,
            -(1-s*s/2)*yy/z])
        integrands.append(terms)
        components.append(terms@wz)
    components = np.array(components)
    total = components.sum(axis=1)
    finite = all(np.all(np.isfinite(v)) for v in (phi, dz_phi, dy_phi, components, total))
    if not finite:
        raise FloatingPointError('Non-finite initial-face data')
    arrays = out/f'{tag}.npz'
    with arrays.open('xb') as f:
        np.savez_compressed(f, z=z, wz=wz, p=p, wp=wp, nu=nu, wnu=wn,
                            yz=yz, yx=yx, yy=yy, beta=[1,-1],
                            integrands=np.array(integrands), components=components,
                            total=total, bx=bx, by=by, reflection=reflection,
                            measure=measure[index], energy=energy)
    result = dict(tag=tag, source_index=index, source_type=source_type,
                  original_ket_center=[bx,by], source_center=[bx,reflection*by],
                  original_center_measure=float(measure[index]), energy=energy,
                  rule=rule, quadrature_orders=list(RULES[rule]),
                  node_counts=dict(p=len(p), nu=len(nu), z=len(z)),
                  components_real=components.real.tolist(), components_imag=components.imag.tolist(),
                  total_real=total.real.tolist(), total_imag=total.imag.tolist(),
                  normalization=normalization, radial_tail_bound=radial_tail(energy),
                  finite=finite, seconds=time.monotonic()-started,
                  arrays_sha256=sha(arrays))
    record(out/f'{tag}.json', result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='data/derived/holographic-bulk-halfcap-initial-v1')
    args = parser.parse_args()
    out = ROOT/args.output
    out.mkdir(exist_ok=False)
    names = [PROTOCOL, 'scripts/holographic_bulk_halfcap_initial.py',
             'docs/holographic_bulk_halfcap_source_argument_20261025.md',
             'docs/holographic_bulk_boundary_mode_completion_20261024.md',
             'scripts/holographic_bulk_scalar_spectral.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_weyl_normal_transport.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py']
    inputs = {p: sha(ROOT/p) for p in names}
    (out/'script.py').write_bytes(Path(__file__).read_bytes())
    (out/'protocol.md').write_bytes((ROOT/PROTOCOL).read_bytes())
    record(out/'manifest.json', dict(inputs=inputs, workers=8, threads_per_worker=1,
                                    deadline_seconds=600, artifact_budget_bytes=1000000000,
                                    kappa=1, beta_order=[1,-1], stress_order=['yz','yx','yy']))
    tasks = [(index,kind,reflection,energy,rule,str(out))
             for index,kind,reflection in SOURCES for energy in ENERGIES for rule in RULES]
    # This timestamp starts the prospective numerical computation budget.
    started = time.monotonic()
    rows, errors = [], []
    pool = mp.get_context('spawn').Pool(8)
    pending = [pool.apply_async(evaluate, (task,)) for task in tasks]
    pool.close()
    deadline = False
    try:
        for job in pending:
            left = 590-(time.monotonic()-started)
            if left<=0:
                raise mp.TimeoutError('Prospective computation limit reached')
            try:
                row = job.get(timeout=left)
                rows.append(row)
                print(json.dumps({'completed': row['tag'], 'seconds':row['seconds'],
                                  'total_real':row['total_real']}), flush=True)
            except mp.TimeoutError:
                deadline = True
                raise
            except Exception:
                errors.append(traceback.format_exc())
    except mp.TimeoutError:
        errors.append('Campaign deadline reached; workers terminated and artifacts retained.')
        pool.terminate()
    finally:
        if errors:
            pool.terminate()
        pool.join()
    comparisons = []
    for index, kind, _ in SOURCES:
        for energy in ENERGIES:
            selected = {row['rule']:row for row in rows
                        if row['source_index']==index and row['energy']==energy}
            if len(selected)!=2:
                continue
            def values(row, key):
                return np.array(row[key+'_real'])+1j*np.array(row[key+'_imag'])
            low, high = selected['coarse'], selected['fine']
            lo, hi = values(low, 'components'), values(high, 'components')
            low_j, high_j = values(low,'total'), values(high,'total')
            component_ratio = abs(hi-lo)/(2e-8+2e-5*np.maximum(abs(hi),abs(lo)))
            total_ratio = abs(high_j-low_j)/(2e-8+2e-5*np.maximum(abs(high_j),abs(low_j)))
            # Source-free bank: ket upper, reflected bra lower. Boundary B=0.
            empty_bank = 0 if kind=='ket' else 1
            control_ratio = abs(high_j[empty_bank])/(10*(2e-8+2e-5*abs(high_j[empty_bank])
                            +abs(high_j[empty_bank]-low_j[empty_bank])))
            comparisons.append(dict(source_index=index, source_type=kind, energy=energy,
                component_refinement_ratios=component_ratio.tolist(),
                total_refinement_ratios=total_ratio.tolist(),
                max_component_refinement_ratio=float(component_ratio.max()),
                max_total_refinement_ratio=float(total_ratio.max()),
                absolute_total_differences=abs(high_j-low_j).tolist(),
                omitted_face_control_ratio=float(control_ratio),
                source_free_beta=1 if empty_bank==0 else -1))
    seconds = time.monotonic()-started
    artifact_bytes = sum(p.stat().st_size for p in out.iterdir() if p.is_file())
    gates = dict(eight_tasks_complete=len(rows)==8 and not errors,
                 all_finite=len(rows)==8 and all(r['finite'] for r in rows),
                 component_refinement=len(comparisons)==4 and all(r['max_component_refinement_ratio']<=1 for r in comparisons),
                 total_refinement=len(comparisons)==4 and all(r['max_total_refinement_ratio']<=1 for r in comparisons),
                 radial_tail=len(rows)==8 and all(r['radial_tail_bound']<1e-10 for r in rows),
                 omitted_face_control=len(comparisons)==4 and all(r['omitted_face_control_ratio']>1 for r in comparisons),
                 frozen_inputs=all(sha(ROOT/p)==v for p,v in inputs.items()),
                 time_budget=seconds<=600 and not deadline,
                 artifact_budget=artifact_bytes<999000000)
    artifacts = {p.name:sha(p) for p in out.iterdir() if p.is_file()}
    report = dict(inputs=inputs, artifacts=artifacts, rows=rows, comparisons=comparisons,
                  errors=errors, gates=gates, all_pass=all(gates.values()),
                  seconds=seconds, artifact_bytes_before_report=artifact_bytes,
                  workers=8, threads_per_worker=1,
                  numerical_error_certified=False, occupied_bank_boundary_term_computed=False,
                  selected_modular_residual_computed=False, full_entropy_computed=False,
                  scope='Original-source initial surface and source-free Poincare-bank half-vertex at four source/E cases.')
    record(out/'report.json', report)
    print(json.dumps({'all_pass':report['all_pass'],'gates':gates,'seconds':seconds,
                      'comparisons':comparisons}), flush=True)
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__ == '__main__':
    main()
