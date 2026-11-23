"""Physical-mode slot and unit audit; no loop Hessian or flux calculation."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import sys

import mpmath as mp
sys.path.insert(0, str(Path(__file__).resolve().parent))
import nled_gravity_constraints as gravity

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT/'data/derived/allfield-mode-inventory-v1/checks.json'


def unit_map(coupling=Fraction(3, 10), mass_radius=Fraction(1000),
             chi_h=Fraction(1), eta=Fraction(1, 2)):
    charge = chi_h*mass_radius**2/coupling
    return {'canonical_charge': charge, 'gauge_jet_scale': coupling/mass_radius**2,
            'kappa_squared_over_radius_squared': 2*eta/charge**2}


def pfaffian(f):
    return f[0, 1]*f[2, 3]-f[0, 2]*f[1, 3]+f[0, 3]*f[1, 2]


def inventory():
    with mp.workdps(50):
        conversion = unit_map()
        q = conversion['canonical_charge']
        q = mp.mpf(q.numerator)/q.denominator
        r, eta, theta = mp.mpf(2), mp.mpf('.5'), mp.mpf(1)
        zero = gravity.empty_profiles()
        base = gravity.restored_primitive(r, eta, q, theta, zero)
        field = base['a1'].T-base['a1']
        rows = []
        for name in gravity.FIELDS:
            for nt, nr in sorted(zero[name]):
                profile = {key: value.copy() for key, value in zero.items()}
                profile[name][nt, nr] = mp.mpf(1)
                varied = gravity.restored_primitive(r, eta, q, theta, profile)
                direction = {key: varied[key]-base[key] for key in base}
                support = {key: int(sum(value != 0 for value in array.flat))
                           for key, array in direction.items()}
                df = direction['a1'].T-direction['a1']
                linear = (pfaffian(field+df)-pfaffian(field-df))/2
                rows.append({'field': name, 'nt': nt, 'nr': nr, 'support': support,
                             'pfaffian_linear': mp.nstr(linear, 45)})
        return {'scope': 'Lorentzian primitive support and coordinate F rank; no Euclidean continuation',
                'fixture': {'radius': '2', 'eta': '.5', 'theta': '1',
                            'coupling': '.3', 'mass_radius': '1000', 'chi_h': '1'},
                'unit_map': {key: [value.numerator, value.denominator]
                             for key, value in conversion.items()}, 'rows': rows,
                'declared_slots': len(rows),
                'active_slots': sum(any(row['support'].values()) for row in rows),
                'rank_changing_slots': [[row['field'], row['nt'], row['nr']] for row in rows
                                        if abs(mp.mpf(row['pfaffian_linear'])) > mp.mpf('1e-40')]}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    result = inventory()
    names = ['scripts/allfield_mode_inventory.py', 'scripts/nled_gravity_constraints.py',
             'scripts/nled_mode_projection.py', 'scripts/nled_jet_response.py',
             'docs/bh_absorption_gate_scope_20260924.md',
             'docs/allfield_mode_inventory_contract_20260924.md']
    result['hashes'] = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode('utf-8')) > 1024**2:
        raise RuntimeError('1MiB output budget violated')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in
                      ('unit_map', 'declared_slots', 'active_slots', 'rank_changing_slots')}, indent=2))


if __name__ == '__main__':
    main()
