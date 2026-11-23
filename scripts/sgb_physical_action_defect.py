"""Full corrected-fit native versus frozen-matrix action at training coordinates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_qr as qr
import sgb_physical_recovery as recovered
import sgb_physical_sensitivity as sensitivity
import sgb_physical_horizon_sensitivity as response
import sgb_factored_fit_probes as physics
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-action-defect-v1'
KEYS = ('native_action','matrix_action','solve_residual','action_defect','rhs_defect','native_residual')


def exact(value):
    num, den = value.as_integer_ratio()
    return mp.mpf(num)/den


def initialize():
    global FN,MAPPING,SOLUTIONS
    FN,MAPPING = physics.metric_function(),physics.local_maps()[0]
    SOLUTIONS = {}
    for digits in (100,120):
        with mp.workdps(digits):
            SOLUTIONS[digits] = [exact(value) for value in SOLUTION]


def evaluate(index):
    pairs, checks = {}, {}
    p0 = float(1+np.sqrt(1-.85**2))
    r0,u0 = float(p0/POINTS[index,0]),float(POINTS[index,1])
    for digits in (100,120):
        with mp.workdps(digits):
            a,p,r,u = map(mp.mpf,(float(.85),p0,r0,u0))
            root = 1+mp.sqrt(1-a*a)
            bg = list(map(mp.mpf,FN(a,r,u)))
            mapping = np.asarray(MAPPING(a,r,u),dtype=object)
            field = physics.jets(PARAMETERS,26,30,p/r,u,p)
            profile = BoundaryProfiles(PARAMETERS,26,30,p,a,root)
            field = [v+w for v,w in zip(field,correction(profile.profiles(u),root,r))]
            h = [mp.fsum(mp.mpf(mapping[i,j])*field[j] for j in range(24)) for i in range(112)]
            step = mp.power(10,-digits//2)
            ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
            vacuum = max(abs(v) for v in physics.mp_ricci(bg))
            result = {key:[] for key in KEYS}
            closure = mp.mpf(0)
            for j,(b,c) in enumerate(physics.COMPONENTS):
                row = index*8+j
                weight = exact(SCALE[index,j])/exact(NORMS[j])
                native = mp.im(ricci[b,c])/step*weight
                matrix = mp.fsum(exact(v)*z for v,z in zip(MATRIX[row],SOLUTIONS[digits]))
                rhs, reference = exact(RHS[row]),mp.mpf(str(SOURCES[index,j]))*weight
                values = dict(native_action=native,matrix_action=matrix,
                              solve_residual=matrix-rhs,action_defect=native-matrix,
                              rhs_defect=rhs-reference,native_residual=native-reference)
                closure = max(closure,abs(values['native_residual']-values['solve_residual']-values['action_defect']-values['rhs_defect']))
                for key,value in values.items():
                    result[key].append(mp.nstr(value,40))
            pairs[str(digits)] = result
            checks[str(digits)] = dict(vacuum=mp.nstr(vacuum,30),closure=mp.nstr(closure,30))
    passed = pairs['100'] == pairs['120'] and all(float(v)<1e-60 for row in checks.values() for v in row.values())
    return dict(index=index,r_binary64=r0,u_binary64=u0,pairs=pairs,checks=checks,passed=passed)


def main():
    global MATRIX,SOLUTION,POINTS,SCALE,NORMS,RHS,SOURCES,PARAMETERS
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    design = qr.engine.DESIGNS['baseline']
    source_path = qr.cache.OUT/'sources.npz'
    fit_path = qr.OUT/'baseline/corrected-0/solve.npz'
    fit_report_path = fit_path.parent/'report.json'
    fit = json.loads(fit_report_path.read_text())
    assert qr.digest(fit_path) == fit['array_sha256']
    recovery_path = recovered.OUT/'report.json'
    recovery_report = json.loads(recovery_path.read_text())
    assert recovery_report['passed']
    parameter_path = recovered.OUT/'baseline-corrected-0.json'
    svd_path,gain_path = sensitivity.OUT/'report.json',response.OUT/'report.json'
    svd,gains = json.loads(svd_path.read_text()),json.loads(gain_path.read_text())
    assert svd['passed'] and svd['selected_pairs_resolved'] and gains['passed']
    assert svd['input_manifest'] == manifest
    vector_path = sensitivity.OUT/'vectors.npz'
    assert qr.digest(vector_path) == svd['array_sha256']
    paths = {Path(__file__),Path(qr.__file__),Path(physics.__file__),design,source_path,fit_path,fit_report_path,
             recovery_path,parameter_path,svd_path,gain_path,vector_path}
    for report in (recovery_report,svd,gains):
        for name,value in report['hashes'].items():
            assert qr.digest(ROOT/name) == value
            paths.add(ROOT/name)
    for name,value in recovery_report['file_hashes'].items():
        assert qr.digest(recovered.OUT/name) == value
        paths.add(recovered.OUT/name)
    for name in ('sgb_contracted_boundary','sgb_stable_boundary_profiles','sgb_factored_infinity',
                 'sgb_spectral_precision_audit','sgb_operator_precision_audit','sgb_rotating_pilot',
                 'sgb_rotating_decay_weights','sgb_kerr_source','sgb_rotating_fit_diagnostics'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    PARAMETERS = json.loads(parameter_path.read_text())['parameters']
    with np.load(design) as saved:
        MATRIX,POINTS,NORMS = saved['corrected_design'],saved['points'],saved['norms']
    with np.load(fit_path) as saved:
        SOLUTION = saved['solution']
    with np.load(source_path) as saved:
        SOURCES = saved['targets']
        assert np.array_equal(POINTS,saved['points'])
    with np.load(vector_path) as saved:
        left = saved['left']
    RHS = qr.engine.RHS.copy()
    SCALE = physics.frame_scale(POINTS,4,float(1+np.sqrt(1-.85**2)))
    hashes = {str(path.relative_to(ROOT)):qr.digest(path) for path in sorted(paths)}
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork'),initializer=initialize) as pool:
        for count,row in enumerate(pool.map(evaluate,range(len(POINTS))),1):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
            if count%128==0 or count==len(POINTS):
                print(f'{count}/{len(POINTS)} action records complete',flush=True)
    summaries = {}
    with mp.workdps(100):
        for key in KEYS:
            values = [mp.mpf(v) for row in rows for v in row['pairs']['120'][key]]
            projections = [mp.fsum(exact(left[i,k])*v for i,v in enumerate(values)) for k in range(3)]
            outputs = {name:[projection*mp.mpf(gains['outputs'][str(k)]['pairs']['120']['unit_weighted_rhs'][name])
                              for k,projection in enumerate(projections)] for name in ('c','kappa1','Omega1')}
            summaries[key] = dict(max_abs=mp.nstr(max(abs(v) for v in values),40),
                                  l2=mp.nstr(mp.sqrt(mp.fsum(v*v for v in values)),40),
                                  left_projections=[mp.nstr(v,40) for v in projections],
                                  selected_output_projection={name:[mp.nstr(v,40) for v in output] for name,output in outputs.items()},
                                  selected_sum={name:mp.nstr(mp.fsum(output),40) for name,output in outputs.items()})
    assert hashes == {name:qr.digest(ROOT/name) for name in hashes}
    assert qr.inputs() == manifest
    result = dict(passed=all(row['passed'] for row in rows),failed=[row['index'] for row in rows if not row['passed']],
                  points=len(rows),entries=8*len(rows),workers=32,summaries=summaries,hashes=hashes,
                  point_hashes={f'point-{row["index"]}.json':qr.digest(OUT/f'point-{row["index"]}.json') for row in rows},
                  scope='Actual corrected-0 fit; fixed binary64 training r,u, stored scale/norms. Native weighted L[h] versus exact-float matrix dot at100/120digits.70digit recovered coefficients,60digit cached source. Includes reconstruction/assembly action discrepancy, not an isolated exact operator-rounding certificate. Complete-vector three-direction projections, not an error bound or refit.',
                  identity='native_residual = solve_residual + action_defect + rhs_defect. Correcting a residual using the frozen matrix would NEGATE its listed output projection. Fixed-scale RHS defect excludes prior MP-scale rounding term.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('hashes','point_hashes','summaries')},indent=2),flush=True)
    print(json.dumps(summaries,indent=2),flush=True)
    assert result['passed']


if __name__=='__main__':
    main()
