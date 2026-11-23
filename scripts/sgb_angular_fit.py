"""Fixed-policy angular fits with retained solves and precision-checked recovery."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path
from unittest.mock import patch

import numpy as np
import sgb_split_design_fit_v2 as prior

ROOT = prior.ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    design = ROOT/f'data/derived/sgb-angular-design-v1/angular-{args.lmax}'
    mapping = ROOT/f'data/derived/sgb-angular-map-v1/angular-{args.lmax}/transform.npz'
    out = ROOT/f'data/derived/sgb-angular-fit-v1/angular-{args.lmax}'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for filename in ('report.json','exact-check.json'):
        metadata = json.loads((design/filename).read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    assert json.loads((design/'exact-check.json').read_text())['passed']
    assert digest(design/'design.npz')==json.loads((design/'report.json').read_text())['array_sha256']
    data = np.load(design/'design.npz')
    A,y,columns = data['design'],data['rhs'],data['columns']
    count = np.load(mapping)['rounded'].shape[0]
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    prefix = 'replay-' if args.verify else ''
    assert not (out/f'{prefix}solve.npz').exists()
    print(f'L={args.lmax}: solving {A.shape}',flush=True)
    solution,_,rank,singular = np.linalg.lstsq(A,y,rcond=1e-11)
    with (out/f'{prefix}solve.npz').open('xb') as stream:
        np.savez_compressed(stream,solution=solution,columns=columns,singular=singular)
    print(f'L={args.lmax}: solve retained; recovering {count} parameters',flush=True)
    with patch.object(prior,'MAP',mapping):
        with ProcessPoolExecutor(max_workers=16,initializer=prior.initialize,initargs=(solution,columns),
                                 mp_context=multiprocessing.get_context('fork')) as pool:
            rows = list(pool.map(prior.recover,range(count),chunksize=16))
    precision = dict(passed=all(r['passed'] for r in rows),eighty_mismatches=[r for r in rows if not r['eighty_equal']],
                     high_precision_failures=[r for r in rows if not r['passed']])
    with (out/f'{prefix}recovery.json').open('x') as stream:
        stream.write(json.dumps(precision,indent=2)+'\n')
    assert precision['passed'],'Recovery disagreement retained'
    row = dict(n=26,lmax=args.lmax,parameters=[r['parameter'] for r in rows],rank=int(rank),free=A.shape[1],
               condition=float(singular[0]/singular[-1]),normalized_training_max=float(np.max(abs(A@solution-y))))
    paths = [Path(__file__),Path(prior.__file__),design/'report.json',design/'exact-check.json',design/'design.npz',mapping,
             ROOT/'scripts/sgb_rotating_clustered.py',ROOT/'docs/sgb_angular_test_protocol.json']
    report = dict(rows=[row],recovery_digits=[100,120],serialized_digits=70,
                  eighty_digit_mismatches=len(precision['eighty_mismatches']),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Fixedn26 angular test, binary64 rcond1e-11 solve and100/120 parameter recovery. Prefit exact-entry gates passed; fitted actions and physical probes pending. Not qualified metric.')
    if args.verify:
        failure = None
        try:
            prior.compare(json.loads((out/'report.json').read_text()),report)
            with np.load(out/'solve.npz') as saved:
                assert np.array_equal(saved['solution'],solution)
                assert np.array_equal(saved['columns'],columns)
                assert np.array_equal(saved['singular'],singular)
        except AssertionError as exc:
            failure = str(exc) or 'Exact saved solve comparison failed'
        with (out/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        assert failure is None,failure
        print('Angular fit replay passed',flush=True)
    else:
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(fit={k:v for k,v in row.items() if k!='parameters'},
                          eighty_digit_mismatches=report['eighty_digit_mismatches']),indent=2),flush=True)


if __name__=='__main__':
    main()
