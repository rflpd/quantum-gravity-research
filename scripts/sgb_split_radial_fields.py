"""Native field/derivative resolution comparison on fixed exterior probes."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_factored_infinity import jets

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-split-radial-fields-v1'
FITS = {n:ROOT/f'data/derived/sgb-split-radial-fit-v1/degree-{n}' for n in (22,30)}
FITS[26] = ROOT/'data/derived/sgb-split-design-fit-v2'
POINTS = [(x,u) for x in (.03,.003,.0003,.239,.769,.9993) for u in (.9346353082573287,.997)]
LABELS = ('value','r','u','rr','ru','uu')


def evaluate(task):
    n,index = task
    parameters = json.loads((FITS[n]/'report.json').read_text())['rows'][0]['parameters']
    first = None
    for digits in (90,110):
        with mp.workdps(digits):
            x,u = map(mp.mpf,POINTS[index])
            p = mp.mpf(float(1+np.sqrt(1-.85**2)))
            values = [mp.nstr(v,40) for v in jets(parameters,n,30,x,u,p)]
        if first is not None:
            assert values==first
        first = values
    return dict(n=n,index=index,point=list(POINTS[index]),jets=values)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    paths = [Path(__file__),ROOT/'scripts/sgb_factored_infinity.py',ROOT/'scripts/sgb_spectral_precision_audit.py']
    for n,directory in FITS.items():
        metadata = json.loads((directory/'report.json').read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
        assert json.loads((directory/'replay.json').read_text())['passed']
        paths += [directory/'report.json',directory/'replay.json']
        if n!=26:
            assert json.loads((directory/'action-check.json').read_text())['passed']
            paths.append(directory/'action-check.json')
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=16) as pool:
        rows = list(pool.map(evaluate,[(n,i) for n in (22,26,30) for i in range(len(POINTS))]))
    lookup = {(r['n'],r['index']):r['jets'] for r in rows}
    comparisons = []
    with mp.workdps(70):
        for j,label in enumerate(LABELS):
            differences = []
            for a,b in ((22,26),(26,30)):
                differences.append(max(abs(mp.mpf(lookup[b,i][6*h+j])-mp.mpf(lookup[a,i][6*h+j]))
                                       for i in range(len(POINTS)) for h in range(4)))
            first,second = differences
            comparisons.append(dict(derivative=label,max_delta_22_26=mp.nstr(first,30),
                                    max_delta_26_30=mp.nstr(second,30),
                                    ratio=mp.nstr(second/first,30) if first else None,
                                    decreases=bool(second<first)))
    report = dict(rows=rows,comparisons=comparisons,precision_agreement=True,
                  decreases=sum(c['decreases'] for c in comparisons),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Raw uncorrected four fields and r/u derivatives on12 fixed coordinate points. Absolute sup differences per derivative across fields/points, not invariant norms or continuum convergence proof.90/110 agree at40 digits.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Native radial field replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(comparisons,indent=2),flush=True)


if __name__=='__main__':
    main()
