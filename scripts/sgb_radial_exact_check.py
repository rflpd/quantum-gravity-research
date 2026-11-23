"""Exact dyadic dot products for prescribed radial-design rows."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_extended_design as base

ROOT = base.ROOT
REFERENCE = ROOT/'data/derived/sgb-mp-design-audit-v1/report.json'


def dyadic(values):
    ratios = [float(v).as_integer_ratio() for v in values.flat]
    exponent = max(d.bit_length()-1 for _,d in ratios)
    integers = np.array([a << (exponent-(d.bit_length()-1)) for a,d in ratios],dtype=object)
    assert all(int(v)*d == a*(1 << exponent) for v,(a,d) in zip(integers,ratios))
    return integers.reshape(values.shape), exponent


def wide(value):
    a,b = value.as_integer_ratio()
    return mp.mpf(a)/b


def check(row):
    index,k = row['index'],row['component']
    i = list(DATA['selected']).index(index)
    operator = EXPANDED[i,k]
    integers,exponent = dyadic(operator)
    exact_int = integers@T_INT
    denominator = 1 << (exponent+T_EXP)
    spots = [0,T.shape[1]//2,T.shape[1]-1]
    for digits in (80,100):
        with mp.workdps(digits):
            for j in spots:
                direct = mp.fsum(mp.mpf(float(o))*mp.mpf(float(t)) for o,t in zip(operator,T[:,j]))
                exact = mp.mpf(int(exact_int[j]))/denominator
                assert abs(direct-exact)/(1+abs(exact)) < mp.mpf(10)**(-digits+10)
    with mp.workdps(100):
        exact = [mp.mpf(int(v))/denominator for v in exact_int]
        product_error = max(abs(wide(v)-e)/(1+abs(e)) for v,e in zip(DATA['selected_products'][i,k],exact))
        scale,norm = mp.mpf(float(SCALE[i,k])),mp.mpf(float(DATA['norms'][k]))
        normalized = [e*scale/norm/wide(c) for e,c in zip(exact,DATA['columns'])]
        emitted = DATA['design'][8*index+k]
        normalized_error = max(abs(mp.mpf(float(v))-e)/(1+abs(e)) for v,e in zip(emitted,normalized))
        # Report a worst-case action bound for unit Euclidean solver vectors.
        error_l2 = mp.sqrt(mp.fsum((mp.mpf(float(v))-e)**2 for v,e in zip(emitted,normalized)))
    fingerprint = hashlib.sha256(json.dumps([exponent+T_EXP,[str(v) for v in exact_int]]).encode()).hexdigest()
    return dict(index=index,component=k,exact_product_sha256=fingerprint,
                mp_spot_columns=spots,mp_digits=[80,100],
                relative_product_entry_error=float(product_error),
                relative_normalized_entry_error=float(normalized_error),
                unit_solver_vector_action_bound=float(error_l2),
                passed=bool(product_error<mp.mpf('1e-12') and normalized_error<mp.mpf('1e-12')))


def main():
    global DATA,EXPANDED,T,T_INT,T_EXP,SCALE
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,30),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = ROOT/f'data/derived/sgb-split-radial-design-v1/degree-{args.n}'
    inputs = ROOT/f'data/derived/sgb-split-radial-inputs-v1/degree-{args.n}'
    metadata = json.loads((out/'report.json').read_text())
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert digest(out/'design.npz')==metadata['array_sha256']
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value
    with np.load(out/'design.npz') as saved:
        DATA = {k:saved[k] for k in saved.files}
    T = np.load(inputs/'transform.npz')['rounded']
    T_INT,T_EXP = dyadic(T)
    old = np.load(base.OLD/'operators.npz')
    added = np.load(inputs/'added.npz')
    nt = len(json.loads((base.OLD/'report.json').read_text())['train'])
    p = 1+np.sqrt(1-.85**2)
    expanded = []
    for index in DATA['selected']:
        if index < nt:
            local = np.array([old['operators'][index,b,c] for b,c in base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@base.basis_jets(x,u,args.n,30,p))
        else:
            expanded.append(added['expanded'][index-nt])
    EXPANDED = np.array(expanded)
    SCALE = base.frame_scale(DATA['points'][DATA['selected']],4,p)
    tasks = json.loads(REFERENCE.read_text())['rows']
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(check,tasks))
    paths = [Path(__file__),out/'report.json',out/'design.npz',REFERENCE,Path(base.__file__)]
    report = dict(n=args.n,rows=rows,passed=all(r['passed'] for r in rows),
                  max_product_entry_error=max(r['relative_product_entry_error'] for r in rows),
                  max_normalized_entry_error=max(r['relative_normalized_entry_error'] for r in rows),
                  max_unit_action_bound=max(r['unit_solver_vector_action_bound'] for r in rows),
                  gates=dict(relative_product_entry=1e-12,relative_normalized_entry=1e-12),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Sixteen prescribed full rows by exact integer dot products; three columns per row cross-checked at80/100 digits. Normalization uses saved column scales, not independently rebuilt scales. No fitted physical action check or full-matrix certification.')
    path = out/'exact-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Exact radial check replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
