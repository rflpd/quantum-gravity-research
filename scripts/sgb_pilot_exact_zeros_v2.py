"""Exact pilot checks using symbolic substitution rather than compiled floats."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import sympy as s
import sgb_pilot_exact_zeros as prior

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-pilot-exact-zeros-v2'


def initialize():
    prior.initialize()
    a,r,u = prior.SYMBOLS
    sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
    fields = [s.Function('H'+str(i))(r,u) for i in range(4)]
    h = s.zeros(4)
    h[0,0] = fields[0]
    h[0,3] = h[3,0] = -2*a*r*(1-u*u)/sigma*fields[1]
    h[1,1],h[2,2] = sigma/delta*fields[2],sigma/(1-u*u)*fields[2]
    h[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*fields[3]
    symbols = s.symbols('v:24')
    orders = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    replacements = {fn.diff(r,dr,u,du):symbols[6*i+j] for i,fn in enumerate(fields) for j,(dr,du) in enumerate(orders)}
    entries = list(h)+[s.diff(v,q) for q in (r,u) for v in h]+[s.diff(v,q,w) for q in (r,u) for w in (r,u) for v in h]
    mapping = s.Matrix([v.xreplace(replacements) for v in entries]).jacobian(symbols)
    prior.MAPPING = lambda *values:mapping.subs(dict(zip(prior.SYMBOLS,values)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads(prior.SOURCE.read_text())
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=6,initializer=initialize) as pool:
        rows = list(pool.map(prior.check,source['rows']))
    paths = [Path(__file__),Path(prior.__file__),prior.SOURCE,ROOT/'scripts/sgb_exact_tangent_ricci.py',ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_fit_diagnostics.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Exact rational substitutions and tangent equations at six pilot points. Pointwise zeros only; new tangent routine still needs nonzero controls before wider adoption.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Exact zero pilot replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],counts=[len(r['checks']) for r in rows])),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
