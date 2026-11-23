"""Freeze coverage coordinates and retain precision pairs at six extremes."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_added_local_cache as prior

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-multiscale-coverage-pilot-v1'
PROTOCOL = ROOT/'docs/sgb_multiscale_coverage_protocol.json'
DESIGN = ROOT/'data/derived/sgb-split-design-v1/design.npz'


def evaluate(task):
    index,point = task
    x,u = point
    p0 = 1+np.sqrt(1-.85**2)
    pairs = {}
    for digits,step_string in ((100,'1e-45'),(120,'1e-55')):
        with mp.workdps(digits):
            a,r,uv,p = map(lambda z:mp.mpf(float(z)),(.85,p0/x,u,p0))
            bg = list(map(mp.mpf,prior.assembly.BACKGROUND(a,r,uv)))
            mapping = np.asarray(prior.assembly.MAPPING(a,r,uv),dtype=object)
            operator = mp.matrix(8,24)
            step = mp.mpf(step_string)
            for k in range(24):
                ricci = prior.mp_ricci([v+mp.j*step*mp.mpf(mapping[i,k]) for i,v in enumerate(bg)])
                for j,(b,c) in enumerate(prior.COMPONENTS):
                    operator[j,k] = mp.im(ricci[b,c])/step
            ells = sorted(prior.assembly.COEFFICIENTS)
            scalar = np.array([prior.assembly.COEFFICIENTS[ell] for ell in ells]).T
            source,_,_ = prior.source_at(prior.assembly.BACKGROUND,a,r,uv,prior.spectral_jets(scalar,ells,p/r,uv,p))
            pairs[str(digits)] = dict(operator=[[mp.nstr(operator[i,j],75) for j in range(24)] for i in range(8)],
                                      target=[mp.nstr(source[b,c],75) for b,c in prior.COMPONENTS])
    return dict(index=index,point=list(point),pairs=pairs,passed=pairs['100']==pairs['120'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    old = np.load(DESIGN)['points']
    angles = np.unique(old[:1728,1])
    assert len(angles)==36
    radial = np.concatenate((np.geomspace(1e-4,1e-2,5),1-np.geomspace(1e-4,1e-3,4)))
    points = np.array([(x,u) for x in radial for u in angles])
    validation = np.array([(float(x),float(u)) for x in protocol['validation_x_decimal'] for u in protocol['validation_u_decimal']])
    assert len(points)==protocol['added_count']==len(set(map(tuple,points)))
    assert not set(map(tuple,points)).intersection(map(tuple,old))
    assert not set(map(tuple,validation)).intersection(set(map(tuple,points))|set(map(tuple,old)))
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'points.npz',points=points,validation=validation)
    else:
        with np.load(OUT/'points.npz') as saved:
            assert np.array_equal(points,saved['points']) and np.array_equal(validation,saved['validation'])
    with ProcessPoolExecutor(max_workers=6,initializer=prior.assembly.init_worker) as pool:
        rows = list(pool.map(evaluate,[(i,points[i]) for i in protocol['pilot_indices']]))
    paths = [Path(__file__),Path(prior.__file__),PROTOCOL,DESIGN,OUT/'points.npz',prior.INPUT]
    paths += [ROOT/'scripts'/name for name in ('sgb_rotating_refinement.py','sgb_rotating_pilot.py','sgb_rotating_fit_diagnostics.py','sgb_operator_precision_audit.py','sgb_spectral_precision_audit.py','sgb_source_precision_audit.py','sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),added_points=len(points),validation_points=len(validation),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Frozen324point grid and six local-operator/source precision pilots. Both precision arrays retained;75digit equality. Not full cache, fit or physical validation. Coordinate disjointness only versus current training.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Coverage pilot replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],points=len(points),pilots=[dict(index=r['index'],passed=r['passed']) for r in rows]),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
