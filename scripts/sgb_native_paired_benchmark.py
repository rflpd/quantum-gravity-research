"""Recover every paired solve and test against the unchanged known field."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_paired_qr as qr
import sgb_split_design_fit_v2 as recovery
import sgb_factored_fit_probes as physics
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-native-paired-benchmark-v1'
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'
PRIOR = ROOT/'data/derived/sgb-manufactured-fit-diagnostic-v1/report.json'
LABELS = ('raw-0','raw-1','corrected-0','corrected-1')
digest = qr.build.combined.digest


def check(path):
    report = json.loads(path.read_text())
    for name,value in report['hashes'].items():
        assert digest(ROOT/name)==value
    return report


def initialize():
    global FN,MAPPING,TARGET,PARAMETERS
    FN,MAPPING = physics.metric_function(),physics.local_maps()[0]
    TARGET = json.loads(FIELD.read_text())['parameters']
    PARAMETERS = {label:json.loads((OUT/f'recovery-{label}.json').read_text())['parameters'] for label in LABELS}


def evaluate(point):
    xs,us = point
    pairs = {}
    for digits in (100,120):
        with mp.workdps(digits):
            x,u = mp.mpf(xs),mp.mpf(us)
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            root,r = 1+mp.sqrt(1-a*a),p/x
            bg = list(map(mp.mpf,FN(a,r,u)))
            mapping = np.asarray(MAPPING(a,r,u),dtype=object)
            target = physics.jets(TARGET,26,30,x,u,p)
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            values = {}
            for label,parameters in PARAMETERS.items():
                jets = physics.jets(parameters,26,30,x,u,p)
                if label.startswith('corrected'):
                    profiles = BoundaryProfiles(parameters,26,30,p,a,root).profiles(u)
                    jets = [v+w for v,w in zip(jets,correction(profiles,root,r))]
                delta = [v-w for v,w in zip(jets,target)]
                h = [mp.fsum(mp.mpf(mapping[i,j])*delta[j] for j in range(24)) for i in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                error = [mp.im(ricci[b,c])/step*mp.mpf(float(s)) for (b,c),s in zip(physics.COMPONENTS,scale)]
                values[label] = dict(jet_error=[mp.nstr(v,40) for v in delta],
                                     equation_error=[mp.nstr(v,40) for v in error])
            pairs[str(digits)] = values
    return dict(x=xs,u=us,pairs=pairs,passed=pairs['100']==pairs['120'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stage',choices=('recovery','diagnostic'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    check(qr.OUT/'comparison.json')
    field = check(FIELD)
    if args.stage=='recovery':
        if not args.verify:
            OUT.mkdir(parents=True,exist_ok=False)
        reports = []
        for label in LABELS:
            source = qr.OUT/label/'solve.npz'
            metadata = check(qr.OUT/label/'report.json')
            assert digest(source)==metadata['array_sha256']
            with np.load(source) as saved:
                solution,columns = saved['solution'],saved['columns']
            with ProcessPoolExecutor(max_workers=32,initializer=recovery.initialize,initargs=(solution,columns)) as pool:
                rows = list(pool.map(recovery.recover,range(1592),chunksize=16))
            paths = [Path(__file__),Path(recovery.__file__),recovery.MAP,source,qr.OUT/label/'report.json',qr.OUT/'comparison.json']
            report = dict(label=label,rows=rows,parameters=[r['parameter'] for r in rows],
                          passed=all(r['passed'] for r in rows),eighty_mismatches=sum(not r['eighty_equal'] for r in rows),
                          hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                          scope='100/120 recovery agreeing at70digits;80digit differences retained. Parameters are pre-correction field coordinates, not physical errors or fit acceptance.')
            path = OUT/f'recovery-{label}.json'
            if args.verify:
                assert json.loads(path.read_text())==report
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(report,indent=2)+'\n')
            reports.append(report)
            print(json.dumps(dict(label=label,passed=report['passed'],eighty_mismatches=report['eighty_mismatches'])),flush=True)
        assert all(r['passed'] for r in reports)
        return
    for label in LABELS:
        assert check(OUT/f'recovery-{label}.json')['passed']
    previous = check(PRIOR)
    points = [(r['x'],r['u']) for r in field['rows']]
    assert len(points)==18
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        rows = list(pool.map(evaluate,points))
    maxima = {label:dict(equation=max(abs(float(v)) for r in rows for v in r['pairs']['120'][label]['equation_error']),
                        jets={name:max(abs(float(r['pairs']['120'][label]['jet_error'][6*f+j])) for r in rows for f in range(4))
                              for j,name in enumerate(('value','r','u','rr','ru','uu'))}) for label in LABELS}
    repeats = {arm:all(r['pairs']['120'][f'{arm}-0']==r['pairs']['120'][f'{arm}-1'] for r in rows) for arm in ('raw','corrected')}
    corrected_worse = {str(run):sum(max(abs(float(v)) for v in r['pairs']['120'][f'corrected-{run}']['equation_error'])>
                                  max(abs(float(v)) for v in r['pairs']['120'][f'raw-{run}']['equation_error']) for r in rows) for run in (0,1)}
    paths = [Path(__file__),Path(physics.__file__),FIELD,PRIOR,qr.OUT/'comparison.json']
    paths += [OUT/f'recovery-{label}.json' for label in LABELS]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_contracted_boundary','sgb_native_horizon','sgb_stable_boundary_profiles',
        'sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights')]
    result = dict(rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,repeated_fields_equal=repeats,
                  corrected_worse_equation_points=corrected_worse,previous_maxima=previous['maxima'],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='18 already-inspected points, all four paired solves retained. Fresh L[candidate-original target],100/120precision40digits. Corrected arms evaluated with native correction after coefficient recovery. Not unseen validation, fit promotion, continuum or physical qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert result['passed']


if __name__=='__main__':
    main()
