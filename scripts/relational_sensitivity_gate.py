"""Conditional scalar-particle scale bound, not a neutrino likelihood."""
import json
from pathlib import Path
from scipy.constants import G, Boltzmann, hbar, c, electron_volt


def bound(energy_ev, temperature_k, duration_s):
    # Eq. 6.14 maximised over two energies <= Emax and their relative angle.
    energy = energy_ev * electron_volt
    return 2 * G * Boltzmann * temperature_k * energy**2 * duration_s / (hbar**2 * c**5)


def main():
    out = Path(__file__).resolve().parents[1] / 'data/derived/relational-sensitivity-v1'
    out.mkdir(exist_ok=False)
    temperature = 1.0
    duration = 1e7 / c
    rows = []
    for energy in (1e6, 1e12):
        rows.append(dict(energy_max_ev=energy, temperature_k=temperature,
                         duration_s=duration, exponent_upper_bound=bound(energy, temperature, duration),
                         duration_over_bath_time=duration * Boltzmann * temperature / hbar,
                         energy_over_bath_energy=energy * electron_volt / (Boltzmann * temperature)))
    result = dict(source='https://arxiv.org/pdf/2409.12790v2', equations=['6.14', '6.19', '6.21'],
                  scope='Conditional scalar ultrarelativistic Gibbs-bath model; not experimental limits',
                  mass_condition='Requires mc^2 much smaller than BOTH component energies',
                  rows=rows)
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
