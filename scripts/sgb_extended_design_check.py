"""Validate rebuilt products and final solver rows against MP references."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-extended-design-v1'
CAPTURE = ROOT/'data/derived/sgb-refined-solve-capture-v1/intermediates.npz'
REFERENCE = ROOT/'data/derived/sgb-mp-design-audit-v1/report.json'


def initialize():
    global OLD,NEW
    with np.load(CAPTURE) as data:
        OLD = {k:data[k] for k in data.files}
    with np.load(OUT/'design.npz') as data:
        NEW = {k:data[k] for k in data.files}


def check(row):
    index,k = row['index'],row['component']
    i = list(OLD['selected']).index(index)
    with mp.workdps(80):
        f = lambda v:mp.mpf(float(v))
        def wide(v):
            n,d = v.as_integer_ratio()
            return mp.mpf(n)/d
        O = list(map(f,OLD['expanded'][i,k]))
        T = OLD['transform']
        exact = [mp.fsum(o*f(t) for o,t in zip(O,T[:,j])) for j in range(T.shape[1])]
        digest = hashlib.sha256(json.dumps([mp.nstr(v,60) for v in exact]).encode()).hexdigest()
        assert digest==row['product_sha256']
        alpha = list(map(f,OLD['solution']/OLD['columns']))
        scale,norm,target = map(f,(OLD['scale'][i,k],OLD['norms'][k],OLD['target'][i,k]))
        rebuilt = list(map(wide,NEW['selected_products'][i,k]))
        product_action_error = abs(mp.fsum((v-w)*s for v,w,s in zip(rebuilt,exact,alpha))*scale)
        coefficient_error = max(abs(v-w)/(1+abs(w)) for v,w in zip(rebuilt,exact))
        solver_coeff = [s*wide(c) for s,c in zip(alpha,NEW['columns'])]
        actual = (mp.fsum(f(v)*s for v,s in zip(NEW['design'][8*index+k],solver_coeff))-f(NEW['rhs'][8*index+k]))*norm
        reference = (mp.fsum(v*s for v,s in zip(exact,alpha))-target)*scale
        final_error = abs(actual-reference)
        return dict(index=index,component=k,relative_product_entry_error=float(coefficient_error),product_action_error=float(product_action_error),
                    final_solver_action_error=float(final_error),reference_signed=mp.nstr(reference,40),rebuilt_signed=mp.nstr(actual,40),
                    passed=bool(coefficient_error<mp.mpf('1e-12') and product_action_error<mp.mpf('1e-9') and final_error<mp.mpf('1e-9')))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((OUT/'report.json').read_text())
    assert hashlib.sha256((OUT/'design.npz').read_bytes()).hexdigest()==metadata['array_sha256']
    reference = json.loads(REFERENCE.read_text())
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        rows = list(pool.map(check,reference['rows']))
    paths = [Path(__file__),OUT/'report.json',OUT/'design.npz',CAPTURE,REFERENCE,ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),gates=dict(relative_entry=1e-12,scaled_action=1e-9),
                  max_product_action_error=max(r['product_action_error'] for r in rows),max_final_solver_action_error=max(r['final_solver_action_error'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same16prescribed scalar rows, MP product fingerprints reproduced. Action gates use the frozen previous alpha to avoid comparing different fields after column rescaling. Not a full-matrix MP validation or a new solve.')
    target = OUT/'mp-check.json'
    if args.verify:
        compare(json.loads(target.read_text()),report)
        print('MP row validation replay passed')
    else:
        with target.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2))
    if not report['passed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
