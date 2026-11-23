"""Three fixed projection corrections, retaining every field and boundary jet."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import lstsq
import sgb_split_design_fit_v2 as recovery
from sgb_factored_infinity import jets
from sgb_manufactured_representation import OUT as SOURCE, FIELD, ROOT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-manufactured-projection-control-v1'


def initialize(states):
    global ALPHAS
    recovery.TRANSFORM = np.load(recovery.MAP)['rounded']
    ALPHAS = []
    for state in states:
        precisions = {}
        for digits in (80,100,120):
            with mp.workdps(digits):
                precisions[digits] = [mp.mpf(v.as_integer_ratio()[0])/v.as_integer_ratio()[1] for v in state]
        ALPHAS.append(precisions)


def recover(task):
    step,index = task
    recovery.ALPHAS = ALPHAS[step]
    return dict(step=step,**recovery.recover(index))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reference = json.loads((SOURCE/'report.json').read_text())
    for name,value in reference['hashes'].items():
        assert digest(ROOT/name)==value
    assert json.loads((SOURCE/'replay.json').read_text())['passed']
    matrix = np.load(recovery.MAP)['rounded']
    captured = np.load(SOURCE/'projection.npz')
    target = captured['target'].astype(np.longdouble)
    wide = matrix.astype(np.longdouble)
    states = [captured['solution'].astype(np.longdouble)]
    corrections,ranks = [],[]
    for _ in range(3):
        residual = target-wide@states[-1]
        delta,_,rank,_ = lstsq(matrix,np.asarray(residual,dtype=float),cond=1e-11,lapack_driver='gelsy')
        corrections.append(delta)
        ranks.append(int(rank))
        states.append(states[-1]+delta.astype(np.longdouble))
    arrays = dict(states=np.array(states),corrections=np.array(corrections))
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    prefix = 'replay-' if args.verify else ''
    with (OUT/f'{prefix}states.npz').open('xb') as stream:
        np.savez_compressed(stream,**arrays)
    with ProcessPoolExecutor(max_workers=32,initializer=initialize,initargs=(arrays['states'],)) as pool:
        rows = list(pool.map(recover,[(step,i) for step in range(4) for i in range(1592)],chunksize=16))
    field = json.loads(FIELD.read_text())
    angles = sorted({r['u'] for r in field['rows']})
    steps = []
    for step in range(4):
        records = [r for r in rows if r['step']==step]
        parameters = [r['parameter'] for r in records]
        boundary = []
        for us in angles:
            pairs = {}
            for digits in (90,110):
                with mp.workdps(digits):
                    values = jets(parameters,26,30,mp.mpf(1),mp.mpf(us),mp.mpf(float(1+np.sqrt(1-.85**2))))
                    pairs[str(digits)] = [mp.nstr(v,40) for v in values]
            boundary.append(dict(u=us,pairs=pairs,passed=pairs['90']==pairs['110']))
        with mp.workdps(100):
            error = mp.nstr(max(abs(mp.mpf(a)-mp.mpf(b)) for a,b in zip(parameters,field['parameters'])),40)
        steps.append(dict(step=step,parameters=parameters,recovery=records,boundary=boundary,
                          max_coefficient_error=error,
                          boundary_maxima={label:max(abs(float(r['pairs']['110'][6*f+j])) for r in boundary for f in range(4))
                                           for j,label in enumerate(('value','r','u','rr','ru','uu'))},
                          passed=all(r['passed'] for r in records+boundary)))
    assert steps[0]['parameters']==reference['parameters']
    paths = [Path(__file__),Path(recovery.__file__),SOURCE/'report.json',SOURCE/'replay.json',SOURCE/'projection.npz',
             recovery.MAP,FIELD,ROOT/'scripts/sgb_factored_infinity.py',ROOT/'scripts/sgb_spectral_precision_audit.py']
    report = dict(steps=steps,correction_ranks=ranks,passed=all(s['passed'] for s in steps),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Three fixed residual corrections of same rounded-map projection; extended states retained and recovered exactly at100/120. All four outputs retained; no best step selected. Boundary jets at production x1,not exact Kerr root. Not source fit or physical qualification.')
    if args.verify:
        failure = None
        try:
            assert json.loads((OUT/'report.json').read_text())==report,'Report mismatch'
            with np.load(OUT/'states.npz') as saved:
                assert all(np.array_equal(v,saved[k]) for k,v in arrays.items()),'State mismatch'
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        assert failure is None,failure
        print('Projection correction replay matches',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],ranks=ranks,
                          steps=[{k:v for k,v in r.items() if k not in ('parameters','recovery','boundary')} for r in steps]),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
