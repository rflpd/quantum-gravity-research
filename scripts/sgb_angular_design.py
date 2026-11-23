"""Full fixed-radial angular designs with the verified split kernel."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_split_radial_design as prior

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-angular-design-v1'


def compute(lmax):
    base = prior.base
    mapping = ROOT/f'data/derived/sgb-angular-map-v1/angular-{lmax}'
    added_dir = ROOT/f'data/derived/sgb-angular-expansion-v1/angular-{lmax}'
    equivalence_path = ROOT/'data/derived/sgb-native-design-check-v1/report.json'
    manifests = [mapping/'report.json',added_dir/'report.json',base.OLD/'report.json',equivalence_path]
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert prior.digest(ROOT/name)==value
    map_report = json.loads((mapping/'report.json').read_text())
    assert map_report['rounded']['passed']
    assert prior.digest(mapping/'transform.npz')==map_report['array_sha256']
    assert prior.digest(added_dir/'added.npz')==json.loads((added_dir/'report.json').read_text())['array_sha256']
    assert json.loads(equivalence_path.read_text())['passed']
    old,added = np.load(base.OLD/'operators.npz'),np.load(added_dir/'added.npz')
    reference_path = ROOT/'data/derived/sgb-split-design-v1/design.npz'
    reference = np.load(reference_path)
    nt = len(json.loads((base.OLD/'report.json').read_text())['train'])
    p = 1+np.sqrt(1-.85**2)
    local = np.array([[m[b,c] for b,c in base.COMPONENTS] for m in old['operators'][:nt]])
    expanded = np.array([m@base.basis_jets(x,u,26,lmax,p) for m,(x,u) in zip(local,old['points'][:nt])])
    prior.EXPANDED = np.concatenate((expanded,added['expanded']))
    prior.TRANSFORM = np.load(mapping/'transform.npz')['rounded'].astype(np.longdouble)
    prior.PARTS = None
    points = np.concatenate((old['points'][:nt],added['points']))
    target = np.concatenate((np.array([[m[b,c] for b,c in base.COMPONENTS] for m in old['targets'][:nt]]),added['targets']))
    assert np.array_equal(points,reference['points'])
    scale = base.frame_scale(points,4,p)
    norms = np.array(json.loads(base.WEIGHTS.read_text())['component_norms'])
    assert np.array_equal(norms,reference['norms'])
    groups = [list(range(i,min(i+16,len(points)))) for i in range(0,len(points),16)]
    products = []
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        for i,product in enumerate(pool.map(prior.block,groups)):
            products.append(product)
            if (i+1)%16==0:
                print(f'L={lmax}: {i+1}/{len(groups)} blocks',flush=True)
    product = np.concatenate(products)
    weighted = product*scale.astype(np.longdouble)[:,:,None]/norms.astype(np.longdouble)[None,:,None]
    weighted = weighted.reshape(-1,prior.TRANSFORM.shape[1])
    columns = np.sqrt(np.sum(weighted*weighted,axis=0,dtype=np.longdouble))
    rhs = target.astype(np.longdouble)*scale.astype(np.longdouble)/norms.astype(np.longdouble)
    selected = reference['selected']
    arrays = dict(design=np.asarray(weighted/columns,dtype=float),rhs=np.asarray(rhs.ravel(),dtype=float),
                  columns=columns,selected=selected,selected_products=product[selected].copy(),points=points,norms=norms)
    assert np.array_equal(arrays['rhs'],reference['rhs'])
    assert all(np.isfinite(v).all() for v in arrays.values()) and min(columns)>0
    paths = [Path(__file__),Path(prior.__file__),Path(base.__file__),Path(prior.native.__file__),prior.native.LIBRARY,
             ROOT/'scripts/sgb_native_split.c',ROOT/'scripts/sgb_split_product.py',mapping/'transform.npz',
             added_dir/'added.npz',base.OLD/'operators.npz',reference_path,base.WEIGHTS,ROOT/'docs/sgb_angular_test_protocol.json']+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights')]
    return dict(n=26,lmax=lmax,shape=list(arrays['design'].shape),training_points=len(points),
                reference_points_rhs_weights_exact=True,
                hashes={str(p.relative_to(ROOT)):prior.digest(p) for p in paths},
                scope='Angular degree only, fixed split product/normalization and coverage. No fit; exact row checks required.'),arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = OUT/f'angular-{args.lmax}'
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    report,arrays = compute(args.lmax)
    path = out/'design.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files)==set(arrays)
            assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
        report['array_sha256'] = prior.digest(path)
        assert json.loads((out/'report.json').read_text())==report
        print('Full angular design reconstruction passed',flush=True)
    else:
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = prior.digest(path)
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
