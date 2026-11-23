#!/usr/bin/env python3
"""Classical SI interpretation of the frozen all-field benchmark."""
import hashlib
import json
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'config/discovery_research_direction_feasibility_v1.json'
FIXTURE = ROOT / 'data/derived/allfield-mode-inventory-v1/checks.json'
CONTRACT = ROOT / 'docs/allfield_physical_scale_contract_20260924.md'
OUTPUT = ROOT / 'data/derived/allfield-physical-scale-v1/checks.json'


def scales(constants, fixture):
    with mp.workdps(60):
        hbar, c, g, ev = (mp.mpf(constants[k]) for k in
                          ('hbar', 'c', 'G', 'joules_per_eV'))
        e, mu, chi, eta = (mp.mpf(fixture[k]) for k in
                            ('coupling', 'mass_radius', 'chi_h', 'eta'))
        if not all(mp.isfinite(v) and v > 0 for v in
                   (hbar, c, g, ev, e, mu, chi, eta)) or eta >= 1:
            raise ValueError('Finite positive inputs and 0 < eta < 1 required')
        planck_mass = mp.sqrt(hbar*c/g)
        planck_length = mp.sqrt(hbar*g/c**3)
        q = chi*mu**2/e
        mass_ratio = e*mp.sqrt(eta/(4*mp.pi))/(mu*chi)
        particle_mass = mass_ratio*planck_mass
        radius = mu*hbar/(particle_mass*c)
        charge_radius = mp.sqrt(4*mp.pi*q*q/eta)*planck_length
        adm_mass = (1+eta)*c*c*radius/(2*g)
        inner_radius = 4*mp.pi*q*q*planck_length**2/radius
        root_mass = (radius+inner_radius)*c*c/(2*g)
        checks = {
            'radius_routes_relative': abs(radius/charge_radius-1),
            'mass_routes_relative': abs(adm_mass/root_mass-1),
            'eta_relative': abs((4*mp.pi*q*q*(planck_length/radius)**2)/eta-1),
            'mu_relative': abs(particle_mass*c*radius/hbar/mu-1),
            'chi_relative': abs(e*q/(particle_mass*c*radius/hbar)**2/chi-1),
        }
        if any(v > mp.mpf('1e-50') for v in checks.values()):
            raise ArithmeticError('Scale reconstruction failed')
        values = {
            'canonical_charge': q, 'particle_over_unreduced_planck_mass': mass_ratio,
            'rplus_over_planck_length': radius/planck_length,
            'rplus_m': radius, 'adm_mass_kg': adm_mass,
            'particle_mass_kg': particle_mass,
            'particle_mass_GeV_c2': particle_mass*c*c/(ev*10**9),
            'frequency_Hz_at_x_0.2': mp.mpf('.2')*c/(2*mp.pi*radius),
            'frequency_Hz_at_x_0.5': mp.mpf('.5')*c/(2*mp.pi*radius),
        }
        return {'values': {k: mp.nstr(v, 55) for k, v in values.items()},
                'relative_checks': {k: mp.nstr(v, 55) for k, v in checks.items()}}


def main():
    paths = [CONFIG, FIXTURE, CONTRACT, Path(__file__),
             ROOT / 'scripts/nled_gravity_constraints.py',
             ROOT / 'scripts/research_direction_feasibility.py',
             ROOT / 'data/raw/physics-bridge-references/nled-static-v1/nomura_yoshida_soda_2004.07560v2.pdf']
    hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in paths}
    constants = json.loads(CONFIG.read_text())['constants']
    fixture = json.loads(FIXTURE.read_text())['fixture']
    receipt = {'scope': 'Classical reference scales, not measured sources or QNM predictions',
               'inputs': {'constants': constants, 'fixture': fixture},
               **scales(constants, fixture), 'hashes': hashes,
               'arithmetic_pass': True, 'physical_control_established': False,
               'empirical_source_established': False}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(receipt, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps(receipt['values'], indent=2))


if __name__ == '__main__':
    main()
