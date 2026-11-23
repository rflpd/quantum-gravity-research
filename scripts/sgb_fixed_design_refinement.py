"""Three retained mixed-precision residual corrections on a frozen design."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-fixed-design-refinement-v1'


def wide(value):
    a,b = value.as_integer_ratio()
    return mp.mpf(a)/b


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,26,30),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    n = args.n
    design = ROOT/(f'data/derived/sgb-split-radial-design-v1/degree-{n}' if n!=26 else 'data/derived/sgb-split-design-v1')
    fit = ROOT/(f'data/derived/sgb-split-radial-fit-v1/degree-{n}' if n!=26 else 'data/derived/sgb-split-design-fit-v2')
    out = OUT/f'degree-{n}'
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for path in (design/'report.json',fit/'report.json'):
        report = json.loads(path.read_text())
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value
    assert digest(design/'design.npz')==json.loads((design/'report.json').read_text())['array_sha256']
    assert json.loads((fit/'replay.json').read_text())['passed']
    data = np.load(design/'design.npz')
    A,y = data['design'],data['rhs']
    AW,yw = A.astype(np.longdouble),y.astype(np.longdouble)
    initial = np.load(fit/'solve.npz')['solution']
    current = initial.astype(np.longdouble)
    reference = ROOT/'data/derived/sgb-mp-design-audit-v1/report.json'
    indices = [8*r['index']+r['component'] for r in json.loads(reference.read_text())['rows']]
    states,steps,corrections = [],[],[]
    for iteration in range(4):
        residual = yw-AW@current
        gradient = AW.T@residual
        errors = []
        with mp.workdps(80):
            coefficients = [wide(v) for v in current]
            for index in indices:
                exact = mp.mpf(float(y[index]))-mp.fsum(mp.mpf(float(a))*s for a,s in zip(A[index],coefficients))
                errors.append(float(abs(wide(residual[index])-exact)))
        state = dict(iteration=iteration,residual_max=float(np.max(abs(residual))),
                     residual_l2=float(np.sqrt(np.sum(residual*residual,dtype=np.longdouble))),
                     gradient_max=float(np.max(abs(gradient))),
                     change_from_initial_max=float(np.max(abs(current-initial.astype(np.longdouble)))),
                     mp_spot_residual_error=max(errors),mp_spot_indices=indices)
        states.append(state)
        steps.append(current.copy())
        print(f'n={n}: '+json.dumps(state),flush=True)
        if iteration<3:
            correction,_,rank,singular = np.linalg.lstsq(A,np.asarray(residual,dtype=float),rcond=1e-11)
            assert rank==A.shape[1]
            corrections.append(correction)
            current = current+correction.astype(np.longdouble)
    arrays = dict(solutions=np.array(steps),corrections=np.array(corrections),columns=data['columns'])
    paths = [Path(__file__),design/'report.json',design/'design.npz',fit/'report.json',fit/'replay.json',fit/'solve.npz',reference]
    report = dict(n=n,states=states,iterations=3,rcond=1e-11,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Fixed binary64 A/y, extended residual and solution accumulation, binary64 correction solves. No new physical parameters recovered, no continuum residual improvement or convergence claim. All steps retained; no best-iterate selection.')
    path = out/'states.npz'
    if args.verify:
        with np.load(path) as saved:
            assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
        report['array_sha256'] = digest(path)
        assert json.loads((out/'report.json').read_text())==report
        print('Fixed-design refinement replay passed',flush=True)
    else:
        np.savez_compressed(path,**arrays)
        report['array_sha256'] = digest(path)
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
