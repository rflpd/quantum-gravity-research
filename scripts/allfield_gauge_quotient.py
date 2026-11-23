"""Exact local-jet quotient for U(1); not a dynamical constraint reduction."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_sixfield as six

ROOT = six.ROOT
OUTPUT = ROOT/'data/derived/allfield-gauge-quotient-v1/checks.json'
SLOTS = tuple((name, nt, nr) for name, order in six.gravity.FIELDS.items()
              for nt, nr in sorted(six.gravity.modes.derivative_keys(order)))
SURVIVORS = tuple(slot for slot in SLOTS if
    (slot[0] in ('h0', 'h1', 'G') and slot[1]+slot[2] <= 2)
    or (slot[0] in ('p0', 'p1') and slot[1]+slot[2] <= 2)
    or (slot[0] == 'p1' and slot[1]+slot[2] == 3 and slot[1] > 0))


def empty():
    return {name: {key: 0 for key in sorted(six.gravity.modes.derivative_keys(order))}
            for name, order in six.gravity.FIELDS.items()}


def unit(slot):
    result = empty()
    name, nt, nr = slot
    result[name][nt, nr] = 1
    return result


def coordinates(profiles):
    result = []
    for name, nt, nr in SURVIVORS:
        if name == 'p0':
            value = profiles[name][nt, nr]+profiles['s'][nt+1, nr]
        elif name == 'p1' and nt+nr <= 2:
            value = profiles[name][nt, nr]+profiles['s'][nt, nr+1]
        elif name == 'p1':
            value = profiles[name][nt, nr]-profiles['p0'][nt-1, nr+1]
        else:
            value = profiles[name][nt, nr]
        result.append(value)
    return result


def lift(values):
    if len(values) != len(SURVIVORS):
        raise ValueError('Expected33 local quotient coordinates')
    result = empty()
    for (name, nt, nr), value in zip(SURVIVORS, values, strict=True):
        result[name][nt, nr] = value
    return result


def shift(profiles, scalar):
    result = {name: row.copy() for name, row in profiles.items()}
    for nt, nr in result['p0']:
        result['p0'][nt, nr] -= scalar[nt+1, nr]
        result['p1'][nt, nr] -= scalar[nt, nr+1]
        result['s'][nt, nr] += scalar[nt, nr]
    return result


def fixing_scalar(profiles):
    scalar = {key: 0 for key in six.gravity.modes.derivative_keys(4)}
    for key, value in profiles['s'].items():
        scalar[key] = -value
    for nt, nr in profiles['p0']:
        if nt+nr == 3:
            scalar[nt+1, nr] = profiles['p0'][nt, nr]
    scalar[0, 4] = profiles['p1'][0, 3]
    return scalar


def exact_audit():
    columns = []
    for slot in SLOTS:
        basis = unit(slot)
        reduced = coordinates(basis)
        columns.append(reduced)
        transformed = shift(basis, fixing_scalar(basis))
        for nt, nr in transformed['G']:
            if nt+nr == 3:
                transformed['G'][nt, nr] = 0
        if transformed != lift(reduced):
            raise AssertionError(('Gauge decomposition failed', slot))
    for i in range(len(SURVIVORS)):
        basis = [int(j == i) for j in range(len(SURVIVORS))]
        if coordinates(lift(basis)) != basis:
            raise AssertionError('Quotient right inverse failed')
    for key in six.gravity.modes.derivative_keys(4):
        scalar = {k: int(k == key) for k in six.gravity.modes.derivative_keys(4)}
        if any(coordinates(shift(empty(), scalar))):
            raise AssertionError(('Gauge direction survived', key))
    return {'slots': [list(s) for s in SLOTS], 'survivors': [list(s) for s in SURVIVORS],
            'matrix': [list(row) for row in zip(*columns)],
            'decomposition_basis_checks': len(SLOTS), 'right_inverse_checks': len(SURVIVORS),
            'gauge_basis_checks': len(six.gravity.modes.derivative_keys(4))}


def task(family):
    with mp.workdps(55):
        profiles, _ = six.fixture(family)
        canonical = lift(coordinates(profiles))
        original, reduced = six.benchmark_jet(profiles), six.benchmark_jet(canonical)
        errors = {}
        for key in ('F', 'D', 'H', 'R'):
            scale = max(max(abs(v) for v in original[key].flat), mp.mpf('1e-40'))
            errors[key] = max(abs(v) for v in (reduced[key]-original[key]).flat)/scale
        prior = json.loads(six.OUTPUT.read_text())['rows'][family]
        reference = mp.mpc(*prior['kernel_values'][0])
        value = six.benchmark_density(canonical)
        errors['kernel'] = abs(value-reference)/max(abs(reference), mp.mpf('1e-40'))
        return {'family': family, 'kernel': [mp.nstr(value.real, 50), mp.nstr(value.imag, 50)],
                'errors': {key: str(value) for key, value in errors.items()},
                'pass': all(value < mp.mpf('1e-35') for value in errors.values())}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(six.OUTPUT.read_text())
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    names = set(prior['hashes']) | {'scripts/allfield_gauge_quotient.py',
        'docs/allfield_gauge_quotient_contract_20260924.md', str(six.OUTPUT.relative_to(ROOT))}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    algebra = exact_audit()
    started = time.monotonic()
    with get_context('spawn').Pool(2) as pool:
        rows = pool.map(task, (0, 1))
    result = {'scope': 'Local U(1) quotient only, not independent dynamical fields',
              'hashes': hashes, 'algebra': algebra, 'rows': rows,
              'pass': all(row['pass'] for row in rows), 'workers': 2, 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB budget exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in ('rows', 'pass', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
