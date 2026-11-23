"""Fitted-vector actions against exact dyadic products on prescribed rows."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_radial_exact_check as prior

ROOT = prior.ROOT


def check(row):
    index,k = row['index'],row['component']
    i = list(DATA['selected']).index(index)
    integers,exponent = prior.dyadic(EXPANDED[i,k])
    values = integers@T_INT
    denominator = 1 << (exponent+T_EXP)
    previous = None
    for digits in (100,120):
        with mp.workdps(digits):
            f = lambda v:mp.mpf(float(v))
            alpha = [f(s)/prior.wide(c) for s,c in zip(SOLUTION,DATA['columns'])]
            exact = [mp.mpf(int(v))/denominator for v in values]
            scale,norm,target = f(SCALE[i,k]),f(DATA['norms'][k]),f(TARGET[i,k])
            reference = (mp.fsum(v*a for v,a in zip(exact,alpha))-target)*scale
            emitted = (mp.fsum(f(v)*f(s) for v,s in zip(DATA['design'][8*index+k],SOLUTION))-f(DATA['rhs'][8*index+k]))*norm
            product_delta = mp.fsum((prior.wide(v)-e)*a for v,e,a in zip(DATA['selected_products'][i,k],exact,alpha))*scale
            recovered = (mp.fsum(f(o)*mp.mpf(p) for o,p in zip(EXPANDED[i,k],PARAMETERS))-target)*scale
            result = dict(reference=mp.nstr(reference,40),emitted=mp.nstr(emitted,40),
                          product_delta=mp.nstr(product_delta,40),final_delta=mp.nstr(emitted-reference,40),
                          recovery_delta=mp.nstr(recovered-reference,40))
            if previous is not None:
                # Recovery truncation is far below the saved residual precision.
                assert all(previous[key]==result[key] for key in ('reference','emitted','product_delta','final_delta'))
            previous = result
    return dict(index=index,component=k,signed=result,
                passed=bool(abs(product_delta)<mp.mpf('1e-9') and abs(emitted-reference)<mp.mpf('1e-9')
                            and abs(recovered-reference)<mp.mpf('1e-9')))


def main():
    global DATA,T_INT,T_EXP,EXPANDED,SCALE,TARGET,SOLUTION,PARAMETERS
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,30),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    design = ROOT/f'data/derived/sgb-split-radial-design-v1/degree-{args.n}'
    inputs = ROOT/f'data/derived/sgb-split-radial-inputs-v1/degree-{args.n}'
    fit = ROOT/f'data/derived/sgb-split-radial-fit-v1/degree-{args.n}'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for path in (design/'report.json',design/'exact-check.json',fit/'report.json'):
        metadata = json.loads(path.read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    assert json.loads((design/'exact-check.json').read_text())['passed']
    assert json.loads((fit/'replay.json').read_text())['passed']
    with np.load(design/'design.npz') as saved:
        DATA = {k:saved[k] for k in saved.files}
    SOLUTION = np.load(fit/'solve.npz')['solution']
    PARAMETERS = json.loads((fit/'report.json').read_text())['rows'][0]['parameters']
    T_INT,T_EXP = prior.dyadic(np.load(inputs/'transform.npz')['rounded'])
    old = np.load(prior.base.OLD/'operators.npz')
    added = np.load(inputs/'added.npz')
    nt = len(json.loads((prior.base.OLD/'report.json').read_text())['train'])
    p = 1+np.sqrt(1-.85**2)
    expanded,targets = [],[]
    for index in DATA['selected']:
        if index<nt:
            local = np.array([old['operators'][index,b,c] for b,c in prior.base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@prior.base.basis_jets(x,u,args.n,30,p))
            targets.append([old['targets'][index,b,c] for b,c in prior.base.COMPONENTS])
        else:
            expanded.append(added['expanded'][index-nt])
            targets.append(added['targets'][index-nt])
    EXPANDED,TARGET = np.array(expanded),np.array(targets)
    SCALE = prior.base.frame_scale(DATA['points'][DATA['selected']],4,p)
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(check,json.loads(prior.REFERENCE.read_text())['rows']))
    paths = [Path(__file__),Path(prior.__file__),prior.REFERENCE,design/'report.json',design/'exact-check.json',
             design/'design.npz',fit/'report.json',fit/'replay.json',fit/'solve.npz']
    report = dict(n=args.n,rows=rows,passed=all(r['passed'] for r in rows),gate=1e-9,
                  maxima={key:max(abs(float(r['signed'][key])) for r in rows) for key in ('product_delta','final_delta','recovery_delta')},
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Actual fitted vectors on16prescribed stored-operator rows. Exact dyadic products,100/120 arithmetic; same physical component scaling. Not continuum residuals or convergence.')
    path = fit/'action-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Fitted action replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
