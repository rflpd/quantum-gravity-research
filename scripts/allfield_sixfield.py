"""Real Euclidean six-field inputs; not a Lorentzian continuation prescription."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_mode_inventory as inventory
from scripts import allfield_matrix_response as matrix

gravity = inventory.gravity
ROOT = inventory.ROOT
OUTPUT = ROOT/'data/derived/allfield-sixfield-v1/checks.json'


def euclidean_primitive(radius, eta, charge, theta, profiles):
    result = gravity.restored_primitive(radius, eta, charge, theta, profiles)
    # This ansatz has no h00: change only the three background g00 jet arrays.
    for name in ('g', 'g1', 'g2'):
        result[name][0, 0] *= -1
    mp.cholesky(mp.matrix(result['g'].tolist()))
    return result


def u1_profiles(scalar):
    if set(scalar) != gravity.modes.derivative_keys(4):
        raise ValueError('Gauge scalar needs complete time/radial derivatives through order four')
    result = gravity.empty_profiles()
    for nt, nr in result['p0']:
        result['p0'][nt, nr] = -scalar[nt+1, nr]
        result['p1'][nt, nr] = -scalar[nt, nr+1]
        result['s'][nt, nr] = scalar[nt, nr]
    return result


def add_profiles(left, right):
    return {name: {key: value+right[name][key] for key, value in profile.items()}
            for name, profile in left.items()}


def benchmark_jet(profiles):
    units = inventory.unit_map()
    number = lambda v: mp.mpf(v.numerator)/v.denominator
    point = euclidean_primitive('2', '.5', number(units['canonical_charge']), '1', profiles)
    for name in ('a1', 'a2', 'a3'):
        point[name] *= number(units['gauge_jet_scale'])
    return matrix.jets.covariant_jet(point, '1000')


def benchmark_density(profiles):
    values = benchmark_jet(profiles)
    return matrix.jets.renormalized_kernel(values, matrix.jets.coefficients(values), mp.mpf('.7'), 12)[0]


def fixture(family):
    conversion = mp.mpf(3)/10000000
    profiles = gravity.fixture(family)
    profiles = {name: {key: value/100/(conversion if name in ('p0', 'p1', 's') else 1)
                       for key, value in values.items()} for name, values in profiles.items()}
    scalar = {key: mp.mpf((-1)**key[0]*(1+key[0]+2*key[1]+family))/50/conversion
              for key in gravity.modes.derivative_keys(4)}
    return profiles, scalar


def task(family):
    started = time.monotonic()
    with mp.workdps(55):
        base, scalar = fixture(family)
        gauge = u1_profiles(scalar)
        shifted = add_profiles(base, gauge)
        incomplete = {name: values.copy() for name, values in gauge.items()}
        incomplete['s'] = gravity.modes.profile(3)
        wrong = add_profiles(base, incomplete)
        a, b, c = (benchmark_jet(p) for p in (base, shifted, wrong))
        errors = {}
        for key in ('F', 'D', 'H', 'R'):
            scale = max(max(abs(v) for v in a[key].flat), mp.mpf('1e-40'))
            errors[key] = max(abs(v) for v in (b[key]-a[key]).flat)/scale
        values = [benchmark_density(p) for p in (base, shifted, wrong)]
        norm = max(abs(values[0]), mp.mpf('1e-40'))
        errors['kernel'] = abs(values[1]-values[0])/norm
        errors['omission_kernel'] = abs(values[2]-values[0])/norm
        errors['omission_D'] = max(abs(v) for v in (c['D']-a['D']).flat)/max(
            max(abs(v) for v in a['D'].flat), mp.mpf('1e-40'))
        passed = all(errors[key] < mp.mpf('1e-35') for key in ('F', 'D', 'H', 'R', 'kernel'))
        passed = passed and errors['omission_kernel'] > mp.mpf('1e-4') and errors['omission_D'] > mp.mpf('1e-4')
        return {'family': family, 'kernel_values': [[mp.nstr(v.real, 50), mp.nstr(v.imag, 50)] for v in values],
                'errors': {key: str(value) for key, value in errors.items()}, 'pass': bool(passed),
                'seconds': time.monotonic()-started}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior_path = ROOT/'data/derived/allfield-electric-pilot-v1/checks.json'
    prior = json.loads(prior_path.read_text())
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    names = set(prior['hashes']) | {'scripts/allfield_sixfield.py',
        'docs/allfield_sixfield_contract_20260924.md', str(prior_path.relative_to(ROOT))}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    with get_context('spawn').Pool(2) as pool:
        rows = pool.map(task, (0, 1))
    payload = {'scope': 'Real Euclidean six-field U(1) jet and kernel check; not diffeomorphism constraint reduction',
               'hashes': hashes, 'rows': rows, 'pass': all(r['pass'] for r in rows),
               'workers': 2, 'seconds': time.monotonic()-started}
    encoded = json.dumps(payload, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB output budget exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: payload[key] for key in ('rows', 'pass', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
