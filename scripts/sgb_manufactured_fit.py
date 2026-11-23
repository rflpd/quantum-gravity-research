"""Known-source benchmark using the unchanged production matrix and solve."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_split_design_fit_v2 as recovery
from sgb_multiscale_design import OUT as DESIGN, ROOT
from sgb_manufactured_source_cache import OUT as SOURCE
from sgb_rotating_decay_weights import frame_scale
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-manufactured-fit-v1'
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    manifests = [DESIGN/'report.json',DESIGN/'exact-check.json',SOURCE/'report.json']
    for path in manifests:
        metadata = json.loads(path.read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert json.loads(manifests[1].read_text())['passed']
    assert json.loads(manifests[2].read_text())['passed']
    assert digest(DESIGN/'design.npz')==json.loads(manifests[0].read_text())['array_sha256']
    assert digest(SOURCE/'sources.npz')==json.loads(manifests[2].read_text())['array_sha256']
    data = np.load(DESIGN/'design.npz')
    source = np.load(SOURCE/'sources.npz')
    assert np.array_equal(data['points'],source['points'])
    targets = source['targets'].astype(float)
    rational_rounding = np.array([[float(Fraction(v)) for v in row] for row in source['exact_targets']])
    assert np.array_equal(targets,rational_rounding)
    scale = frame_scale(data['points'],4,1+np.sqrt(1-.85**2))
    rhs = np.asarray((targets.astype(np.longdouble)*scale.astype(np.longdouble)/
                      data['norms'].astype(np.longdouble)).ravel(),dtype=float)
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'rhs.npz',rhs=rhs,targets=targets)
    else:
        with np.load(OUT/'rhs.npz') as saved:
            assert np.array_equal(rhs,saved['rhs']) and np.array_equal(targets,saved['targets'])
    prefix = 'replay-' if args.verify else ''
    assert not (OUT/f'{prefix}solve.npz').exists()
    A,columns = data['design'],data['columns']
    print(f'Known-source solve {A.shape}',flush=True)
    solution,_,rank,singular = np.linalg.lstsq(A,rhs,rcond=1e-11)
    with (OUT/f'{prefix}solve.npz').open('xb') as stream:
        np.savez_compressed(stream,solution=solution,columns=columns,singular=singular)
    with ProcessPoolExecutor(max_workers=32,initializer=recovery.initialize,initargs=(solution,columns)) as pool:
        rows = list(pool.map(recovery.recover,range(1592),chunksize=16))
    precision = dict(passed=all(r['passed'] for r in rows),rows=rows,
                     eighty_mismatches=sum(not r['eighty_equal'] for r in rows))
    with (OUT/f'{prefix}recovery.json').open('x') as stream:
        stream.write(json.dumps(precision,indent=2)+'\n')
    assert precision['passed']
    # The target is used only after solving, for error measurement.
    exact = json.loads(FIELD.read_text())['parameters']
    parameters = [r['parameter'] for r in rows]
    with mp.workdps(100):
        parameter_error = mp.nstr(max(abs(mp.mpf(v)-mp.mpf(w)) for v,w in zip(parameters,exact)),40)
    paths = [Path(__file__),Path(recovery.__file__),DESIGN/'design.npz',SOURCE/'sources.npz',recovery.MAP,
             OUT/'rhs.npz',FIELD,ROOT/'scripts/sgb_rotating_decay_weights.py']+manifests
    report = dict(parameters=parameters,rank=int(rank),free=A.shape[1],
                  normalized_training_max=float(np.max(abs(A@solution-rhs))),
                  max_parameter_error=parameter_error,eighty_digit_mismatches=precision['eighty_mismatches'],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Artificial direct-source RHS,unchanged production A/map/columns/cutoff,100/120recovery70digits.Target used only for post-solve error.No field/residual benchmark acceptance or physical qualification.')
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
        print('Manufactured fit replay matches',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('parameters','hashes')},indent=2),flush=True)


if __name__=='__main__':
    main()
