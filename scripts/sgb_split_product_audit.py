"""Reuse identical MP row references for split-product accumulation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_product_summation_audit as baseline
from sgb_split_product import split,product
from sgb_rotating_clustered import compare

ROOT = baseline.ROOT
OUT = ROOT/'data/derived/sgb-split-product-audit-v1'


def audit(row):
    baseline.compensated = product
    result,arrays = baseline.audit(row)
    result['methods']['split_product'] = result['methods'].pop('compensated')
    arrays['split_product'] = arrays.pop('compensated')
    return result,arrays


def identity_checks():
    values = np.array([0.,1.,-1.,np.nextafter(1.,2.),np.finfo(float).tiny,np.nextafter(0.,1.),np.finfo(float).max,-1.23456789012345])
    high,low = split(values)
    def wide(v):
        n,d = v.as_integer_ratio()
        return mp.mpf(n)/d
    with mp.workdps(800):
        for i,v in enumerate(values):
            assert wide(high[i])+wide(low[i])==mp.mpf(float(v))
            for j,w in enumerate(values):
                pieces = [high[i]*high[j],high[i]*low[j],low[i]*high[j],low[i]*low[j]]
                assert mp.fsum(wide(z) for z in pieces)==mp.mpf(float(v))*mp.mpf(float(w))
    return len(values)**2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    count = identity_checks()
    reference = json.loads(baseline.REFERENCE.read_text())
    with ProcessPoolExecutor(max_workers=16,initializer=baseline.initialize) as pool:
        results = list(pool.map(audit,reference['rows']))
    rows = [r[0] for r in results]
    arrays = {f'{row["index"]}-{row["component"]}':methods['split_product'] for row,methods in results}
    summary = dict(passed_rows=sum(r['methods']['split_product']['passed'] for r in rows),
                  max_relative_entry_error=max(r['methods']['split_product']['relative_entry_error'] for r in rows),
                  max_scaled_action_error=max(r['methods']['split_product']['scaled_action_error'] for r in rows))
    paths = [Path(__file__),Path(baseline.__file__),ROOT/'scripts/sgb_split_product.py',baseline.CAPTURE,baseline.REFERENCE,baseline.BASE/'design.npz',ROOT/'scripts/sgb_product_summation.py',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,summary=summary,exact_product_identity_cases=count,gates=dict(relative_entry=1e-12,scaled_action=1e-9),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Split products plus compensated accumulation on same16rows. Includes extreme/subnormal signed identity tests. Not full design, final normalization validation or solve.')
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        saved = np.load(OUT/'products.npz')
        assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
        print('Split-product audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'products.npz',**arrays)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
