"""Arbitrary-precision counterfactual design stages on fixed captured rows."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-refined-solve-capture-v1'
CONTROL = ROOT/'data/derived/sgb-refined-contraction-audit-v1'
RECOVERY = ROOT/'data/derived/sgb-mp-recovery-v1/report.json'
OUT = ROOT/'data/derived/sgb-mp-design-audit-v1'


def initialize():
    global DATA,PARAMETERS
    with np.load(SOURCE/'intermediates.npz') as saved:
        DATA = {key:saved[key] for key in saved.files}
    PARAMETERS = json.loads(RECOVERY.read_text())['rows'][0]['parameters']


def audit(task):
    i,k = task
    previous = None
    for digits in (80,100):
        with mp.workdps(digits):
            f = lambda v:mp.mpf(float(v))
            O = list(map(f,DATA['expanded'][i,k]))
            T = DATA['transform']
            product = [mp.fsum(o*f(t) for o,t in zip(O,T[:,j])) for j in range(T.shape[1])]
            serialized = [mp.nstr(v,60) for v in product]
            if previous is not None:
                assert previous==serialized
            previous = serialized
            solution = list(map(f,DATA['solution']))
            columns = list(map(f,DATA['columns']))
            alpha = list(map(f,DATA['solution']/DATA['columns']))
            scale,norm,target = map(f,(DATA['scale'][i,k],DATA['norms'][k],DATA['target'][i,k]))
            emitted = (mp.fsum(f(v)*s for v,s in zip(DATA['solver_matrix'][i,k],solution))-f(DATA['solver_rhs'][i,k]))*norm
            # Counterfactual: correctly rounded map product, original scaling order.
            rounded_design = np.array([float(v) for v in product])*float(scale)/float(norm)/DATA['columns']
            product_only = (mp.fsum(f(v)*s for v,s in zip(rounded_design,solution))-f(DATA['solver_rhs'][i,k]))*norm
            exact_normalization = (mp.fsum(v*s/c for v,s,c in zip(product,solution,columns))-target)*scale
            frozen_alpha = (mp.fsum(v*s for v,s in zip(product,alpha))-target)*scale
            recovered = (mp.fsum(o*mp.mpf(p) for o,p in zip(O,PARAMETERS))-target)*scale
            assert abs(recovered-frozen_alpha)<mp.mpf('1e-55')
            stages = dict(emitted=emitted,product_only=product_only,exact_normalization=exact_normalization,frozen_alpha=frozen_alpha)
            deltas = dict(product=product_only-emitted,normalization=exact_normalization-product_only,alpha_rounding=frozen_alpha-exact_normalization)
            assert abs(sum(deltas.values())-(frozen_alpha-emitted))<mp.mpf('1e-60')
            strings = {key:mp.nstr(value,40) for key,value in {**stages,**deltas}.items()}
            if digits==80:
                first = strings
            else:
                assert first==strings
    return dict(index=int(DATA['selected'][i]),component=k,point=DATA['points'][i].tolist(),signed=strings,
                product_precision_equal=True,stages_precision_equal=True,product_sha256=hashlib.sha256(json.dumps(serialized).encode()).hexdigest())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    initialize()
    metadata = json.loads((SOURCE/'report.json').read_text())
    assert hashlib.sha256((SOURCE/'intermediates.npz').read_bytes()).hexdigest()==metadata['array_sha256']
    vectors = np.load(CONTROL/'vectors.npz')
    tasks = [(i,int(np.argmax(abs(vectors[str(index)][4])))) for i,index in enumerate(DATA['selected'])]
    tasks = sorted(set(tasks+[(i,0) for i in (0,len(DATA['selected'])//2,len(DATA['selected'])-1)]))
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        rows = []
        for row in pool.map(audit,tasks):
            rows.append(row)
            print(f'Audited point {row["index"]}, component {row["component"]}',flush=True)
    maxima = {key:max(abs(float(r['signed'][key])) for r in rows) for key in rows[0]['signed']}
    paths = [Path(__file__),SOURCE/'report.json',SOURCE/'intermediates.npz',CONTROL/'report.json',CONTROL/'vectors.npz',RECOVERY,ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,maxima=maxima,selection='Largest previous assembly-delta component at each of13captured points, plus component0 at first/middle/last capture controls.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Counterfactual stages at fixed solve, map, expanded operator, weights and columns. Product-only stage replays original scaling order after correctly rounding HP product; not a captured original intermediate. No fit or indirect solve-sensitivity claim.')
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        print('Arbitrary-precision design audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(maxima,indent=2))


if __name__=='__main__':
    main()
