"""Frozen-point native field and equation validation of the angular sequence."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as physics

ROOT = physics.ROOT
OUT = ROOT/'data/derived/sgb-angular-validation-v1'
PROTOCOL = ROOT/'docs/sgb_angular_test_protocol.json'
FITS = {L:ROOT/(f'data/derived/sgb-angular-fit-v1/angular-{L}' if L!=30 else 'data/derived/sgb-split-design-fit-v2') for L in (26,30,34)}


def initialize():
    global FN,MAPPING,PARAMETERS,ELLS,SCALAR
    FN = physics.metric_function()
    MAPPING = physics.local_maps()[0]
    PARAMETERS = {L:json.loads((p/'report.json').read_text())['rows'][0]['parameters'] for L,p in FITS.items()}
    scalar = next(r for r in json.loads(physics.SCALAR.read_text())['results'] if r['a']==.85)
    ELLS = sorted(map(int,scalar['coefficients128']))
    SCALAR = np.array([scalar['coefficients128'][str(e)] for e in ELLS]).T


def evaluate(point):
    xs,us = point
    pairs = {}
    for digits in (90,110):
        with mp.workdps(digits):
            x,u = mp.mpf(xs),mp.mpf(us)
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            r = p/x
            bg = list(map(mp.mpf,FN(a,r,u)))
            matrix = np.asarray(MAPPING(a,r,u),dtype=object)
            source,_,_ = physics.source_at(FN,a,r,u,physics.spectral_jets(SCALAR,ELLS,x,u,p))
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            fits = {}
            for L,parameters in PARAMETERS.items():
                values = physics.jets(parameters,26,L,x,u,p)
                h = [mp.fsum(mp.mpf(matrix[k,t])*values[t] for t in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                residual = [(mp.im(ricci[b,c])/step-source[b,c])*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)]
                fits[str(L)] = dict(jets=[mp.nstr(v,40) for v in values],residual=[mp.nstr(v,40) for v in residual])
            pairs[str(digits)] = fits
    return dict(x=xs,u=us,pairs=pairs,precision_equal=pairs['90']==pairs['110'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    paths = [Path(__file__),Path(physics.__file__),PROTOCOL,physics.SCALAR]
    for L,directory in FITS.items():
        for name,value in json.loads((directory/'report.json').read_text())['hashes'].items():
            assert digest(ROOT/name)==value
        assert json.loads((directory/'replay.json').read_text())['passed']
        paths += [directory/'report.json',directory/'replay.json']
        if L!=30:
            assert json.loads((directory/'action-check.json').read_text())['passed']
            paths.append(directory/'action-check.json')
    protocol = json.loads(PROTOCOL.read_text())
    points = [(x,u) for x in protocol['validation_x_decimal'] for u in protocol['validation_u_decimal']]
    assert len(points)==18
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,points)):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    comparisons = []
    with mp.workdps(70):
        for j,label in enumerate(('value','r','u','rr','ru','uu')):
            differences = [max(abs(mp.mpf(row['pairs']['110'][str(b)]['jets'][6*h+j])-mp.mpf(row['pairs']['110'][str(a)]['jets'][6*h+j]))
                               for row in rows for h in range(4)) for a,b in ((26,30),(30,34))]
            comparisons.append(dict(quantity=label,delta26_30=mp.nstr(differences[0],30),delta30_34=mp.nstr(differences[1],30),
                                    ratio=mp.nstr(differences[1]/differences[0],30) if differences[0] else None,
                                    shrinks=bool(differences[1]<differences[0])))
    maxima = {str(L):max(abs(float(v)) for row in rows for v in row['pairs']['110'][str(L)]['residual']) for L in FITS}
    worse = sum(max(abs(float(v)) for v in row['pairs']['110']['34']['residual'])>
                max(abs(float(v)) for v in row['pairs']['110']['30']['residual']) for row in rows)
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_source_precision_audit','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_rotating_fit_diagnostics')]
    report = dict(rows=rows,precision_equal=all(r['precision_equal'] for r in rows),comparisons=comparisons,
                  residual_maxima=maxima,L34_worse_than_L30_points=worse,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='18predeclared decimal points, raw fields and fresh frame-scaled equations. Coordinate-dependent finite-sample differences, not invariant error bounds or continuum convergence proof. No tuning.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Frozen angular validation replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['precision_equal']


if __name__=='__main__':
    main()
