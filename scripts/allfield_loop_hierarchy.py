"""Arithmetic warning about independent loop and gradient expansions."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/allfield-mode-inventory-v1/checks.json'
OUTPUT = ROOT/'data/derived/allfield-loop-hierarchy-v1/checks.json'


def coefficients():
    one = -8*Fraction(-1, 30)/24
    two = Fraction(64, 81)/16
    return {'one_loop': one, 'two_loop': two, 'ratio_multiplier': two/one}


def scales(coupling, mass_radius):
    with mp.workdps(60):
        e, mu = mp.mpf(coupling), mp.mpf(mass_radius)
        if not mp.isfinite(e) or not mp.isfinite(mu) or e <= 0 or mu <= 0:
            raise ValueError('Positive finite benchmark values required')
        alpha = e**2/(4*mp.pi)
        epsilon = e**2/(16*mp.pi**2)
        delta = 1/mu**2
        ratio = mp.mpf(40)/9*alpha/mp.pi
        return {k: mp.nstr(v, 60) for k, v in {
            'coupling': e, 'mass_radius': mu, 'alpha': alpha,
            'nominal_loop_factor': epsilon, 'nominal_gradient_parameter': delta,
            'loop_over_nominal_gradient': epsilon/delta,
            'weak_B4_two_over_one_loop': ratio}.items()}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('Reserve violated')
    prior = json.loads(INPUT.read_text())
    for name, digest in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError('Mode-inventory source changed')
    fixture = prior['fixture']
    values = scales(fixture['coupling'], fixture['mass_radius'])
    rational = {k: [v.numerator, v.denominator] for k, v in coefficients().items()}
    with mp.workdps(60):
        # The second source factors the loop power out before its weak-field series.
        one_alternative = mp.zeta(4)/mp.pi**4
        one_error = abs(one_alternative-mp.mpf(1)/90)
    names = set(prior['hashes']) | {str(INPUT.relative_to(ROOT)), 'scripts/allfield_loop_hierarchy.py',
        'docs/allfield_loop_hierarchy_contract_20260924.md'}
    receipt = {'scope': 'Power-counting warning, NOT an observable remainder bound',
               'hashes': {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in sorted(names)},
               'sources': [{'url': 'https://arxiv.org/pdf/hep-th/0609065', 'version': 'v1', 'locations': ['Eq1.5', 'Eq4.1']},
                           {'url': 'https://arxiv.org/pdf/2101.10409', 'version': 'v2', 'locations': ['Eq9', 'Eq10', 'Eq32', 'AppendixVI']}],
               'coefficients': rational, 'scales': values, 'normalization_error': str(one_error),
               'arithmetic_pass': rational['ratio_multiplier'] == [40, 9] and one_error < mp.mpf('1e-55'),
               'physical_control_established': False}
    encoded = json.dumps(receipt, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('Output cap exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({'scales': values, 'arithmetic_pass': receipt['arithmetic_pass'], 'physical_control_established': False}, indent=2))


if __name__ == '__main__':
    main()
