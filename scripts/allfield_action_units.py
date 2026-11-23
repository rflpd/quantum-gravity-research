"""Reference-length and action-measure checks for the retained kernel."""
from fractions import Fraction
import hashlib
import json
import shutil
import time

import mpmath as mp
from scripts import allfield_wick_phases as wick

six = wick.six
ROOT = wick.ROOT
OUTPUT = ROOT/'data/derived/allfield-action-units-v1/checks.json'


def sector_scales(coupling=Fraction(3, 10), mu=Fraction(1000)):
    common, electromagnetic = mu**4, coupling/mu**2
    return {'metric_metric': common, 'mixed': common*electromagnetic,
            'electromagnetic_electromagnetic': common*electromagnetic**2,
            'weak_coefficient': coupling**2/mu**2}


def rescale(primitive, length, gauge_scale=1):
    return {key: value*(length**2 if key in ('g', 'g1', 'g2') else gauge_scale)
            for key, value in primitive.items()}


def relative(actual, expected):
    if abs(expected) < mp.mpf('1e-50'):
        raise ValueError('Unresolved scaling reference')
    return abs(actual-expected)/abs(expected)


def audit(family, length_text):
    with mp.workdps(60):
        length, mu, coupling = mp.mpf(length_text), mp.mpf(1000), mp.mpf('.3')
        mass = mu/length
        profiles, _ = six.fixture(family)
        primitive = six.euclidean_primitive('2', '.5', mp.mpf(10000000)/3, '1', profiles)
        canonical = six.matrix.jets.covariant_jet(primitive, 1)
        reference = six.benchmark_jet(profiles)
        physical = six.matrix.jets.covariant_jet(rescale(primitive, length, coupling/mass**2), mp.nstr(mass, 60))
        wrong = six.matrix.jets.covariant_jet(rescale(primitive, length, coupling/mu**2), mp.nstr(mass, 60))
        errors = {}
        for key in ('F', 'D', 'H', 'R'):
            norm = max(abs(v) for v in reference[key].flat)
            if norm < mp.mpf('1e-50'):
                raise ValueError('Unresolved tensor reference')
            errors[key] = max(abs(v) for v in (physical[key]-reference[key]).flat)/norm
        errors['measure'] = relative(mass**4*physical['sqrtg'], mu**4*reference['sqrtg'])
        errors['maxwell'] = relative(six.gravity.modes.maxwell_density(rescale(primitive, length)),
                                     six.gravity.modes.maxwell_density(primitive))
        kappa_bar = mp.mpf(9)/100000000000000
        errors['einstein_hilbert_magnitude'] = relative(
            physical['sqrtg']*mass**2*physical['scalar_R']/(2*length**2*kappa_bar),
            canonical['sqrtg']*canonical['scalar_R']/(2*kappa_bar))
        weak = six.matrix.jets.weak_invariants
        errors['weak_coefficient'] = relative(mu**4*reference['sqrtg']*weak(reference)['SI'],
            coupling**2/mu**2*canonical['sqrtg']*weak(canonical)['SI'])
        wrong_error = max(abs(v) for v in (wrong['F']-reference['F']).flat)/max(abs(v) for v in reference['F'].flat)
        return {'family': family, 'length': length_text, 'errors': {key: str(v) for key, v in errors.items()},
                'wrong_scale_error': str(wrong_error),
                'pass': max(errors.values()) < mp.mpf('1e-40') and wrong_error > mp.mpf('1e-4')}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(wick.OUTPUT.read_text())
    if not prior['pass']:
        raise ValueError('Prior phase checks failed')
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(prior['hashes']) | {str(wick.OUTPUT.relative_to(ROOT)),
        'scripts/allfield_action_units.py', 'docs/allfield_action_units_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    rows = [audit(family, length) for family in (0, 1) for length in ('2', '5/3')]
    result = {'scope': 'Local units and prefactor magnitudes; not a complete physical response operator',
              'hashes': hashes, 'rows': rows,
              'sector_scales_without_8pi2': {key: [v.numerator, v.denominator] for key, v in sector_scales().items()},
              'pass': all(r['pass'] for r in rows), 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB cap exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({'rows': rows, 'pass': result['pass'], 'seconds': result['seconds']}, indent=2))


if __name__ == '__main__':
    main()
