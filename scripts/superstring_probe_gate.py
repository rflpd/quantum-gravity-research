#!/usr/bin/env python3
"""Physical-sector and geometric checks; not a full interacting string channel."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.special import expit, loggamma
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/superstring-probe-v1'
OUT = ROOT / 'data/derived/superstring-probe-v1/report.json'
PROTOCOL = ROOT / 'docs/superstring_probe_gate_20260930.md'
PHASE = ROOT / 'data/raw/horizon-phase-v1/1512.01554v1.pdf'
PHASE_SHA = '009173611b800cb3d8cf3a2e26acff7ee24641d80b455c15b93fbed3061f2fb2'
SOURCE_IDS = ('hep-th/0012258v2', '1208.3534v2')
ENERGIES = (1.05, 1.2, 2., 4.)
LEVELS = (2, 4, 8)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    if sha(PHASE) != PHASE_SHA:
        raise ValueError('Existing phase source changed')
    records = []
    for source in SOURCE_IDS:
        filename = source.replace('/', '_')
        path, receipt = RAW / (filename+'.pdf'), RAW / (filename+'.json')
        url = 'https://arxiv.org/pdf/'+source
        if fetch and not path.exists():
            with urllib.request.urlopen(url, timeout=60) as response:
                data = response.read(5*1024**2+1)
                resolved = response.url
            if not data.startswith(b'%PDF') or len(data) > 5*1024**2:
                raise ValueError('Unexpected source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data),
                          sha256=sha(path), retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
            raise ValueError('Source payload differs from receipt')
        records.append(record)
    return dict(phase_sha256=PHASE_SHA, archived=records)


def momentum(energy):
    energy = np.asarray(energy, dtype=float)
    if np.any(~np.isfinite(energy)) or np.any(energy <= 1):
        raise ValueError('This continuum scattering sector requires finite E>1')
    return np.sqrt((energy-1)*(energy+1))


def phase(energy, k):
    if not np.isfinite(k) or k < 2 or int(k) != k:
        raise ValueError('Require integer supersymmetric level k>=2')
    return 2*loggamma(1+1j*momentum(energy)/k).imag


def amplitudes(energy):
    p = momentum(energy)
    log_in = loggamma(1-1j*energy)+loggamma(-1j*p)-2*loggamma((1-1j*energy-1j*p)/2)
    log_out = loggamma(1-1j*energy)+loggamma(1j*p)-2*loggamma((1-1j*energy+1j*p)/2)
    reflected = np.exp(log_out-log_in)
    eta = (np.cosh(np.pi*(energy-p)/2)/np.cosh(np.pi*(energy+p)/2))**2
    transmitted = energy/p*np.exp(-2*log_in.real)
    return reflected, eta, transmitted


def geometric_ode(energy, bound, rtol, atol):
    p = float(momentum(energy))

    def rhs(x, state):
        f = expit(2*x)
        return state[1], (2*f-f*f-energy**2)*state[0]

    initial = np.exp(1j*energy*bound)
    solution = solve_ivp(rhs, (-bound, bound), (initial, -1j*energy*initial),
                         method='DOP853', rtol=rtol, atol=atol)
    if not solution.success:
        raise RuntimeError(solution.message)
    u, derivative = solution.y[:, -1]
    incoming = .5*np.exp(1j*p*bound)*(u+1j*derivative/p)
    outgoing = .5*np.exp(-1j*p*bound)*(u-1j*derivative/p)
    reflected = outgoing/incoming
    eta = abs(reflected)**2
    transmitted = energy/(p*abs(incoming)**2)
    expected, _, _ = amplitudes(energy)
    return dict(energy=energy, bound=bound, rtol=rtol, atol=atol,
                R=[float(reflected.real), float(reflected.imag)],
                R_expected=[float(expected.real), float(expected.imag)],
                eta=float(eta), transmission=float(transmitted),
                complex_error=float(abs(reflected-expected)),
                conjugate_error=float(abs(reflected-expected.conjugate())),
                flux_error=float(abs(eta+transmitted-1)), evaluations=solution.nfev)


def symbolic():
    k, e, p, y = sp.symbols('k E P y', positive=True)
    half = sp.Rational(1, 2)
    j = -half+sp.I*p
    weight = half+(-e**2/4-j*(j+1))/k
    central = 3+6/k+sp.Rational(9, 2)-6/k+sp.Rational(15, 2)
    u = sp.Function('u')(y)
    phi = u/sp.sqrt(1+y*y)
    w = y*sp.sqrt(1+y*y)
    radial = sp.sqrt(1+y*y)*sp.diff(w*sp.sqrt(1+y*y)*sp.diff(phi, y), y)/w
    radial += e*e*(1+y*y)/y**2*phi
    f = y*y/(1+y*y)
    target = y*y*sp.diff(u, y, 2)+y*sp.diff(u, y)+(e*e-2*f+f*f)*u
    potential_error = sp.simplify(radial*y*y/sp.sqrt(1+y*y)-target)
    background, beta_h = sp.symbols('U beta_H', positive=True)
    alpha = sp.symbols('alpha', negative=True)
    entropy = beta_h*background+alpha*sp.log(background)
    beta = sp.diff(entropy, background)
    heat = sp.simplify(1/sp.diff(1/beta, background))
    identities = dict(central_charge=sp.simplify(central-15),
                      on_shell=sp.simplify(weight.subs(e**2, 1+4*p*p)-half),
                      massless_excess=sp.simplify(weight.subs(e, 2*p)-half-1/(4*k)),
                      radial_transform=potential_error,
                      specific_heat=sp.simplify(heat-background**2*beta**2/alpha),
                      asymptotic_temperature=sp.simplify(1-(2*k-1)/k**2-(k-1)**2/k**2))
    return dict(residuals={key: str(value) for key, value in identities.items()},
                all_zero=all(value == 0 for value in identities.values()),
                specific_heat=str(heat),
                negative_heat_condition='alpha<0 and beta_H+alpha/U>0; truncated high-energy entropy',
                horizon_potential=str(sp.limit(2*f-f*f, y, 0)),
                infinity_potential=str(sp.limit(2*f-f*f, y, sp.oo)))


def project_references(energy, signal):
    energy, signal = np.asarray(energy), np.asarray(signal)
    design = np.column_stack((np.ones_like(energy), energy, momentum(energy)))
    scaled = design/np.linalg.norm(design, axis=0)
    coeff, _, rank, singular = np.linalg.lstsq(scaled, signal, rcond=None)
    residual = signal-scaled@coeff
    return dict(rank=int(rank), condition=float(singular[0]/singular[-1]),
                residual=residual.tolist(), residual_norm=float(np.linalg.norm(residual)))


def calculate():
    metadata = sources()
    algebra = symbolic()
    rows = [geometric_ode(e, bound, rtol, atol) for e in ENERGIES
            for bound, rtol, atol in ((12., 1e-10, 1e-12), (16., 3e-12, 3e-14))]
    refinements = [float(abs(complex(*rows[i]['R'])-complex(*rows[i+1]['R'])))
                   for i in range(0, len(rows), 2)]
    modes = []
    for k in LEVELS:
        for e in ENERGIES:
            p = float(momentum(e))
            r, eta, transmission = amplitudes(e)
            factor = np.exp(1j*phase(e, k))
            modes.append(dict(k=k, energy=e, momentum=p, conformal_weight=.5+(1+p*p-e*e)/(4*k),
                              phase=float(phase(e, k)), factor_modulus_error=float(abs(abs(factor)-1)),
                              eta=float(eta), transmission=float(transmission),
                              analytic_flux_error=float(abs(eta+transmission-1)),
                              reflected_magnitude_error=float(abs(abs(r)**2-eta))))
    energies = np.array(ENERGIES)
    projections = []
    for count in (3, 4):
        e = energies[:count]
        theta = phase(e, 4)
        fit = project_references(e, theta)
        shifted = project_references(e, theta+.3-.7*e+1.1*momentum(e))
        arbitrary = project_references(e, np.array([.2, -.4, .9, .1])[:count])
        projections.append(dict(energies=e.tolist(), **fit,
                                reference_invariance_error=float(np.max(np.abs(np.array(fit['residual'])-shifted['residual']))),
                                arbitrary_phase_residual=arbitrary['residual_norm']))
    thermal = [dict(k=k, hawking_over_free_gas_hagedorn=float(np.sqrt(2*k-1)/k),
                    hawking_over_lst_hagedorn=1.,
                    canonical_stability='NOT_ESTABLISHED', instability_timescale=None) for k in LEVELS]
    checks = dict(symbolic=algebra['all_zero'],
                  potential_endpoints=algebra['horizon_potential'] == '0' and algebra['infinity_potential'] == '1',
                  complex_scattering=all(r['complex_error'] < 1e-8+1e-6*abs(complex(*r['R_expected'])) for r in rows),
                  numerical_flux=max(r['flux_error'] for r in rows) < 1e-8,
                  refinement=max(refinements) < 1e-8,
                  analytic_flux=max(r['analytic_flux_error'] for r in modes) < 1e-12,
                  shell_and_modulus=max(abs(r['conformal_weight']-.5)+r['factor_modulus_error']+r['reflected_magnitude_error'] for r in modes) < 1e-12,
                  nuisance_rank=all(r['rank'] == 3 for r in projections),
                  three_points_absorbed=projections[0]['residual_norm'] < 1e-13 and projections[0]['arbitrary_phase_residual'] < 1e-13,
                  fourth_point_residual=projections[1]['residual_norm'] > 1e-6,
                  reference_invariance=max(r['reference_invariance_error'] for r in projections) < 1e-13,
                  free_gas_temperature=all(r['hawking_over_free_gas_hagedorn'] < 1 for r in thermal))
    return dict(status='SUPERSTRING_SECTOR_AND_GEOMETRY_CHECK_NOT_FULL_CHANNEL',
                sources=metadata, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                symbolic=algebra, ode=rows, refinements=refinements, modes=modes,
                references=projections, thermal=thermal,
                acceptance=dict(asymptotic_probe='SECTOR_LEVEL_ALLOWED_NOT_FULL_BRST_CONSTRUCTION',
                                geometric_scattering='PASS' if checks['complex_scattering'] else 'FAIL',
                                exact_string_factor='IMPORTED_FROM_WORLD_SHEET_SOURCE_NOT_LOCAL_ODE',
                                global_equilibrium='NOT_ESTABLISHED_NEGATIVE_SPECIFIC_HEAT_WARNING',
                                interacting_channel='NOT_CONSTRUCTED', information_forecast='NOT_AUTHORIZED'),
                checks={key: bool(value) for key, value in checks.items()}, all_checks_pass=bool(all(checks.values())),
                limitations=['No independent proof of interacting Lorentzian string scattering or global state.',
                             'Thermodynamic high-energy result does not supply an instability growth rate.',
                             'Free-gas temperature ratios at small k do not establish a stable near-tip ensemble.',
                             'Four phase samples give a residual only against these three reference nuisances.',
                             'No new-physics discovery, real black-hole observation or many-worlds inference.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved acceptance report differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'refinements', 'references', 'acceptance')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Acceptance arithmetic failed; report retained')
