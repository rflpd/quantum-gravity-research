"""Exact pointwise tests of the pilot's suspected zero coefficients."""
from concurrent.futures import ProcessPoolExecutor
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import sympy as s
from sgb_exact_tangent_ricci import linear_ricci
from sgb_rotating_pilot import local_maps
from sgb_rotating_fit_diagnostics import COMPONENTS

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-multiscale-coverage-pilot-v1/report.json'
OUT = ROOT/'data/derived/sgb-pilot-exact-zeros-v1'


def initialize():
    global SYMBOLS,EXPRESSIONS,MAPPING
    a,r,u = SYMBOLS = s.symbols('a r u',real=True)
    sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
    g = s.zeros(4)
    g[0,0] = -(1-2*r/sigma)
    g[0,3] = g[3,0] = -2*a*r*(1-u*u)/sigma
    g[1,1],g[2,2] = sigma/delta,sigma/(1-u*u)
    g[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
    EXPRESSIONS = list(g)+[s.diff(v,q) for q in (r,u) for v in g]+[s.diff(v,q,w) for q in (r,u) for w in (r,u) for v in g]
    MAPPING = local_maps()[0]


def check(row):
    x,u = row['point']
    p = 1+np.sqrt(1-.85**2)
    args = [s.Rational(float(v)) for v in (.85,p/x,u)]
    bg = [v.subs(dict(zip(SYMBOLS,args))) for v in EXPRESSIONS]
    mapping = np.asarray(MAPPING(*args),dtype=object)
    assert all(s.sympify(v).is_Rational for v in bg+list(mapping.flat))
    mismatches = [(i,j) for i in range(8) for j in range(24) if row['pairs']['100']['operator'][i][j]!=row['pairs']['120']['operator'][i][j]]
    operators = {j:linear_ricci(bg,[s.Rational(v) for v in mapping[:,j]]) for j in sorted({j for _,j in mismatches})}
    checks = [dict(component=i,column=j,exact_zero=operators[j][COMPONENTS[i][0]][COMPONENTS[i][1]]==0) for i,j in mismatches]
    return dict(index=row['index'],checks=checks,passed=all(r['exact_zero'] for r in checks))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads(SOURCE.read_text())
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=6,initializer=initialize) as pool:
        rows = list(pool.map(check,source['rows']))
    paths = [Path(__file__),SOURCE,ROOT/'scripts/sgb_exact_tangent_ricci.py',ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_fit_diagnostics.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Exact rational directional derivatives at six specific pilot coordinates. Does not prove zeros at other points or global symbolic identities; tangent implementation requires nonzero controls.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],counts=[len(r['checks']) for r in rows]),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
