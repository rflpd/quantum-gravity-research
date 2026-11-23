"""Solve a validated split-product design and recover native parameters in MP."""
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
OUT = ROOT/'data/derived/sgb-split-design-fit-v1'


def init_recovery(solution,columns):
    global SOLUTION,COLUMNS,TRANSFORM
    SOLUTION,COLUMNS = solution,columns
    TRANSFORM = np.load(MAP)['rounded']


def recover(index):
    strings = []
    for digits in (80,100):
        with mp.workdps(digits):
            alpha = []
            for value,column in zip(SOLUTION,COLUMNS):
                numerator,denominator = column.as_integer_ratio()
                alpha.append(mp.mpf(float(value))/(mp.mpf(numerator)/denominator))
            value = mp.fsum(mp.mpf(float(t))*a for t,a in zip(TRANSFORM[index],alpha))
            strings.append(mp.nstr(value,70))
    assert strings[0]==strings[1]
    return strings[1]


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
    print(f'Solving frozen split design {A.shape}',flush=True)
    solution,_,rank,singular = np.linalg.lstsq(A,y,rcond=1e-11)
    with ProcessPoolExecutor(max_workers=16,initializer=init_recovery,initargs=(solution,columns)) as pool:
        parameters = list(pool.map(recover,range(1592),chunksize=16))
    row = dict(n=26,lmax=30,parameters=parameters,rank=int(rank),free=A.shape[1],condition=float(singular[0]/singular[-1]),
               normalized_training_max=float(np.max(abs(A@solution-y))))
    paths = [Path(__file__),DESIGN/'report.json',DESIGN/'mp-check.json',DESIGN/'design.npz',MAP,ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=[row],recovery_digits=[80,100],serialized_digits=70,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Binary64 solve rcond1e-11 of validated split design. MP unscaling uses exact saved extended columns and native map; strings authoritative. Not a high-precision solve, fresh residual test or convergence.')
    if args.verify:
        try:
            compare(json.loads((OUT/'report.json').read_text()),report)
            failure = None
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        np.savez_compressed(OUT/'replay-solve.npz',solution=solution,columns=columns)
        print('Split-design fit replay '+('passed' if failure is None else 'FAILED: '+failure),flush=True)
        if failure is not None:
            raise SystemExit(1)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        np.savez_compressed(OUT/'solve.npz',solution=solution,columns=columns)
    print(json.dumps({k:v for k,v in row.items() if k!='parameters'},indent=2))


if __name__=='__main__':
    main()
