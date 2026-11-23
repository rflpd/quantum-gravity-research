"""Retained solve with100/120digit recovery and recorded80digit comparison."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT/'data/derived/sgb-split-design-v1'
MAP = ROOT/'data/derived/sgb-refined-coordinate-map-v1/transform.npz'
OUT = ROOT/'data/derived/sgb-split-design-fit-v2'


def initialize(solution,columns):
    global TRANSFORM,ALPHAS
    TRANSFORM = np.load(MAP)['rounded']
    ALPHAS = {}
    for digits in (80,100,120):
        with mp.workdps(digits):
            ALPHAS[digits] = []
            for value,column in zip(solution,columns):
                n,d = column.as_integer_ratio()
                ALPHAS[digits].append(mp.mpf(float(value))/(mp.mpf(n)/d))


def recover(index):
    values = {}
    for digits in (80,100,120):
        with mp.workdps(digits):
            value = mp.fsum(mp.mpf(float(t))*a for t,a in zip(TRANSFORM[index],ALPHAS[digits]))
            values[digits] = mp.nstr(value,70)
    return dict(index=index,parameter=values[120],passed=values[100]==values[120],
                eighty_equal=values[80]==values[120],values={str(k):v for k,v in values.items()} if values[80]!=values[120] or values[100]!=values[120] else None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    gate = json.loads((DESIGN/'mp-check.json').read_text())
    assert gate['passed']
    for path,digest in gate['hashes'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest
    data = np.load(DESIGN/'design.npz')
    A,y,columns = data['design'],data['rhs'],data['columns']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    print(f'Solving frozen split design {A.shape}',flush=True)
    solution,_,rank,singular = np.linalg.lstsq(A,y,rcond=1e-11)
    solve_path = OUT/('replay-solve.npz' if args.verify else 'solve.npz')
    with solve_path.open('xb') as stream:
        np.savez_compressed(stream,solution=solution,columns=columns)
    with ProcessPoolExecutor(max_workers=16,initializer=initialize,initargs=(solution,columns)) as pool:
        rows = list(pool.map(recover,range(1592),chunksize=16))
    precision = dict(passed=all(r['passed'] for r in rows),eighty_mismatches=[r for r in rows if not r['eighty_equal']],
                     high_precision_failures=[r for r in rows if not r['passed']])
    precision_path = OUT/('replay-recovery.json' if args.verify else 'recovery.json')
    with precision_path.open('x') as stream:
        stream.write(json.dumps(precision,indent=2)+'\n')
    assert precision['passed'],'Recovery disagreement retained; do not qualify fit'
    row = dict(n=26,lmax=30,parameters=[r['parameter'] for r in rows],rank=int(rank),free=A.shape[1],condition=float(singular[0]/singular[-1]),
               normalized_training_max=float(np.max(abs(A@solution-y))))
    paths = [Path(__file__),DESIGN/'report.json',DESIGN/'mp-check.json',DESIGN/'design.npz',MAP,ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=[row],recovery_digits=[100,120],serialized_digits=70,eighty_digit_mismatches=len(precision['eighty_mismatches']),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Binary64 solve rcond1e-11, MP unscaling/recovery with exact stored extended columns.80digit disagreements retained,100/120 must agree at70digits. Not a high-precision solve or qualified metric.')
    if args.verify:
        try:
            compare(json.loads((OUT/'report.json').read_text()),report)
            failure = None
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        print('Split-fit v2 replay '+('passed' if failure is None else 'FAILED: '+failure),flush=True)
        if failure is not None:
            raise SystemExit(1)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(fit={k:v for k,v in row.items() if k!='parameters'},eighty_digit_mismatches=len(precision['eighty_mismatches'])),indent=2))


if __name__=='__main__':
    main()
