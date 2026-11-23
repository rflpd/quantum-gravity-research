"""Circular limit amplitude comparison; no correction applied to plunge outputs."""
import hashlib
import json
from pathlib import Path

import numpy as np
from pybhpt.geo import KerrGeodesic
from pybhpt.teuk import TeukolskyMode
from pybhpt.radial import RadialTeukolsky
from pybhpt.swsh import SpinWeightedSpheroidalHarmonic

from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_radial_gate import pair


def circular_coefficients(r, a, energy, angular, omega, lam, s0, s1):
    # Exact circular specialization V=sqrt(R_potential)=0 avoids subtractive
    # roundoff in a radicand that is analytically zero.
    delta = r*r-2*r+a*a
    bcap = angular-a*energy
    p = energy*(r*r+a*a)-a*angular
    cap = r*r+bcap*bcap
    tcap = a*bcap+(r*r+a*a)*p/delta
    b, k = a*omega-2, (r*r+a*a)*omega-2*a
    lang = s1+b*s0
    norm = np.sqrt(2*np.pi)*tcap
    ann0 = -cap**2/(2*norm*p*p)*((2*b-2j*a/r)*lang-lam*s0)
    amn1 = 1j*bcap*cap/(norm*p)*lang
    amn0 = amn1*(1j*k/delta+2/r)
    amm2 = bcap*bcap*s0/(2*norm)
    xi0 = -(2*k*k+2j*(r-1)*k)/delta**2+(8j*omega*r+lam+2j*a*b/r)/delta
    xi1 = (r-1-1j*k)/delta-1/r
    return dict(q0=ann0+amn0+amm2*xi0, q1=-amn1+2*amm2*xi1)


def main():
    rows = []
    for a, r in ((0., 8.), (.5, 6.), (.7, 6.), (.9, 4.)):
        geo = KerrGeodesic(a, r, 0., 1.)
        reference = TeukolskyMode(-2, 2, 2, 0, 0, geo)
        reference.solve(geo)
        omega = reference.frequency
        angular = SpinWeightedSpheroidalHarmonic(-2, 2, 2, a*omega)
        s0 = float(angular(np.pi/2)*np.sqrt(2*np.pi))
        s1 = float(angular(np.pi/2, deriv=1)*np.sqrt(2*np.pi))
        radial = RadialTeukolsky(-2, 2, 2, a, omega, np.array([r]))
        radial.solve(method='GSN')
        h, u = (radial.radialsolutions(bc)[0] for bc in ('In', 'Up'))
        dh, du = (radial.radialderivatives(bc)[0] for bc in ('In', 'Up'))
        w = (h*du-u*dh)/(r*r-2*r+a*a)
        args = (r, a, geo.orbitalenergy, geo.orbitalangularmomentum, omega,
                radial.eigenvalue, s0, s1)
        raw = apply_reduced(circular_coefficients(*args), h, dh)/w
        target = reference.amplitude('Up')
        converted = -2*np.pi*raw
        error = abs(converted-target)/abs(target)
        assert error < 1e-10
        limits = []
        for excess in (1e-8, 1e-10, 1e-12):
            generic = coefficients(r, a, geo.orbitalenergy*(1+excess), geo.orbitalangularmomentum,
                                   omega, 2, radial.eigenvalue, s0, s1)
            approximate = apply_reduced(generic, h, dh)/w
            limits.append(dict(energy_excess=excess, relative_circular_difference=float(abs(approximate-raw)/abs(raw))))
        assert all(x['relative_circular_difference'] > y['relative_circular_difference']
                   for x, y in zip(limits, limits[1:]))
        rows.append(dict(spin=a, radius=r, omega=omega, raw=pair(raw), reference=pair(target),
                         reference_over_raw=pair(target/raw), converted_relative_error=float(error),
                         generic_limit=limits))
    out = Path('data/derived/direct-wave-circular-normalization-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Circular source-convention control, not independent radial solver or plunge verification',
                  angular_conversion='library full-sphere harmonic multiplied by sqrt(2*pi)',
                  tested_amplitude_conversion='reference = -2*pi * local raw circular coefficient',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), rows=rows)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
