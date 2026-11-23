"""Full-angular, fixed-degree coverage control with double and HP assembly arms."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

import sgb_coefficient_angular_sequence as solver
import sgb_rotating_refinement as assembly

from sgb_operator_precision_audit import mp_ricci
from sgb_spectral_precision_audit import spectral_jets
from sgb_source_precision_audit import source_at

OUT = solver.ROOT/'data/derived/sgb-axis-layers-v1'
_metadata = json.loads((solver.PRIOR/'report.json').read_text())
with np.load(solver.PRIOR/'operators.npz') as _cache:
    RADII = np.unique(_cache['points'][:len(_metadata['train']),0])
assert len(RADII)==48
POINTS = [(float(x),u) for x in list(RADII)+[.9923,.9967,.9987] for u in (.9963,.9996,.99996)]
RADIAL = solver.ROOT/'data/derived/sgb-coverage-layers-v1'


def build(point):
    assembly.init_worker()
    x,u = point
    rp = 1+np.sqrt(1-.85**2)
    r = rp/x
    basis = solver.basis_jets(x,u,26,30,rp)
    op,target = assembly.assemble(point)
    double = np.array([op[i,j] for i,j in solver.COMPONENTS])@basis
    double_target = np.array([target[i,j] for i,j in solver.COMPONENTS])
    results = []
    for digits in (80,100):
        with mp.workdps(digits):
            a,rv,uv,pv = map(lambda z:mp.mpf(float(z)),(.85,r,u,rp))
            bg = list(map(mp.mpf,assembly.BACKGROUND(a,rv,uv)))
            mapping = np.asarray(assembly.MAPPING(a,rv,uv),dtype=object)
            step = mp.mpf('1e-35' if digits==80 else '1e-45')
            operator = mp.matrix(8,24)
            for k in range(24):
                value = mp_ricci([v+mp.j*step*mp.mpf(mapping[i,k]) for i,v in enumerate(bg)])
                for j,(b,c) in enumerate(solver.COMPONENTS):
                    operator[j,k] = mp.im(value[b,c])/step
            expanded = operator*mp.matrix(basis.tolist())
            high = np.array(expanded.tolist(),dtype=float)
            ells = sorted(assembly.COEFFICIENTS)
            scalar = np.array([assembly.COEFFICIENTS[ell] for ell in ells]).T
            source,_,_ = source_at(assembly.BACKGROUND,a,rv,uv,spectral_jets(scalar,ells,pv/rv,uv,pv))
            high_target = np.array([float(source[i,j]) for i,j in solver.COMPONENTS])
            rounding = float(max(abs(mp.mpf(float(high[i,j]))-expanded[i,j]) for i in range(8) for j in range(high.shape[1])))
            results.append((high,high_target,rounding))
    precision_difference = max(float(np.max(abs(results[0][0]-results[1][0]))),
                               float(np.max(abs(results[0][1]-results[1][1]))))
    assert precision_difference < 1e-30
    return double,double_target,results[1][0],results[1][1],dict(x=x,u=u,
        high_precision_rounded_expansion_agrees=bool(np.array_equal(results[0][0],results[1][0])),
        max_absolute_precision_difference=precision_difference,max_absolute_expanded_rounding_error=results[1][2],
        max_absolute_double_vs_hp_expanded_difference=float(np.max(abs(double-results[1][0]))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if args.verify:
        report = json.loads((OUT/'report.json').read_text())
        for path,expected in report['hashes'].items():
            assert solver.hashes([solver.ROOT/path])[path] == expected
        print('Coverage pilot artifact hashes verified; no assembly or fit rerun.')
        return
    OUT.mkdir(parents=True,exist_ok=False)
    cache = np.load(solver.PRIOR/'operators.npz')
    assert not set(POINTS).intersection(map(tuple,cache['points']))
    radial_report = json.loads((RADIAL/'report.json').read_text())
    for path,expected in radial_report['hashes'].items():
        assert solver.hashes([solver.ROOT/path])[path] == expected
    with np.load(RADIAL/'extra-rows.npz') as radial:
        assert not set(POINTS).intersection(map(tuple,radial['points']))
    with ProcessPoolExecutor(max_workers=16) as pool:
        extra = []
        for index,value in enumerate(pool.map(build,POINTS),1):
            extra.append(value)
            if index % 12 == 0:
                print(f'Assembled {index}/{len(POINTS)} points with precision checks',flush=True)
    np.savez(OUT/'extra-rows.npz',points=POINTS,double=np.array([v[0] for v in extra]),
             double_target=np.array([v[1] for v in extra]),hp=np.array([v[2] for v in extra]),
             hp_target=np.array([v[3] for v in extra]))
    state = {}

    def trace(frame,event,arg):
        if frame.f_code is solver.fit.__code__ and event=='return':
            state.update(frame.f_locals)
        return trace

    solver.BASE = OUT/'old-baseline'
    sys.settrace(trace)
    try:
        baseline = solver.fit((30,False))
    finally:
        sys.settrace(None)
    reference = solver.ROOT/'data/derived/sgb-coefficient-radial-sequence-v1/degree-26.json'
    try:
        solver.compare(json.loads(reference.read_text())['rows'][0],baseline)
        failure = None
    except AssertionError as exc:
        failure = str(exc)
    rows = []
    radial = np.load(RADIAL/'extra-rows.npz')
    radial_scale = solver.frame_scale(radial['points'],4,state['rp'])
    radial_matrix = (radial['hp']@state['null'])*radial_scale[:,:,None]/state['norms'][None,:,None]
    radial_rhs = radial['hp_target']*radial_scale/state['norms']
    retained_design = np.concatenate((state['design'],radial_matrix.reshape(-1,state['null'].shape[1])))
    retained_y = np.concatenate((state['y'],radial_rhs.ravel()))
    added = np.load(OUT/'extra-rows.npz')
    scale = solver.frame_scale(np.array(POINTS),4,state['rp'])
    for arm in ('baseline','double','hp'):
        if arm=='baseline':
            design,y = retained_design,retained_y
        else:
            matrix = (added[arm]@state['null'])*scale[:,:,None]/state['norms'][None,:,None]
            rhs = added[arm+'_target']*scale/state['norms']
            design = np.concatenate((retained_design,matrix.reshape(-1,state['null'].shape[1])))
            y = np.concatenate((retained_y,rhs.ravel()))
        columns = np.linalg.norm(design,axis=0)
        solution,_,rank,sv = np.linalg.lstsq(design/columns,y,rcond=1e-11)
        full = state['null']@(solution/columns)
        residual = state['op']@full-state['target']
        row = dict(n=26,lmax=30,scheme='frame_r4',arm=arm,coefficients=full.tolist(),
                   rank=int(rank),free=state['null'].shape[1],condition=float(sv[0]/sv[-1]),
                   component_norms=state['norms'].tolist(),boundary_error=float(np.max(abs(state['constraints']@full))))
        nt,ne = state['nt'],state['ne']
        for name,sl in (('test',slice(nt,nt+ne)),('corner',slice(nt+ne,None))):
            row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*state['scale'][sl])))
        (OUT/arm).mkdir()
        (OUT/arm/'report.json').write_text(json.dumps(dict(rows=[row]),indent=2)+'\n')
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
    try:
        solver.compare(json.loads((RADIAL/'hp/report.json').read_text())['rows'][0],dict(rows[0],arm='hp'))
        radial_failure = None
    except AssertionError as exc:
        radial_failure = str(exc)
    paths = [RADIAL/'report.json',RADIAL/'extra-rows.npz',RADIAL/'hp/report.json',Path(__file__),Path(solver.__file__),reference,OUT/'extra-rows.npz',OUT/'old-baseline/degree-30.json']
    paths += [OUT/arm/'report.json' for arm in ('baseline','double','hp')]
    paths += [solver.ROOT/path for path in json.loads((OUT/'old-baseline/degree-30.json').read_text())['hashes']]
    paths += [solver.ROOT/'scripts'/p for p in ('sgb_near_horizon_assembly_audit.py','sgb_rotating_refinement.py','sgb_source_precision_audit.py',
             'sgb_operator_precision_audit.py','sgb_spectral_precision_audit.py','sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=rows,baseline_reference_failure=failure,retained_radial_reference_failure=radial_failure,assembly_audits=[v[4] for v in extra],
                  hashes=solver.hashes(paths),scope='Three near-axis angular layers over51 radial nodes (153 new points). Baseline retains prior108 HP radial points. Same old rows, weights, boundary nullspace. HP arm includes HP local operator, source and expansion into frozen double basis, then double storage/reduction/solve. Not a high-precision fit or all-angle convergence test.')
    (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()



