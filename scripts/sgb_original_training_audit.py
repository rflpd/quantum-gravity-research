"""Training-only residual selection and precision decomposition of old rows."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_rotating_refinement as assembly
from sgb_rotating_pilot import basis_jets, INPUT
from sgb_spectral_precision_audit import spectral_jets
from sgb_operator_precision_audit import mp_ricci
from sgb_source_precision_audit import source_at
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT/'data/derived/sgb-angular-density-cache-v1'
FIT = ROOT/'data/derived/sgb-covered-radial-sequence-v1/degree-30.json'
OUT = ROOT/'data/derived/sgb-original-training-audit-v1/report.json'
CONTROLS = (0,35,864,899,1692,1727)


def initialize():
    global C, F, COEFFICIENTS
    assembly.init_worker()
    C = np.load(CACHE/'operators.npz')
    F = json.loads(FIT.read_text())['rows'][0]
    COEFFICIENTS = np.array(F['coefficients']).reshape(4,31,16)


def audit(task):
    index, original = task
    x,u = C['points'][index]
    rp = 1+np.sqrt(1-.85**2)
    r = rp/x
    basis = basis_jets(x,u,30,30,rp)
    frozen = basis@COEFFICIENTS.ravel()
    op = np.array([C['operators'][index,i,j] for i,j in COMPONENTS])
    target = np.array([C['targets'][index,i,j] for i,j in COMPONENTS])
    scale = frame_scale(np.array([[x,u]]),4,rp)[0]
    results = []
    for digits in (90,110):
        with mp.workdps(digits):
            a,rv,uv,pv,xv = map(lambda v:mp.mpf(float(v)),(.85,r,u,rp,x))
            bg = list(map(mp.mpf,assembly.BACKGROUND(a,rv,uv)))
            mapping = np.asarray(assembly.MAPPING(a,rv,uv),dtype=object)
            step = mp.mpf('1e-45' if digits==90 else '1e-55')

            def action(jets):
                h = [mp.fsum(mp.mpf(mapping[i,k])*jets[k] for k in range(24)) for i in range(112)]
                tensor = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                return [mp.im(tensor[i,j])/step for i,j in COMPONENTS]

            frozen_mp = list(map(lambda v:mp.mpf(float(v)),frozen))
            frozen_action = action(frozen_mp)
            precise_jets = [v for field in COEFFICIENTS for v in spectral_jets(field,range(0,31,2),xv,uv,pv)]
            precise_action = action(precise_jets)
            ells = sorted(assembly.COEFFICIENTS)
            scalar = np.array([assembly.COEFFICIENTS[ell] for ell in ells]).T
            source,_,_ = source_at(assembly.BACKGROUND,a,rv,uv,spectral_jets(scalar,ells,pv/rv,uv,pv))
            cached_action = [mp.fsum(mp.mpf(float(v))*w for v,w in zip(row,frozen_mp)) for row in op]
            t = list(map(lambda v:mp.mpf(float(v)),target))
            routes = [list(map(lambda v:mp.mpf(float(v)),original)),
                      [v-w for v,w in zip(cached_action,t)],
                      [v-w for v,w in zip(frozen_action,t)],
                      [v-source[i,j] for v,(i,j) in zip(frozen_action,COMPONENTS)],
                      [v-source[i,j] for v,(i,j) in zip(precise_action,COMPONENTS)]]
            scaled_max = lambda values:float(max(abs(v)*mp.mpf(float(w)) for v,w in zip(values,scale)))
            differences = [[v-w for v,w in zip(routes[k],routes[k+1])] for k in range(4)]
            reconstruction = max(abs(mp.fsum(d[j] for d in differences)-(routes[0][j]-routes[-1][j])) for j in range(8))
            assert reconstruction<mp.mpf('1e-65')
            result = dict(index=index,x=float(x),u=float(u),
                          route_scaled_max=dict(zip(('original','cached_op_mp_contraction','hp_operator','hp_source','hp_spectral'),map(scaled_max,routes))),
                          contribution_scaled_max=dict(zip(('contraction_order','operator_assembly','source_evaluation','spectral_evaluation'),map(scaled_max,differences))),
                          final_residual=[mp.nstr(v,50) for v in routes[-1]])
            results.append(result)
    with mp.workdps(110):
        delta = max(abs(mp.mpf(v)-mp.mpf(w)) for v,w in zip(results[0]['final_residual'],results[1]['final_residual']))
        assert delta<mp.mpf('1e-40')
    results[-1]['max_absolute_precision_step_difference'] = float(delta)
    return results[-1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((CACHE/'report.json').read_text())
    path = CACHE/'operators.npz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==metadata['hashes'][str(path.relative_to(ROOT))]
    initialize()
    nt = len(metadata['train'])
    assert nt==1728
    points = C['points'][:nt]
    rp = 1+np.sqrt(1-.85**2)
    local = np.array([[m[i,j] for i,j in COMPONENTS] for m in C['operators'][:nt]])
    expanded = np.array([op@basis_jets(x,u,30,30,rp) for op,(x,u) in zip(local,points)])
    targets = np.array([[m[i,j] for i,j in COMPONENTS] for m in C['targets'][:nt]])
    residual = expanded@COEFFICIENTS.ravel()-targets
    scaled = abs(residual*frame_scale(points,4,rp))
    objective_scores = np.max(scaled/np.array(F['component_norms']),axis=1)
    scaled_scores = np.max(scaled,axis=1)
    objective_top = np.argsort(objective_scores)[-6:][::-1].tolist()
    scaled_top = np.argsort(scaled_scores)[-6:][::-1].tolist()
    selected = sorted(set(CONTROLS)|set(objective_top)|set(scaled_top))
    with ProcessPoolExecutor(max_workers=12,initializer=initialize) as pool:
        rows = list(pool.map(audit,[(i,residual[i]) for i in selected]))
    paths = [Path(__file__),FIT,CACHE/'report.json',path,INPUT]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_refinement.py','sgb_rotating_pilot.py','sgb_spectral_precision_audit.py',
              'sgb_operator_precision_audit.py','sgb_source_precision_audit.py','sgb_rotating_decay_weights.py',
              'sgb_rotating_fit_diagnostics.py','sgb_rotating_clustered.py','sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=rows,selection=dict(objective_top=objective_top,scaled_top=scaled_top,controls=list(CONTROLS),selected=selected),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Original training rows only, fixed degree30 fit. Uncorrected residual precision decomposition. Geometry at fixed binary64 r; perturbation spectral jets at stored x, scalar at rp/r. No refit, no holdout-based selection. Contribution maxima need not add; signed vectors telescope.')
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Original-training audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
