"""Frozen off-grid and true-horizon manufactured probes; no refitting."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_resolution_benchmark as benchmark
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = benchmark.ROOT
BASE_OUT = ROOT/'data/derived/sgb-native-resolution-fresh-v1'
OUT = BASE_OUT
PROTOCOL = ROOT/'docs/sgb_native_fresh_probe_protocol.json'


def configure(level):
    benchmark.OUT = benchmark.BASE_OUT/level
    benchmark.qr.OUT = benchmark.qr.BASE_OUT/level
    benchmark.qr.build.OUT = benchmark.qr.build.BASE_OUT/level
    protocol = json.loads(benchmark.qr.build.PROTOCOL.read_text())
    benchmark.N = protocol['levels'][level]['n']
    benchmark.LMAX = protocol['levels'][level]['lmax']


def initialize(level):
    configure(level)
    benchmark.initialize()


def evaluate(task):
    mode, coordinate, us = task
    pairs, checks = {}, {}
    physics = benchmark.physics
    for digits in (100,120):
        with mp.workdps(digits):
            a,p,u = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2))),mp.mpf(us)
            root = 1+mp.sqrt(1-a*a)
            if mode=='offgrid':
                x = mp.mpf(coordinate)
                r = p/x
            else:
                r = root*(1+mp.mpf(coordinate))
                x = p/r
            bg = list(map(mp.mpf,benchmark.FN(a,r,u)))
            g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
            delta,sigma = r*r-2*r+a*a,r*r+a*a*u*u
            J = mp.eye(4)
            J[0,1],J[3,1],J[2,2] = -(r*r+a*a)/delta,-a/delta,-mp.sqrt(1-u*u)
            exact = mp.matrix(4)
            exact[0,0] = -(1-2*r/sigma)
            exact[0,1] = exact[1,0] = 1
            exact[0,3] = exact[3,0] = -2*a*r*(1-u*u)/sigma
            exact[1,3] = exact[3,1] = -a*(1-u*u)
            exact[2,2] = sigma
            exact[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
            metric_error = max(abs(v) for v in J.T*g*J-exact)
            mapping = np.asarray(benchmark.MAPPING(a,r,u),dtype=object)
            target = physics.jets(benchmark.TARGET,26,30,x,u,p)
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            values,roundtrips = {},[]
            for label,parameters in benchmark.PARAMETERS.items():
                jets = physics.jets(parameters,benchmark.N,benchmark.LMAX,x,u,p)
                if label.startswith('corrected'):
                    profiles = BoundaryProfiles(parameters,benchmark.N,benchmark.LMAX,p,a,root).profiles(u)
                    jets = [v+w for v,w in zip(jets,correction(profiles,root,r))]
                error = [v-w for v,w in zip(jets,target)]
                h = [mp.fsum(mp.mpf(mapping[i,j])*error[j] for j in range(24)) for i in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                mixed = mp.matrix([[mp.im(ricci[i,j])/step for j in range(4)] for i in range(4)])
                cov = mixed*g
                ingoing = J.T*cov*J
                roundtrips.append(max(abs(v) for v in (J.T**-1)*ingoing*(J**-1)-cov))
                values[label] = dict(jet_error=[mp.nstr(v,40) for v in error],
                    equation_error=[mp.nstr(mixed[b,c]*mp.mpf(float(s)),40) for (b,c),s in zip(physics.COMPONENTS,scale)],
                    ingoing_error=[mp.nstr(v,40) for v in ingoing])
            pairs[str(digits)] = values
            checks[str(digits)] = dict(metric=mp.nstr(metric_error,30),roundtrip=mp.nstr(max(roundtrips),30))
    return dict(mode=mode,coordinate=coordinate,u=us,pairs=pairs,checks=checks,
                passed=pairs['100']==pairs['120'] and all(float(v)<1e-60 for row in checks.values() for v in row.values()))


def main():
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument('--level',choices=('low','high'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    configure(args.level)
    OUT = BASE_OUT/args.level
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['precision_digits']==[100,120] and protocol['saved_digits']==40
    assert protocol['transform_absolute_gate']=='1e-60'
    assert protocol['fit_labels']==list(benchmark.LABELS)
    prior = benchmark.check(benchmark.OUT/'report.json')
    assert prior['passed'] and prior['level']==args.level
    assert prior['n']==benchmark.N and prior['lmax']==benchmark.LMAX
    paths = [Path(__file__),PROTOCOL,benchmark.qr.build.PROTOCOL,benchmark.OUT/'report.json',Path(benchmark.__file__),benchmark.FIELD]
    for label in benchmark.LABELS:
        path = benchmark.OUT/f'recovery-{label}.json'
        recovered = benchmark.check(path)
        assert recovered['passed'] and recovered['level']==args.level
        paths.append(path)
    data_path = benchmark.qr.build.OUT/'design.npz'
    reserved_path = ROOT/'docs/sgb_multiscale_coverage_protocol.json'
    reserved = json.loads(reserved_path.read_text())
    forbidden = set(map(tuple,np.load(data_path)['points']))
    forbidden.update((float(r['x']),float(r['u'])) for r in prior['rows'])
    forbidden.update((float(x),float(u)) for x in reserved['validation_x_decimal'] for u in reserved['validation_u_decimal'])
    tasks = [(mode,c,u) for mode,key in (('offgrid','offgrid_x_decimal'),('horizon','horizon_epsilon_decimal'))
             for c in protocol[key] for u in protocol['u_decimal']]
    coordinates = []
    with mp.workdps(120):
        a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        for mode,c,u in tasks:
            x = mp.mpf(c) if mode=='offgrid' else p/(root*(1+mp.mpf(c)))
            coordinates.append((float(x),float(u)))
    assert len(tasks)==len(set(coordinates))==30
    assert not set(coordinates).intersection(forbidden)
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=30,mp_context=multiprocessing.get_context('fork'),
                             initializer=initialize,initargs=(args.level,)) as pool:
        for i,row in enumerate(pool.map(evaluate,tasks)):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    groups = {'offgrid':[r for r in rows if r['mode']=='offgrid']}
    groups.update({f'horizon-{c}':[r for r in rows if r['mode']=='horizon' and r['coordinate']==c]
                   for c in protocol['horizon_epsilon_decimal']})
    maxima = {group:{label:{key:max(abs(float(v)) for r in subset for v in r['pairs']['120'][label][key])
                                    for key in ('jet_error','equation_error','ingoing_error')}
                         for label in benchmark.LABELS} for group,subset in groups.items()}
    improved = {mode:sum(max(abs(float(v)) for v in r['pairs']['120']['corrected-0']['equation_error'])<
                        max(abs(float(v)) for v in r['pairs']['120']['raw-0']['equation_error'])
                        for r in rows if r['mode']==mode) for mode in ('offgrid','horizon')}
    paths += [data_path,reserved_path]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_fit_probes','sgb_factored_infinity',
        'sgb_spectral_precision_audit','sgb_contracted_boundary','sgb_native_horizon','sgb_stable_boundary_profiles',
        'sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights')]
    report = dict(level=args.level,n=benchmark.N,lmax=benchmark.LMAX,
                  rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,
                  strictly_improved_equation_points=improved,coordinate_disjointness_passed=True,
                  repeated_fields_equal={arm:all(r['pairs']['120'][f'{arm}-0']==r['pairs']['120'][f'{arm}-1'] for r in rows) for arm in ('raw','corrected')},
                  failed_points=[i for i,r in enumerate(rows) if not r['passed']],
                  transform_maxima={key:max(float(r['checks'][d][key]) for r in rows for d in ('100','120')) for key in ('metric','roundtrip')},
                  hashes={str(p.relative_to(ROOT)):benchmark.digest(p) for p in paths},
                  scope='Same frozen18offgrid and12true-horizon definitions as baseline, applied to unchanged resolution-specific manufactured fits.100/120 arithmetic and coordinate-transform checks. No refits, independent blinding, invariant curvature, convergence, physical validation or discovery.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
