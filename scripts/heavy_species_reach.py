#!/usr/bin/env python3
"""Conditional many-species envelope; no particle-spectrum inference or scan."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp

from heavy_curvature_reach import ROOT, OUTPUT, digest, finite, serial

CONFIG = ROOT/'config/discovery_heavy_species_v1.json'
CONTRACT = ROOT/'docs/heavy_species_contract_20260918.md'
CONFIG_HASH = 'e40138989fa105a933ae49e7e10bbed8e8a1345064aff2a1154ca700ba38a642'
CONTRACT_HASH = '7847253c940f53c6b6f7aed44fe519b87c638f054f2f79e99ec2c886a5ff8a1d'
SOURCE = OUTPUT/'reach_20260918T165643078214Z.json'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen collective inputs changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen collective dependency changed: {path}')
    if shutil.disk_usage(ROOT).free < config['resources']['free_disk_bytes_min']:
        raise ValueError('Disk reserve not met')
    return config


def spectrum(entries, v, config):
    v = finite(v, True)
    screens = config['screens']
    alpha, proxy, alternative = mp.mpf(0), mp.mpf(0), mp.mpf(0)
    heavy = gravity = True
    for entry in entries:
        count = entry['count']
        if type(count) is not int or count < 0:
            raise ValueError('Multiplicity must be a nonnegative integer')
        if entry['species'] not in config['species_weights']:
            raise ValueError('Unspecified species')
        u = finite(entry['u'], True)
        weight = config['species_weights'][entry['species']]
        g = count*abs(weight)*(u*v)**2/(16*mp.pi**2)
        proxy += g
        alpha += count*weight*v*v/(241920*mp.pi**2*u*u)
        alternative += mp.sign(weight)*g/(15120*u**4)
        if count:
            heavy &= u >= finite(screens['u_min'], True)
            gravity &= u*v <= finite(screens['kappa_m_max'], True)
    if not mp.almosteq(alpha, alternative, abs_eps=mp.mpf('1e-50'), rel_eps=mp.mpf('1e-50')):
        raise ValueError('Two collective coupling formulas disagree')
    flags = {'heavy_mass': bool(heavy), 'mass_below_gravity_scale': bool(gravity),
             'background_gravity_scale': bool(v <= finite(screens['v_max'], True)),
             'collective_loop_proxy': bool(proxy <= finite(screens['collective_loop_proxy_max'], True))}
    passed = all(flags.values())
    envelope = proxy/(15120*finite(screens['u_min'], True)**4)
    if heavy and abs(alpha) > envelope + mp.mpf('1e-50'):
        raise ValueError('Conditional triangle envelope failed')
    return {'alpha_formal': alpha, 'positive_loop_proxy': proxy, 'screens': flags,
            'accepted_by_selected_screens': passed,
            'alpha_within_selected_screens': alpha if passed else None,
            'absolute_alpha_envelope_using_actual_proxy': envelope if heavy else None,
            'full_theory_prediction': None}


def calculate(config, source):
    u_min = finite(config['screens']['u_min'], True)
    eta = finite(config['screens']['collective_loop_proxy_max'], True)
    alpha_bound = eta/(15120*u_min**4)
    omega = mp.mpc(*source['reference']['omega'])
    # Reuse the sensitivity allowance from the frozen single-field contract.
    parent = json.loads((ROOT/'config/discovery_heavy_curvature_v1.json').read_text())
    if digest((ROOT/'config/discovery_heavy_curvature_v1.json').read_bytes()) != source['config_sha256']:
        raise ValueError('Single-field config changed')
    padding = finite(parent['calculation']['response_component_padding'], True)
    responses = []
    for row in source['response_sources']:
        coefficient = mp.re(omega)/mp.im(omega)**2*(abs(finite(repr(row['source_row'][2])))+padding)
        responses.append({'parity': row['parity'], 'padded_absolute_rho_per_alpha': coefficient,
                          'absolute_rho_envelope': coefficient*alpha_bound,
                          'necessary_proxy_for_absolute_rho_ge_one': 15120*u_min**4/coefficient})
    controls = [{'name': row['name'], **spectrum(row['entries'], config['v_for_controls'], config)}
                for row in config['controls']]
    return {'status': 'CONDITIONAL_COLLECTIVE_REACH_COMPLETE_NOT_A_UNIVERSAL_SPECIES_BOUND',
            'absolute_alpha_envelope': alpha_bound, 'responses': responses, 'controls': controls,
            'max_absolute_rho_envelope': max(r['absolute_rho_envelope'] for r in responses),
            'unknowns': config['unknowns'],
            'decision': 'MULTIPLICITY_ALONE_DOES_NOT_RESCUE_THIS_OPERATOR_WITHIN_SELECTED_COLLECTIVE_SCREEN',
            'limitation': config['collective_screen_status']}


def timeout_handler(signum, frame):
    raise TimeoutError('Collective arithmetic wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    started = time.monotonic()
    config = load_config()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['wall_seconds_max'])
    try:
        with mp.workdps(60):
            result = calculate(config, json.loads(SOURCE.read_text()))
            result.update(config_sha256=CONFIG_HASH, contract_sha256=CONTRACT_HASH,
                          script_sha256=digest(Path(__file__).read_bytes()),
                          source_sha256=digest(SOURCE.read_bytes()),
                          elapsed_seconds=time.monotonic()-started, workers=1, new_acquisition_bytes=0)
            payload = json.dumps(serial(result), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Collective output ceiling exceeded')
        if time.monotonic()-started > config['resources']['wall_seconds_max']:
            raise TimeoutError('Collective wall ceiling exceeded')
        path = OUTPUT/f'species_{datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'bytes': path.stat().st_size, 'controls': len(result['controls']),
                          'max_absolute_rho_envelope': serial(result['max_absolute_rho_envelope']),
                          'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    finally:
        signal.alarm(0)


if __name__ == '__main__':
    main()
