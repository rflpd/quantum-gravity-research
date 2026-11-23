"""Local tensor Wick phases and classical action sign, not loop continuation."""
import hashlib
from itertools import product
import json
import shutil
import time

import mpmath as mp
from scripts import allfield_gauge_quotient as quotient

six = quotient.six
ROOT = six.ROOT
OUTPUT = ROOT/'data/derived/allfield-wick-phases-v1/checks.json'


def phase(slot):
    name, nt, _ = slot
    return (-mp.j)**(nt+int(name in ('h0', 'p0')))


def rotate(profiles):
    return {name: {key: phase((name, *key))*value for key, value in row.items()}
            for name, row in profiles.items()}


def analytic_primitive(profiles):
    args = ('2', '.5', mp.mpf(10000000)/3, '1')
    zero = six.euclidean_primitive(*args, quotient.empty())
    real = six.euclidean_primitive(*args, {name: {key: mp.re(v) for key, v in row.items()}
                                         for name, row in profiles.items()})
    imaginary = six.euclidean_primitive(*args, {name: {key: mp.im(v) for key, v in row.items()}
                                              for name, row in profiles.items()})
    return {key: real[key]+mp.j*(imaginary[key]-zero[key]) for key in zero}


def tensor_pullback(primitive):
    result = {key: value.copy() for key, value in primitive.items()}
    for key, value in result.items():
        for indices in product(range(4), repeat=value.ndim):
            value[indices] *= (-mp.j)**indices.count(0)
    return result


def analytic_maxwell(primitive):
    g = mp.matrix(primitive['g'].tolist())
    inverse = g**-1
    field = mp.matrix((primitive['a1'].T-primitive['a1']).tolist())
    raised = inverse*field*inverse.T
    return mp.sqrt(mp.det(g))*sum(field[a, b]*raised[a, b] for a in range(4) for b in range(4))/4


def audit(family):
    with mp.workdps(60):
        profiles, _ = six.fixture(family)
        lorentzian = six.gravity.restored_primitive('2', '.5', mp.mpf(10000000)/3, '1', profiles)
        actual = analytic_primitive(rotate(profiles))
        expected = tensor_pullback(lorentzian)
        errors = {key: max(abs(v) for v in (actual[key]-expected[key]).flat)/max(
            max(abs(v) for v in expected[key].flat), mp.mpf('1e-50')) for key in actual}
        left = analytic_maxwell(actual)
        right = six.gravity.modes.maxwell_density(lorentzian, 'lorentzian')
        errors['maxwell'] = abs(left+right)/max(abs(left), abs(right), mp.mpf('1e-50'))
        return {'family': family, 'errors': {key: str(v) for key, v in errors.items()},
                'pass': max(errors.values()) < mp.mpf('1e-40')}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    previous = json.loads(quotient.OUTPUT.read_text())
    for name, expected in previous['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(previous['hashes']) | {str(quotient.OUTPUT.relative_to(ROOT)),
        'scripts/allfield_wick_phases.py', 'docs/allfield_wick_phase_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    rows = [audit(family) for family in (0, 1)]
    result = {'scope': 'Local tensor phase mapping and classical Maxwell sign only; no loop or retarded continuation',
              'hashes': hashes, 'rows': rows, 'pass': all(r['pass'] for r in rows),
              'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB cap exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({'rows': rows, 'pass': result['pass'], 'seconds': result['seconds']}, indent=2))


if __name__ == '__main__':
    main()
