"""Prespecified near-boundary sequence for every projection-control state."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
import json
from pathlib import Path

import mpmath as mp
import sgb_manufactured_fit_diagnostic as prior
from sgb_manufactured_projection_control import OUT as CONTROL
from sgb_split_radial_design import digest

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-manufactured-horizon-sequence-v1'
EXPONENTS = (3,4,5,6,7,8)
ANGLES = ('.173','.683','.9983')


def initialize():
    prior.initialize()
    prior.PARAMETERS = {str(row['step']):row['parameters'] for row in json.loads((CONTROL/'report.json').read_text())['steps']}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((CONTROL/'report.json').read_text())
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value
    assert metadata['passed'] and json.loads((CONTROL/'replay.json').read_text())['passed']
    xs = [str(Decimal(1)-Decimal(10)**(-k)) for k in EXPONENTS]
    points = [(x,u) for x in xs for u in ANGLES]
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(prior.evaluate,points)):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    sequences = {}
    with mp.workdps(70):
        for step in range(4):
            sequence = []
            previous = None
            for exponent,x in zip(EXPONENTS,xs):
                maximum,u,component = max((abs(mp.mpf(v)),row['u'],k) for row in rows if row['x']==x
                                          for k,v in enumerate(row['pairs']['110'][str(step)]['equation_error']))
                sequence.append(dict(offset=f'1e-{exponent}',x=x,maximum=mp.nstr(maximum,30),u=u,component=component,
                                     decade_growth=mp.nstr(maximum/previous,30) if previous else None))
                previous = maximum
            sequences[str(step)] = sequence
    paths = [Path(__file__),Path(prior.__file__),CONTROL/'report.json',CONTROL/'replay.json',prior.FIELD]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_fit_probes','sgb_factored_infinity','sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_spectral_precision_audit')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),sequences=sequences,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='All4projection states at18prespecified near-boundary points;90/11040digit agreement.Offsets measured from production x1,not exact Kerr root. Frame-scaled mixed equation errors,not invariant curvature or asymptotic proof. No best-state selection or physical qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured horizon-sequence replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
