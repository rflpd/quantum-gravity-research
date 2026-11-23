"""Fixed external MDEV implementation check; no spectrum or physical fit."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.tools/allantools-2024.6'))
sys.path.insert(0, str(ROOT))
import allantools
from scripts.cavity_stability_pilot import INPUT, mdev

TAUS = (1, 3, 10, 30, 50, 100, 200, 300, 1000)
RTOL = 1e-10


def compare(y, m):
    own, count = mdev(y, np.ones(len(y), dtype=bool), m)
    _, reference, _, counts = allantools.mdev(y, rate=1, data_type='freq', taus=[m])
    relative = abs(own-reference[0])/max(abs(own), 1e-300)
    return {'tau_s': m, 'own': own, 'reference': float(reference[0]),
            'windows': count, 'reference_windows': int(counts[0]),
            'relative_difference': float(relative),
            'passed': bool(relative <= RTOL and count == counts[0])}


def run():
    if allantools.__version__ != '2024.06':
        raise ValueError(f'Unexpected version: {allantools.__version__}')
    x = np.arange(8192)
    rng = np.random.default_rng(67193)
    cases = {'white': rng.normal(size=len(x)),
             'random_walk': np.cumsum(rng.normal(size=len(x))),
             'sinusoid': np.sin(2*np.pi*x/137.3), 'ramp': x.astype(float)}
    controls = {name: [compare(y, m) for m in TAUS] for name, y in cases.items()}
    body = INPUT.read_bytes()
    expected = '70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947'
    if hashlib.sha256(body).hexdigest() != expected:
        raise ValueError('Changed data')
    y = np.loadtxt(INPUT)
    edges = np.diff(np.r_[False, y != 0, False].astype(int))
    runs = list(zip(np.flatnonzero(edges == 1), np.flatnonzero(edges == -1)))
    real = []
    for m in TAUS:
        # AllanTools excludes estimates with fewer than two contributions.
        pairs = [compare(y[a:b], m) for a, b in runs if b-a >= 3*m]
        count = sum(p['windows'] for p in pairs)
        own = np.sqrt(sum(p['windows']*p['own']**2 for p in pairs)/count)
        ref = np.sqrt(sum(p['reference_windows']*p['reference']**2 for p in pairs)/count)
        real.append({'tau_s': m, 'runs_used': len(pairs), 'windows': count,
                     'one_window_runs_excluded': int(sum(b-a == 3*m-1 for a,b in runs)),
                     'own_pooled': float(own), 'reference_pooled': float(ref),
                     'max_run_relative_difference': max(p['relative_difference'] for p in pairs),
                     'passed': all(p['passed'] for p in pairs)})
    result = {'reference_version': allantools.__version__, 'rtol': RTOL,
              'input_sha256': expected, 'controls': controls, 'real_runs': real,
              'passed': all(p['passed'] for group in controls.values() for p in group)
                        and all(p['passed'] for p in real),
              'scope': 'Discrete estimator only; no counter/noise or publication reproduction',
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in [Path(__file__), ROOT/'scripts/cavity_stability_pilot.py',
                                   ROOT/'.tools/allantools-2024.6/allantools/allantools.py']}}
    out = ROOT/'data/derived/cavity-reference-check-v2'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'passed': result['passed'], 'controls': len(cases)*len(TAUS),
                      'real_runs': real}, indent=2))
    if not result['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    run()
