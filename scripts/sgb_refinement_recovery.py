"""Preserve extended step3 coefficients during degree26 parameter recovery."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_split_design_fit_v2 as prior

ROOT = prior.ROOT
SOURCE = ROOT/'data/derived/sgb-fixed-design-refinement-v1/degree-26'
OUT = ROOT/'data/derived/sgb-refinement-recovery-v1'


def initialize():
    prior.TRANSFORM = np.load(prior.MAP)['rounded']
    saved = np.load(SOURCE/'states.npz')
    solution,columns = saved['solutions'][3],saved['columns']
    prior.ALPHAS = {}
    for digits in (80,100,120):
        with mp.workdps(digits):
            values = []
            for s,c in zip(solution,columns):
                sn,sd = s.as_integer_ratio()
                cn,cd = c.as_integer_ratio()
                values.append((mp.mpf(sn)/sd)/(mp.mpf(cn)/cd))
            prior.ALPHAS[digits] = values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    metadata = json.loads((SOURCE/'report.json').read_text())
    assert digest(SOURCE/'states.npz')==metadata['array_sha256']
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value
    original = json.loads((prior.OUT/'report.json').read_text())
    assert digest(prior.MAP)==original['hashes'][str(prior.MAP.relative_to(ROOT))]
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        rows = list(pool.map(prior.recover,range(1592),chunksize=16))
    precision = dict(passed=all(r['passed'] for r in rows),
                     eighty_mismatches=[r for r in rows if not r['eighty_equal']],
                     high_precision_failures=[r for r in rows if not r['passed']])
    precision_path = OUT/('replay-recovery.json' if args.verify else 'recovery.json')
    with precision_path.open('x') as stream:
        stream.write(json.dumps(precision,indent=2)+'\n')
    assert precision['passed'],'Recovery disagreement retained'
    with mp.workdps(100):
        change = max(abs(mp.mpf(r['parameter'])-mp.mpf(p)) for r,p in zip(rows,original['rows'][0]['parameters']))
    paths = [Path(__file__),Path(prior.__file__),SOURCE/'report.json',SOURCE/'states.npz',prior.MAP,prior.OUT/'report.json']
    report = dict(rows=[dict(n=26,lmax=30,parameters=[r['parameter'] for r in rows])],
                  step=3,recovery_digits=[100,120],serialized_digits=70,
                  eighty_digit_mismatches=len(precision['eighty_mismatches']),
                  max_parameter_change=mp.nstr(change,40),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Predetermined step3, exact stored extended solution/column ratios; no binary64 round-trip for solver vector. Not high-precision original solve or qualified physical improvement.')
    if args.verify:
        failure = json.loads((OUT/'report.json').read_text())!=report
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=not failure,observed=report),indent=2)+'\n')
        assert not failure
        print('Refinement recovery replay passed',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)


if __name__=='__main__':
    main()
