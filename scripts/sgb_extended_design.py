"""Rebuild complete weighted design with extended map products and scaling."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path
import numpy as np
from sgb_factored_basis import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-extended-design-v1'
OLD = ROOT/'data/derived/sgb-angular-density-cache-v1'
EXTRA = ROOT/'data/derived/sgb-factored-fit-v1'
MAP = ROOT/'data/derived/sgb-refined-coordinate-map-v1'
CAPTURE = ROOT/'data/derived/sgb-refined-solve-capture-v1'
WEIGHTS = ROOT/'data/derived/sgb-fixed-weight-angular-v1/weights.json'


def block(indices):
    return EXPANDED[indices].astype(np.longdouble)@TRANSFORM


def compute():
    global EXPANDED,TRANSFORM
    old_report = json.loads((OLD/'report.json').read_text())
    extra_report = json.loads((EXTRA/'report.json').read_text())
    map_report = json.loads((MAP/'report.json').read_text())
    for report,path in ((old_report,OLD/'operators.npz'),(extra_report,EXTRA/'added.npz')):
        assert hashlib.sha256(path.read_bytes()).hexdigest()==report['hashes'][str(path.relative_to(ROOT))]
    assert map_report['rounded']['passed']
    assert hashlib.sha256((MAP/'transform.npz').read_bytes()).hexdigest()==map_report['array_sha256']
    original,extra = np.load(OLD/'operators.npz'),np.load(EXTRA/'added.npz')
    captured = np.load(CAPTURE/'intermediates.npz')
    capture_report = json.loads((CAPTURE/'report.json').read_text())
    assert hashlib.sha256((CAPTURE/'intermediates.npz').read_bytes()).hexdigest()==capture_report['array_sha256']
    nt = len(old_report['train'])
    p = 1+np.sqrt(1-.85**2)
    local = np.array([[m[b,c] for b,c in COMPONENTS] for m in original['operators'][:nt]])
    expanded = np.array([m@basis_jets(x,u,26,30,p) for m,(x,u) in zip(local,original['points'][:nt])])
    EXPANDED = np.concatenate((expanded,extra['expanded']))
    points = np.concatenate((original['points'][:nt],extra['points']))
    target = np.concatenate((np.array([[m[b,c] for b,c in COMPONENTS] for m in original['targets'][:nt]]),extra['targets']))
    TRANSFORM = np.load(MAP/'transform.npz')['rounded'].astype(np.longdouble)
    selected = captured['selected']
    assert np.array_equal(EXPANDED[selected],captured['expanded'])
    assert np.array_equal(points[selected],captured['points'])
    scale = frame_scale(points,4,p)
    norms = np.array(json.loads(WEIGHTS.read_text())['component_norms'])
    assert np.array_equal(norms,captured['norms'])
    groups = [list(range(i,min(i+16,len(points)))) for i in range(0,len(points),16)]
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        products = []
        for i,result in enumerate(pool.map(block,groups)):
            products.append(result)
            if (i+1)%16==0:
                print(f'Extended products {i+1}/{len(groups)} blocks',flush=True)
    product = np.concatenate(products)
    spots = product[selected].copy()
    weighted = product*scale.astype(np.longdouble)[:,:,None]/norms.astype(np.longdouble)[None,:,None]
    weighted = weighted.reshape(-1,TRANSFORM.shape[1])
    columns = np.sqrt(np.sum(weighted*weighted,axis=0,dtype=np.longdouble))
    rhs = target.astype(np.longdouble)*scale.astype(np.longdouble)/norms.astype(np.longdouble)
    arrays = dict(design=np.asarray(weighted/columns,dtype=float),rhs=np.asarray(rhs.ravel(),dtype=float),columns=columns,
                  selected=selected,selected_products=spots,points=points,norms=norms)
    assert np.isfinite(arrays['design']).all() and np.isfinite(columns).all() and np.min(columns)>0
    paths = [Path(__file__),OLD/'report.json',OLD/'operators.npz',EXTRA/'report.json',EXTRA/'added.npz',MAP/'report.json',MAP/'transform.npz',CAPTURE/'report.json',CAPTURE/'intermediates.npz',WEIGHTS]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights','sgb_rotating_clustered')]
    report = dict(shape=list(arrays['design'].shape),training_points=len(points),selected_expansions_exact=True,
                  longdouble_mantissa_bits=int(np.finfo(np.longdouble).nmant),column_min=float(min(columns)),column_max=float(max(columns)),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same binary64 local expansion/map/physical weights and coverage. Extended map multiplication, scaling and column norms; rounded at normalized solver inputs. No solve; MP row validation required separately.')
    return report,arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report,arrays = compute()
    path = OUT/'design.npz'
    if args.verify:
        saved = np.load(path)
        assert all(np.array_equal(value,saved[key]) for key,value in arrays.items())
        report['array_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        compare(json.loads((OUT/'report.json').read_text()),report)
        print('Full extended design reconstruction passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
