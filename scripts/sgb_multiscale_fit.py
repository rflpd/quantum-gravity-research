"""Retained fixed-policy coverage solve and precision-checked recovery."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
import sgb_split_design_fit_v2 as prior
from sgb_multiscale_design import OUT as DESIGN, ROOT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-multiscale-fit-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    for name in ('report.json','exact-check.json'):
        metadata = json.loads((DESIGN/name).read_text())
        for path,value in metadata['hashes'].items():
            assert digest(ROOT/path)==value, path
    assert json.loads((DESIGN/'exact-check.json').read_text())['passed']
    assert digest(DESIGN/'design.npz')==json.loads((DESIGN/'report.json').read_text())['array_sha256']
    data = np.load(DESIGN/'design.npz')
    A,y,columns = data['design'],data['rhs'],data['columns']
    assert A.shape==(18504,1543)
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    prefix = 'replay-' if args.verify else ''
    assert not (OUT/f'{prefix}solve.npz').exists()
    print(f'Solving coverage design {A.shape}',flush=True)
    solution,_,rank,singular = np.linalg.lstsq(A,y,rcond=1e-11)
    with (OUT/f'{prefix}solve.npz').open('xb') as stream:
        np.savez_compressed(stream,solution=solution,columns=columns,singular=singular)
    print('Solve retained; recovering1592parameters',flush=True)
    with ProcessPoolExecutor(max_workers=32,initializer=prior.initialize,initargs=(solution,columns)) as pool:
        rows = list(pool.map(prior.recover,range(1592),chunksize=16))
    precision = dict(passed=all(r['passed'] for r in rows),rows=rows,
                     eighty_mismatches=[r['index'] for r in rows if not r['eighty_equal']],
                     high_precision_failures=[r['index'] for r in rows if not r['passed']])
    with (OUT/f'{prefix}recovery.json').open('x') as stream:
        stream.write(json.dumps(precision,indent=2)+'\n')
    assert precision['passed'],'Recovery disagreement retained'
    residual = A@solution-y
    row = dict(n=26,lmax=30,parameters=[r['parameter'] for r in rows],rank=int(rank),free=A.shape[1],
               condition=float(singular[0]/singular[-1]),normalized_training_max=float(np.max(abs(residual))),
               normalized_original_max=float(np.max(abs(residual[:1989*8]))),
               normalized_added_max=float(np.max(abs(residual[1989*8:]))))
    paths = [Path(__file__),Path(prior.__file__),DESIGN/'report.json',DESIGN/'exact-check.json',
             DESIGN/'design.npz',prior.MAP,ROOT/'docs/sgb_multiscale_coverage_protocol.json']
    report = dict(rows=[row],recovery_digits=[100,120],serialized_digits=70,
                  eighty_digit_mismatches=len(precision['eighty_mismatches']),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Fixed n26,L30 coverage-only binary64 solve at rcond1e-11;100/120recovery agreement at70digits. Added rows change objective. Not high-precision solve, convergence evidence or qualified metric; physical validation pending.')
    if args.verify:
        failure = None
        try:
            assert json.loads((OUT/'report.json').read_text())==report,'Report mismatch'
            assert json.loads((OUT/'recovery.json').read_text())==precision,'Recovery mismatch'
            with np.load(OUT/'solve.npz') as saved:
                for key,value in dict(solution=solution,columns=columns,singular=singular).items():
                    assert np.array_equal(saved[key],value),key
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        assert failure is None,failure
        print('Coverage fit replay passed',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(fit={k:v for k,v in row.items() if k!='parameters'},
                          eighty_digit_mismatches=report['eighty_digit_mismatches']),indent=2),flush=True)


if __name__=='__main__':
    main()
