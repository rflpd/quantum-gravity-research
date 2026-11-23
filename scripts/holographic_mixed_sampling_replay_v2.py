#!/usr/bin/env python3
"""Replay retained source samples/statistics without evaluating F1 again."""
import cmath
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import holographic_json_records as records

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-sampling-v3'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def scalar_logs(labels, x):
    R = math.tan(math.pi/8)
    zeta = [cmath.exp(-1-float(t)+1j*float(phi)) for t, phi in labels]
    w = [1j*(z-1)/(z+1) for z in zeta]
    eta = [(R+v)/(R-v) for v in w]
    u, theta = [math.log(abs(v)) for v in eta], [-cmath.phase(v) for v in eta]
    sigma = 2*math.atanh(float(x))
    a = [math.pi+theta[0]-1j*sigma, math.pi-theta[1]-1j*sigma, theta[2], -theta[3]]
    pairs = ((0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2))
    logs = [cmath.log(2*(math.cosh(u[i]-u[j])-cmath.cos(a[i]-a[j]))) for i, j in pairs]
    S, A, B = logs[0]+logs[1], logs[2]+logs[3], logs[4]+logs[5]
    return S-A, B-A


def main():
    r = json.loads((OUT/'report.json').read_text())
    intact = all(sha(ROOT/p) == digest for p, digest in r['inputs'].items())
    intact &= all(sha(OUT/p) == digest for p, digest in r['artifacts'].items())
    values = json.loads((OUT/'values.json').read_text())
    ids = [v['sample'] for v in values]
    decimal_match = all([float(v) for v in row[key+'_decimal']] == row[key]
                        for row in values for key in ('source', 'primary'))
    xl = math.tanh(3*math.pi)
    controlled = [.12264401624268727+xl/2*(v['source'][0]-v['primary'][0]) for v in values]
    mean = math.fsum(controlled)/len(controlled)
    variance = math.fsum((v-mean)**2 for v in controlled)/(len(controlled)-1)
    se = math.sqrt(variance/len(controlled))
    target = r['summary']['exploratory_Q1']
    error = max(abs(mean-target['mean']), abs(se-target['empirical_se']))
    with np.load(OUT/'statistics-inputs.npz') as a:
        array_error = max(abs(float(v)-w) for v, w in zip(a['controlled'], controlled))
    geometry_error = 0.
    with np.load(OUT/'samples.npz') as a:
        for index in [i for rep in range(8) for i in (rep*256, rep*256+255)]:
            lu, lv = scalar_logs(a['labels'][index], a['x'][index])
            geometry_error = max(geometry_error, abs(lu-a['LU'][index]), abs(lv-a['LV'][index]))
    gates = {'all_recorded_hashes': intact, 'exact_sample_ids': ids == list(range(2048)),
             'decimal_binary64_correspondence': decimal_match,
             'scalar_statistics': max(error, array_error) < 1e-14,
             'independent_scalar_geometry': geometry_error < 2e-12}
    receipt = {'inputs': {str(p.relative_to(ROOT)): sha(p) for p in (Path(__file__), ROOT/'scripts/holographic_json_records.py', ROOT/'docs/holographic_mixed_sampling_replay_correction_20261024.md', OUT/'report.json')},
               'gates': gates, 'all_pass': all(gates.values()), 'scalar_mean': mean, 'scalar_empirical_se': se,
               'max_statistic_difference': error, 'max_array_difference': array_error,
               'max_scalar_geometry_difference': geometry_error,
               'scope': 'Saved-observation and provenance replay; no independent F1 or sampling-coverage proof'}
    records.write(OUT/'replay-v2.json', receipt)
    records.show(receipt)
    return 0 if receipt['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
