"""Representation diagnostic retaining the exact target and projected field."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import lstsq
import sgb_split_design_fit_v2 as recovery
from sgb_factored_infinity import jets
from sgb_split_radial_design import digest

ROOT = recovery.ROOT
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'
OUT = ROOT/'data/derived/sgb-manufactured-representation-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    field = json.loads(FIELD.read_text())
    metadata = json.loads((recovery.MAP.parent/'report.json').read_text())
    for report in (field,metadata):
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value
    assert field['passed'] and metadata['rounded']['passed']
    assert digest(recovery.MAP)==metadata['array_sha256']
    transform = np.load(recovery.MAP)['rounded']
    target = np.array([float(mp.mpf(v)) for v in field['parameters']])
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    prefix = 'replay-' if args.verify else ''
    assert not (OUT/f'{prefix}projection.npz').exists()
    solution,_,rank,_ = lstsq(transform,target,cond=1e-11,lapack_driver='gelsy')
    with (OUT/f'{prefix}projection.npz').open('xb') as stream:
        np.savez_compressed(stream,solution=solution,target=target)
    with ProcessPoolExecutor(max_workers=32,initializer=recovery.initialize,
                             initargs=(solution,np.ones(len(solution),dtype=np.longdouble))) as pool:
        recovered = list(pool.map(recovery.recover,range(len(target)),chunksize=16))
    parameters = [r['parameter'] for r in recovered]
    records = []
    p0 = float(1+np.sqrt(1-.85**2))
    for row in field['rows']:
        pairs = {}
        for digits in (90,110):
            with mp.workdps(digits):
                x,u,p = mp.mpf(row['x']),mp.mpf(row['u']),mp.mpf(p0)
                projected = jets(parameters,26,30,x,u,p)
                exact = jets(field['parameters'],26,30,x,u,p)
                pairs[str(digits)] = dict(projected=[mp.nstr(v,40) for v in projected],
                                          exact=[mp.nstr(v,40) for v in exact])
        records.append(dict(x=row['x'],u=row['u'],pairs=pairs,precision_equal=pairs['90']==pairs['110']))
    with mp.workdps(100):
        coefficient_error = max(abs(mp.mpf(a)-mp.mpf(b)) for a,b in zip(parameters,field['parameters']))
        differences = {name:mp.nstr(max(abs(mp.mpf(r['pairs']['110']['projected'][6*f+j])-
                                            mp.mpf(r['pairs']['110']['exact'][6*f+j])) for r in records for f in range(4)),30)
                       for j,name in enumerate(('value','r','u','rr','ru','uu'))}
    old_match = all(r['pairs'][d]['exact']==old['pairs'][d]['native'] for r,old in zip(records,field['rows']) for d in ('90','110'))
    paths = [Path(__file__),Path(recovery.__file__),FIELD,recovery.MAP,recovery.MAP.parent/'report.json',
             ROOT/'scripts/sgb_factored_infinity.py',ROOT/'scripts/sgb_spectral_precision_audit.py']
    report = dict(rank=int(rank),free=transform.shape[1],parameters=parameters,recovery=recovered,rows=records,
                  recovery_passed=all(r['passed'] for r in recovered),
                  eighty_digit_mismatches=sum(not r['eighty_equal'] for r in recovered),
                  precision_equal=all(r['precision_equal'] for r in records),target_jets_exact=old_match,
                  max_coefficient_projection_error=mp.nstr(coefficient_error,40),field_derivative_max_differences=differences,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='QR least-squares target representation in saved rounded map; all errors retained. No new physical acceptance threshold. Original target stays unchanged. Not a manufactured-source fit or physical solution.')
    if args.verify:
        failure = None
        try:
            assert json.loads((OUT/'report.json').read_text())==report,'Report mismatch'
            with np.load(OUT/'projection.npz') as saved:
                assert np.array_equal(saved['solution'],solution),'Projection solution mismatch'
                assert np.array_equal(saved['target'],target),'Target mismatch'
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        assert failure is None,failure
        print('Manufactured representation replay matches',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('parameters','recovery','rows','hashes')},indent=2),flush=True)
    assert report['recovery_passed'] and report['precision_equal'] and old_match and rank==transform.shape[1]


if __name__=='__main__':
    main()
