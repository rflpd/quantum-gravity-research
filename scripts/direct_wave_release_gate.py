"""Check published plunge release radii, not a waveform or new-physics test."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from direct_wave_plunge import constants


def radial_potential(r, a, energy, angular):
    delta = r*r - 2*r + a*a
    return (energy*(r*r+a*a)-a*angular)**2 - delta*(r*r+(angular-a*energy)**2)


def main():
    rows = []
    for spin, published in zip((.5, .6, .7, .8, .9), (1.048, 1.046, 1.044, 1.041, 1.036)):
        c = constants(spin)
        energy, angular = c['energy']*(1+1e-5), c['angular']
        # R(r)/r is cubic for a unit-mass equatorial timelike geodesic.
        roots = np.roots([energy**2-1, 2, spin**2*(energy**2-1)-angular**2,
                         2*(angular-spin*energy)**2])
        outside = [z.real for z in roots if abs(z.imag) < 1e-9 and z.real > c['rp']]
        assert len(outside) == 1
        root = brentq(radial_potential, c['ri'], 2*c['ri'],
                      args=(spin, energy, angular), xtol=1e-12)
        assert abs(root-outside[0]) < 1e-8
        ratio = root/c['ri']
        printed_radius = published*c['ri']
        implied_energy = brentq(
            lambda e: radial_potential(printed_radius, spin, e, angular),
            c['energy'], energy*1.01, xtol=1e-14)
        interior = np.linspace(c['rp']+1e-6, root-1e-6, 1000)
        assert np.all(radial_potential(interior, spin, energy, angular) > 0)
        rows.append(dict(spin=spin, energy=energy, angular=angular, release_radius=root,
                         ratio=ratio, printed_ratio=published,
                         matches_printed_rounding=bool(abs(ratio-published) <= .0005),
                         printed_radius_implied_fractional_energy_excess=implied_energy/c['energy']-1,
                         root_method_difference=float(abs(root-outside[0])),
                         potential_at_root=float(radial_potential(root, spin, energy, angular))))
    source = Path('data/raw/direct-wave-response-gate-v1/paper.html')
    report = dict(scope='Release-condition check only; no source integral or waveform computed',
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), rows=rows)
    out = Path('data/derived/direct-wave-release-gate-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
