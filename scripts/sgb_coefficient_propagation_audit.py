"""Propagate the two retained fit solutions through frozen holdout operators."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-fit-stage-audit-v1'
CACHE = ROOT/'data/derived/sgb-angular-density-cache-v1'
OUT = ROOT/'data/derived/sgb-coefficient-propagation-audit-v1/report.json'


def compute():
    meta = json.loads((CACHE/'report.json').read_text())
    path = CACHE/'operators.npz'
    assert hashlib.sha256(path.read_bytes()).hexdigest() == meta['hashes'][str(path.relative_to(ROOT))]
    cache = np.load(path)
    nt, ne = len(meta['train']), len(meta['test'])
    points = cache['points'][nt:]
    operators = np.array([[m[i,j] for i,j in COMPONENTS] for m in cache['operators'][nt:]])
    target = np.array([[m[i,j] for i,j in COMPONENTS] for m in cache['targets'][nt:]])
    fits = [np.load(FIT/run/'solution.npz') for run in ('run-1', 'run-2')]
    coefficients = [f['coefficients'].astype(np.longdouble) for f in fits]
    delta = coefficients[1]-coefficients[0]
    rp = 1+np.sqrt(1-.85**2)
    basis = np.array([basis_jets(x,u,26,26,rp) for x,u in points])
    scale = frame_scale(points,4,rp).astype(np.longdouble)
    assert np.finfo(np.longdouble).nmant >= 63
    residuals = [np.array([op.astype(np.longdouble)@(b.astype(np.longdouble)@c)
                           for op,b in zip(operators,basis)])-target.astype(np.longdouble)
                 for c in coefficients]
    propagated = np.array([op.astype(np.longdouble)@(b.astype(np.longdouble)@delta)
                           for op,b in zip(operators,basis)])
    observed = fits[1]['residual'][nt:].astype(np.longdouble)-fits[0]['residual'][nt:].astype(np.longdouble)
    rows = []
    for name, sl in (('interior', slice(0,ne)), ('corner', slice(ne,None))):
        scaled = abs(propagated[sl]*scale[sl])
        local, component = np.unravel_index(np.argmax(scaled), scaled.shape)
        index = int(np.arange(len(points))[sl][local])
        with mp.workdps(90):
            dm = [mp.mpf(float(fits[1]['coefficients'][k]))-mp.mpf(float(fits[0]['coefficients'][k]))
                  for k in range(len(delta))]
            jets = [mp.fsum(mp.mpf(float(row[k]))*dm[k] for k in np.flatnonzero(row))
                    for row in basis[index]]
            values = [mp.fsum(mp.mpf(float(w))*v for w,v in zip(row,jets)) for row in operators[index]]
            check = float(max(abs(mp.mpf(str(v))-a)*mp.mpf(str(s))
                              for v,a,s in zip(propagated[index],values,scale[index])))
        rows.append(dict(region=name,
                         extended_scaled_residual_max=[float(np.max(abs(r[sl]*scale[sl]))) for r in residuals],
                         propagated_max_scaled_difference=float(np.max(scaled)),
                         observed_max_scaled_difference=float(np.max(abs(observed[sl]*scale[sl]))),
                         observed_minus_propagated_max=float(np.max(abs((observed[sl]-propagated[sl])*scale[sl]))),
                         extended_subtraction_minus_direct_propagation_max=float(np.max(abs((residuals[1][sl]-residuals[0][sl]-propagated[sl])*scale[sl]))),
                         mp90_check=dict(point=index,component=list(COMPONENTS[component]),
                                         x=float(points[index,0]),u=float(points[index,1]),max_scaled_difference=check)))
    paths = [Path(__file__), CACHE/'report.json', path, FIT/'report.json']
    paths += [FIT/run/'solution.npz' for run in ('run-1','run-2')]
    paths += [ROOT/'scripts'/p for p in ('sgb_rotating_pilot.py','sgb_rotating_fit_diagnostics.py',
                                      'sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    return dict(rows=rows, longdouble_mantissa_bits=int(np.finfo(np.longdouble).nmant),
                hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Fixed binary64 cache and basis. Coefficient differences only; no refit, no corrected horizon evaluation, no model qualification.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = compute()
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Propagation audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report['rows'],indent=2))


if __name__ == '__main__':
    main()
