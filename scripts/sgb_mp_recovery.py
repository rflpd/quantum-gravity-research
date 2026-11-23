"""Recover native parameters at80/100digits from the frozen binary64 solve."""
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
OUT = ROOT/'data/derived/sgb-mp-recovery-v1'


def initialize():
    global T,ALPHA
    saved = np.load(SOURCE/'intermediates.npz')
    T = saved['transform']
    ALPHA = saved['solution']/saved['columns']


def recover(index):
    results = []
    for digits in (80,100):
        with mp.workdps(digits):
            value = mp.fsum(mp.mpf(float(t))*mp.mpf(float(a)) for t,a in zip(T[index],ALPHA))
            results.append(mp.nstr(value,70))
    assert results[0]==results[1]
    return results[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((SOURCE/'report.json').read_text())
    source = SOURCE/'intermediates.npz'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==metadata['array_sha256']
    initialize()
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        parameters = list(pool.map(recover,range(len(T)),chunksize=16))
    prior = np.load(source)['parameters']
    with mp.workdps(100):
        difference = max(abs(mp.mpf(v)-mp.mpf(float(w))) for v,w in zip(parameters,prior))
    paths = [Path(__file__),source,SOURCE/'report.json',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=[dict(n=26,lmax=30,parameters=parameters)],recovery_digits=[80,100],serialized_digits=70,
                  all_recovery_strings_equal=True,parameter_max_change=float(difference),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Recovery-only variant, not a refit or replay. T and alpha=solution/columns frozen binary64; no reconstruction of discarded solve precision. Decimal strings remain authoritative.')
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        print('All-parameter recovery replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))


if __name__=='__main__':
    main()
