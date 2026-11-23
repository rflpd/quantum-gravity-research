"""Nonzero controls for exact tangent Ricci at the same pilot coordinates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as s
import sgb_pilot_exact_zeros_v2 as setup

prior = setup.prior
ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-exact-tangent-controls-v1'


def check(row):
    x,u = row['point']
    p = 1+np.sqrt(1-.85**2)
    values = [s.Rational(float(v)) for v in (.85,p/x,u)]
    bg = [v.subs(dict(zip(prior.SYMBOLS,values))) for v in prior.EXPRESSIONS]
    mapping = np.asarray(prior.MAPPING(*values),dtype=object)
    controls = []
    with mp.workdps(120):
        for j in (12,13,14):
            result = prior.linear_ricci(bg,[s.Rational(v) for v in mapping[:,j]])
            for i,(b,c) in enumerate(prior.COMPONENTS):
                value = result[b][c]
                if value:
                    serialized = mp.nstr(mp.mpf(value.numerator)/value.denominator,75)
                    controls.append(dict(component=i,column=j,exact_rational=str(value),serialized=serialized,
                                         passed=all(serialized==row['pairs'][digits]['operator'][i][j] for digits in ('100','120'))))
    assert controls
    return dict(index=row['index'],controls=controls,passed=all(r['passed'] for r in controls))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads(prior.SOURCE.read_text())
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=6,initializer=setup.initialize) as pool:
        rows = list(pool.map(check,source['rows']))
    paths = [Path(__file__),Path(setup.__file__),Path(prior.__file__),prior.SOURCE,ROOT/'scripts/sgb_exact_tangent_ricci.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Nonzero selected components for columns12/13/14 at six pilot points compared with both complex-step precisions. Not whole operator certification or global zero proof.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Exact tangent controls replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],counts=[len(r['controls']) for r in rows])),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
