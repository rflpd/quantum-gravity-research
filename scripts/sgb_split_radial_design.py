"""Assemble fixed-policy radial designs with the validated native kernel."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_extended_design as base
import sgb_native_split as native
from sgb_split_product import split

ROOT = base.ROOT
INPUT = ROOT/'data/derived/sgb-split-radial-inputs-v1'
OUT = ROOT/'data/derived/sgb-split-radial-design-v1'
PARTS = None


def block(indices):
    global PARTS
    if PARTS is None:
        PARTS = split(TRANSFORM)
    return np.array([native.rows_product(EXPANDED[i], PARTS) for i in indices])


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute(n, workers):
    global EXPANDED, TRANSFORM, PARTS
    directory = INPUT/f'degree-{n}'
    inputs = json.loads((directory/'report.json').read_text())
    assert inputs['n'] == n and inputs['map_gate']['rounded']['passed']
    for name, value in inputs['hashes'].items():
        assert digest(ROOT/name) == value
    equivalence_path = ROOT/'data/derived/sgb-native-design-check-v1/report.json'
    equivalence = json.loads(equivalence_path.read_text())
    assert equivalence['passed']
    for name, value in equivalence['hashes'].items():
        assert digest(ROOT/name) == value
    old_report = json.loads((base.OLD/'report.json').read_text())
    old_path = base.OLD/'operators.npz'
    assert digest(old_path) == old_report['hashes'][str(old_path.relative_to(ROOT))]
    old, added = np.load(old_path), np.load(directory/'added.npz')
    reference_path = ROOT/'data/derived/sgb-split-design-v1/design.npz'
    reference = np.load(reference_path)
    nt = len(old_report['train'])
    p = 1+np.sqrt(1-.85**2)
    local = np.array([[m[b,c] for b,c in base.COMPONENTS] for m in old['operators'][:nt]])
    expanded = np.array([m@base.basis_jets(x,u,n,30,p) for m,(x,u) in zip(local,old['points'][:nt])])
    EXPANDED = np.concatenate((expanded, added['expanded']))
    points = np.concatenate((old['points'][:nt], added['points']))
    target = np.concatenate((np.array([[m[b,c] for b,c in base.COMPONENTS] for m in old['targets'][:nt]]), added['targets']))
    TRANSFORM = np.load(directory/'transform.npz')['rounded'].astype(np.longdouble)
    PARTS = None
    assert TRANSFORM.shape[1] == inputs['free']
    assert np.array_equal(points, reference['points'])
    scale = base.frame_scale(points,4,p)
    norms = np.array(json.loads(base.WEIGHTS.read_text())['component_norms'])
    assert np.array_equal(norms, reference['norms'])
    selected = reference['selected']
    groups = [list(range(i,min(i+16,len(points)))) for i in range(0,len(points),16)]
    products = []
    with ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context('fork')) as pool:
        for i, result in enumerate(pool.map(block,groups)):
            products.append(result)
            if (i+1)%16 == 0:
                print(f'n={n}: {i+1}/{len(groups)} blocks',flush=True)
    product = np.concatenate(products)
    weighted = product*scale.astype(np.longdouble)[:,:,None]/norms.astype(np.longdouble)[None,:,None]
    weighted = weighted.reshape(-1,TRANSFORM.shape[1])
    columns = np.sqrt(np.sum(weighted*weighted,axis=0,dtype=np.longdouble))
    rhs = target.astype(np.longdouble)*scale.astype(np.longdouble)/norms.astype(np.longdouble)
    arrays = dict(design=np.asarray(weighted/columns,dtype=float),rhs=np.asarray(rhs.ravel(),dtype=float),
                  columns=columns,selected=selected,selected_products=product[selected].copy(),points=points,norms=norms)
    assert np.array_equal(arrays['rhs'], reference['rhs'])
    assert all(np.isfinite(v).all() for v in arrays.values()) and np.min(columns)>0
    paths = [Path(__file__),Path(base.__file__),Path(native.__file__),native.LIBRARY,
             ROOT/'scripts/sgb_native_split.c',ROOT/'scripts/sgb_split_product.py',
             directory/'report.json',directory/'transform.npz',directory/'added.npz',
             base.OLD/'report.json',old_path,base.WEIGHTS,reference_path,equivalence_path]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights')]
    report = dict(n=n,lmax=30,shape=list(arrays['design'].shape),training_points=len(points),
                  reference_points_rhs_weights_exact=True,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Fixed coverage/weights, split products and extended normalization. No fit or convergence; degree-specific MP validation required.')
    return report, arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,30),required=True)
    parser.add_argument('--workers',type=int,default=16)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert 1<=args.workers<=16
    out = OUT/f'degree-{args.n}'
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    report, arrays = compute(args.n,args.workers)
    path = out/'design.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files)==set(arrays)
            assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
        report['array_sha256'] = digest(path)
        assert json.loads((out/'report.json').read_text()) == report
        print(f'n={args.n}: full reconstruction passed',flush=True)
    else:
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = digest(path)
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
