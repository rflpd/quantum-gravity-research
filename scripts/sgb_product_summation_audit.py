"""Fixed-row comparison of summation methods against MP fingerprints."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_product_summation import pairwise,compensated
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
CAPTURE = ROOT/'data/derived/sgb-refined-solve-capture-v1/intermediates.npz'
REFERENCE = ROOT/'data/derived/sgb-mp-design-audit-v1/report.json'
BASE = ROOT/'data/derived/sgb-extended-design-v1'
OUT = ROOT/'data/derived/sgb-product-summation-audit-v1'


def initialize():
    global OLD,BASE_PRODUCTS
    with np.load(CAPTURE) as data:
        OLD = {key:data[key] for key in data.files}
    with np.load(BASE/'design.npz') as data:
        BASE_PRODUCTS = data['selected_products']


def audit(reference):
    i = list(OLD['selected']).index(reference['index'])
    k = reference['component']
    O,T = OLD['expanded'][i,k],OLD['transform']
    methods = dict(sequential=BASE_PRODUCTS[i,k],pairwise=pairwise(O,T),compensated=compensated(O,T))
    rows = {}
    with mp.workdps(80):
        f = lambda v:mp.mpf(float(v))
        def wide(v):
            n,d = v.as_integer_ratio()
            return mp.mpf(n)/d
        op = list(map(f,O))
        exact = [mp.fsum(o*f(t) for o,t in zip(op,T[:,j])) for j in range(T.shape[1])]
        digest = hashlib.sha256(json.dumps([mp.nstr(v,60) for v in exact]).encode()).hexdigest()
        assert digest==reference['product_sha256']
        alpha = list(map(f,OLD['solution']/OLD['columns']))
        scale = f(OLD['scale'][i,k])
        for name,values in methods.items():
            delta = [wide(v)-w for v,w in zip(values,exact)]
            relative = max(abs(v)/(1+abs(w)) for v,w in zip(delta,exact))
            action = abs(mp.fsum(v*s for v,s in zip(delta,alpha))*scale)
            worst = max(range(len(delta)),key=lambda j:abs(delta[j])/(1+abs(exact[j])))
            rows[name] = dict(relative_entry_error=float(relative),scaled_action_error=float(action),worst_column=worst,
                              worst_exact=mp.nstr(exact[worst],40),worst_error=mp.nstr(delta[worst],40),
                              passed=bool(relative<mp.mpf('1e-12') and action<mp.mpf('1e-9')))
    return dict(index=reference['index'],component=k,methods=rows),methods


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reference = json.loads(REFERENCE.read_text())
    metadata = json.loads((BASE/'report.json').read_text())
    assert hashlib.sha256((BASE/'design.npz').read_bytes()).hexdigest()==metadata['array_sha256']
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        results = list(pool.map(audit,reference['rows']))
    rows = [v[0] for v in results]
    arrays = {f'{row["index"]}-{row["component"]}-{name}':values for row,methods in results for name,values in methods.items()}
    summary = {name:dict(passed_rows=sum(row['methods'][name]['passed'] for row in rows),
                        max_relative_entry_error=max(row['methods'][name]['relative_entry_error'] for row in rows),
                        max_scaled_action_error=max(row['methods'][name]['scaled_action_error'] for row in rows)) for name in ('sequential','pairwise','compensated')}
    paths = [Path(__file__),CAPTURE,REFERENCE,BASE/'report.json',BASE/'design.npz',ROOT/'scripts/sgb_product_summation.py',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,summary=summary,gates=dict(relative_entry=1e-12,scaled_action=1e-9),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same16scalar rows, same binary64 multiplicands and fixed alpha, extended products. Only summation method changes. Not a full design, solve or global accuracy claim.')
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        saved = np.load(OUT/'products.npz')
        assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
        print('Summation audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'products.npz',**arrays)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
