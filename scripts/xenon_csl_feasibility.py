"""Published clamped-orbital CSL benchmark, nominal S2 response, no data fit."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import constants as sc
from scipy.integrate import quad

from xenon_s2_integrity import numeric

OCC = np.array([2, 2, 6, 2, 6, 10, 2, 6, 10, 2, 6])
RADII = np.array([.015, .064, .055, .170, .165, .149, .395, .412, .461, 1.024, 1.231])*1e-10


def atomic_factor(energy_kev, alpha=1.25):
    wave_number = energy_kev*1000*sc.e/(sc.hbar*sc.c)
    sinc = lambda r: np.sinc(wave_number*r/np.pi)
    pairs = sum(OCC[i]*OCC[j]*sinc(1.04*abs(RADII[i]-RADII[j]))
                for i in range(len(OCC)) for j in range(i))
    return (54**2+54+2*pairs-108*np.sum(OCC*sinc(RADII))
            +np.sum(OCC*(OCC-1)*sinc(alpha*RADII)))


def rate(energy_kev, ratio, alpha=1.25):
    # dGamma/dE_J converted to per keV: the energy Jacobian cancels in 1/E.
    prefactor = sc.hbar*sc.e**2/(4*np.pi**2*sc.epsilon_0*sc.c**3*sc.proton_mass**2)
    atoms_per_kg = sc.Avogadro/.131293
    return prefactor*ratio*atomic_factor(energy_kev, alpha)/energy_kev*atoms_per_kg*86400


def main():
    source = Path('data/raw/radiation-frontier-v1/xenon2026v2.pdf')
    assert hashlib.sha256(source.read_bytes()).hexdigest() == '991e1b9b76ddcd6d7b6dc4d65bdead0a224b2caec3df616507dc534756120526'
    assert OCC.sum() == 54 and abs(atomic_factor(0)) < 1e-10
    assert abs(atomic_factor(1e12)-(54**2+54)) < 1e-4
    root = Path('data/raw/xenon-s2-release-v1')
    for item in json.loads((root/'receipts.json').read_text()):
        assert hashlib.sha256((root/item['name']).read_bytes()).hexdigest() == item['sha256']
    _, response = numeric(root/'s2_response_er.csv')
    _, bins = numeric(root/'s2_binning_info.csv')
    weights = np.maximum(0, np.minimum(3000, bins[:, 2])-np.maximum(1000, bins[:, 1]))/(bins[:, 2]-bins[:, 1])
    acceptance = response[:, 3:] @ weights
    rows = []
    for alpha in (1., 1.25, 1.5):
        assert all(atomic_factor(e, alpha) >= 0 for e in np.geomspace(1, 10, 300))
        counts = 0.
        for (_, lo, hi), prob in zip(response[:, :3], acceptance):
            lo, hi = max(1., lo), min(10., hi)
            if lo < hi:
                integral, error = quad(lambda e: rate(e, .0037, alpha), lo, hi, epsabs=1e-12)
                assert error < 1e-9
                counts += 356770*prob*integral
        rows.append(dict(alpha=alpha, nominal_selected_counts_at_ratio_0_0037=counts,
                         nominal_selected_counts_at_ratio_0_01=counts*.01/.0037,
                         ratio_for_one_expected_count=.0037/counts))
    out = Path('data/derived/xenon-csl-feasibility-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Published approximate CSL model feasibility; not DP, full likelihood or new limit',
        roi_pe=[1000, 3000], included_photon_energy_kev=[1, 10], rows=rows,
        assumptions=['All photons deposit full energy locally as ER.',
                     'Piecewise-constant released response within true-energy bins.',
                     'Proton mass used for reference nucleon mass; xenon molar mass 0.131293kg/mol.',
                     'No response-nuisance propagation; alpha variation is not complete model uncertainty.',
                     'Signal below1keV and above10keV omitted; no claim of full-signal bound.',
                     'EqS1 requires r_C >= 1.15e-8m; lambda/r_C^2 given in s^-1 m^-2.'],
        search_events_read=False,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
