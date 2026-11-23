"""Coverage-only design with full reconstruction of the old equation block."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_split_radial_design as prior

ROOT = prior.ROOT
BASE = prior.base
OUT = ROOT/'data/derived/sgb-multiscale-design-v1'
ADDED = ROOT/'data/derived/sgb-multiscale-expansion-v1'
REFERENCE = ROOT/'data/derived/sgb-split-design-v1'


def compute():
    manifests = [BASE.OLD/'report.json',BASE.EXTRA/'report.json',BASE.MAP/'report.json',
                 ADDED/'report.json',REFERENCE/'report.json',
                 ROOT/'data/derived/sgb-native-design-check-v1/report.json']
    reports = [json.loads(path.read_text()) for path in manifests]
    for report in reports:
        for name,value in report['hashes'].items():
            assert prior.digest(ROOT/name)==value, name
    assert reports[2]['rounded']['passed'] and reports[-1]['passed']
    for path,report in ((BASE.MAP/'transform.npz',reports[2]),
                        (ADDED/'added.npz',reports[3]),(REFERENCE/'design.npz',reports[4])):
        assert prior.digest(path)==report['array_sha256']
    original = np.load(BASE.OLD/'operators.npz')
    extra = np.load(BASE.EXTRA/'added.npz')
    new = np.load(ADDED/'added.npz')
    reference = np.load(REFERENCE/'design.npz')
    nt = len(reports[0]['train'])
    assert nt==1728
    p = 1+np.sqrt(1-.85**2)
    local = np.array([[m[b,c] for b,c in BASE.COMPONENTS] for m in original['operators'][:nt]])
    expanded = np.array([m@BASE.basis_jets(x,u,26,30,p) for m,(x,u) in zip(local,original['points'][:nt])])
    prior.EXPANDED = np.concatenate((expanded,extra['expanded'],new['expanded']))
    points = np.concatenate((original['points'][:nt],extra['points'],new['points']))
    targets = np.concatenate((np.array([[m[b,c] for b,c in BASE.COMPONENTS] for m in original['targets'][:nt]]),
                              extra['targets'],new['targets']))
    assert points.shape==(2313,2) and np.array_equal(points[:1989],reference['points'])
    assert len(set(map(tuple,points)))==len(points)
    prior.TRANSFORM = np.load(BASE.MAP/'transform.npz')['rounded'].astype(np.longdouble)
    assert prior.TRANSFORM.shape==(1592,1543)
    prior.PARTS = None
    groups = [list(range(i,min(i+16,len(points)))) for i in range(0,len(points),16)]
    products = []
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        for product in pool.map(prior.block,groups):
            products.append(product)
            if len(products)%16==0:
                print(f'Coverage design {len(products)}/{len(groups)} blocks',flush=True)
    product = np.concatenate(products)
    scale = BASE.frame_scale(points,4,p).astype(np.longdouble)
    norms = np.array(json.loads(BASE.WEIGHTS.read_text())['component_norms'])
    assert np.array_equal(norms,reference['norms'])
    weighted = (product*scale[:,:,None]/norms.astype(np.longdouble)[None,:,None]).reshape(-1,1543)
    old_columns = np.sqrt(np.sum(weighted[:1989*8]**2,axis=0,dtype=np.longdouble))
    assert np.array_equal(old_columns,reference['columns'])
    assert np.array_equal(np.asarray(weighted[:1989*8]/old_columns,dtype=float),reference['design'])
    assert np.array_equal(product[reference['selected']],reference['selected_products'])
    rhs = np.asarray((targets.astype(np.longdouble)*scale/norms.astype(np.longdouble)).ravel(),dtype=float)
    assert np.array_equal(rhs[:1989*8],reference['rhs'])
    columns = np.sqrt(np.sum(weighted**2,axis=0,dtype=np.longdouble))
    selected = np.concatenate((reference['selected'],1989+np.array([0,179,180,215,288,323])))
    arrays = dict(design=np.asarray(weighted/columns,dtype=float),rhs=rhs,columns=columns,
                  points=points,norms=norms,selected=selected,selected_products=product[selected])
    assert all(np.isfinite(v).all() for v in arrays.values()) and min(columns)>0
    paths = [Path(__file__),Path(prior.__file__),Path(BASE.__file__),Path(prior.native.__file__),prior.native.LIBRARY,
             ROOT/'scripts/sgb_native_split.c',ROOT/'scripts/sgb_split_product.py',BASE.MAP/'transform.npz',
             BASE.OLD/'operators.npz',BASE.EXTRA/'added.npz',ADDED/'added.npz',REFERENCE/'design.npz',BASE.WEIGHTS,
             ROOT/'docs/sgb_multiscale_coverage_protocol.json']+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights')]
    report = dict(n=26,lmax=30,shape=list(arrays['design'].shape),training_points=len(points),
                  original_design_columns_rhs_reconstructed_exactly=True,
                  original_selected_products_exact=True,
                  hashes={str(path.relative_to(ROOT)):prior.digest(path) for path in paths},
                  scope='Coverage-only enlarged system. Old normalized system reconstructed exactly using old column norms; new column norms use all2313points. Fixed map/component weights/split arithmetic. Adding rows changes objective. No fit; new extreme-row accuracy checks required.')
    return report,arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    report,arrays = compute()
    path = OUT/'design.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files)==set(arrays)
            for key,value in arrays.items():
                assert np.array_equal(saved[key],value), key
        report['array_sha256'] = prior.digest(path)
        assert json.loads((OUT/'report.json').read_text())==report
        print('Full coverage design reconstruction passed',flush=True)
    else:
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = prior.digest(path)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
