"""Full design using cached split products and batched compensated sums."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import numpy as np
import sgb_extended_design as base
from sgb_split_product import split
from sgb_rotating_clustered import compare

ROOT = base.ROOT
OUT = ROOT/'data/derived/sgb-split-design-v1'
MATRIX_PARTS = None


def rows_product(left,parts):
    ah,al = split(left)
    bh,bl = parts
    total = np.zeros((len(left),bh.shape[1]),dtype=np.longdouble)
    correction = np.zeros_like(total)
    for k in range(left.shape[1]):
        for term in (ah[:,k,None]*bh[k],ah[:,k,None]*bl[k],al[:,k,None]*bh[k],al[:,k,None]*bl[k]):
            updated = total+term
            correction += np.where(abs(total)>=abs(term),(total-updated)+term,(term-updated)+total)
            total = updated
    return total+correction


def split_block(indices):
    global MATRIX_PARTS
    if MATRIX_PARTS is None:
        MATRIX_PARTS = split(base.TRANSFORM)
    return np.array([rows_product(base.EXPANDED[i],MATRIX_PARTS) for i in indices])


def kernel_check():
    data = np.load(base.CAPTURE/'intermediates.npz')
    products = np.load(ROOT/'data/derived/sgb-split-product-audit-v1/products.npz')
    reference = json.loads((ROOT/'data/derived/sgb-mp-design-audit-v1/report.json').read_text())
    parts = split(data['transform'])
    count = 0
    for i,index in enumerate(data['selected']):
        actual = rows_product(data['expanded'][i],parts)
        for row in reference['rows']:
            if row['index']==index:
                assert np.array_equal(actual[row['component']],products[f'{index}-{row["component"]}'])
                count += 1
    assert count==16
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--kernel-check',action='store_true')
    args = parser.parse_args()
    assert np.finfo(np.longdouble).nmant>=54
    count = kernel_check()
    print(f'Batched kernel matches all{count} MP-audited products exactly',flush=True)
    if args.kernel_check:
        return
    with patch.object(base,'block',split_block):
        report,arrays = base.compute()
    report['kernel_check_rows'] = count
    report['scope'] = 'Full split-product compensated accumulation; unchanged expanded operators/map/weights/coverage and extended normalization. Final solver input binary64. No solve; final MP validation required.'
    for path in (Path(__file__),ROOT/'scripts/sgb_split_product.py',ROOT/'data/derived/sgb-split-product-audit-v1/report.json'):
        report['hashes'][str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    path = OUT/'design.npz'
    if args.verify:
        saved = np.load(path)
        assert all(np.array_equal(value,saved[key]) for key,value in arrays.items())
        report['array_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        compare(json.loads((OUT/'report.json').read_text()),report)
        print('Full split design reconstruction passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
