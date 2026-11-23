"""Accuracy audit at proposed new radial coverage, before any expanded fit."""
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
from sgb_source_precision_audit import source_at
from sgb_operator_precision_audit import mp_ricci
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-coefficient-radial-sequence-v1/degree-26.json'
OUT = ROOT/'data/derived/sgb-near-horizon-assembly-audit-v2'
POINTS = [(x,u) for x in (.9923,.9967,.9987) for u in (.137,.947)]


def audit(point):
    assembly.init_worker()
    x,u = point
    op,target = assembly.assemble(point)
    fit = json.loads(FIT.read_text())['rows'][0]
    rp = 1+np.sqrt(1-.85**2)
    r = rp/x
    jets = basis_jets(x,u,fit['n'],fit['lmax'],rp)@np.array(fit['coefficients'])
    scale = frame_scale(np.array([point]),4,rp)[0]
    references = []
    for digits in (80,100):
        with mp.workdps(digits):
            av,rv,uv,pv = map(lambda v:mp.mpf(float(v)),(.85,r,u,rp))
            bg = list(map(mp.mpf,assembly.BACKGROUND(av,rv,uv)))
            mapping = np.asarray(assembly.MAPPING(av,rv,uv),dtype=object)
            step = mp.mpf('1e-35' if digits==80 else '1e-45')
            columns = []
            for k in range(24):
                ricci = mp_ricci([v+mp.j*step*mp.mpf(mapping[i,k]) for i,v in enumerate(bg)])
                columns.append([mp.im(ricci[i,j])/step for i,j in COMPONENTS])
            reference_op = [[columns[k][j] for k in range(24)] for j in range(8)]
            ells = sorted(assembly.COEFFICIENTS)
            scalar = np.array([assembly.COEFFICIENTS[ell] for ell in ells]).T
            source,vacuum,pde = source_at(assembly.BACKGROUND,av,rv,uv,spectral_jets(scalar,ells,pv/rv,uv,pv))
            reference_target = [source[i,j] for i,j in COMPONENTS]
            references.append(dict(op=[[mp.nstr(v,45) for v in row] for row in reference_op],
                                   target=[mp.nstr(v,45) for v in reference_target]))
            if digits==100:
                op_errors,source_errors,action_errors,residuals,rounding_errors = [],[],[],[],[]
                for j,(i,k) in enumerate(COMPONENTS):
                    weight = mp.mpf(float(scale[j]))
                    op_errors.append(max(abs(mp.mpf(float(v))-w) for v,w in zip(op[i,k],reference_op[j]))*weight)
                    source_errors.append(abs(mp.mpf(float(target[i,k]))-reference_target[j])*weight)
                    reference_action = mp.fsum(v*mp.mpf(float(w)) for v,w in zip(reference_op[j],jets))
                    double_op_action = mp.fsum(mp.mpf(float(v))*mp.mpf(float(w)) for v,w in zip(op[i,k],jets))
                    rounded_action = mp.fsum(mp.mpf(float(v))*mp.mpf(float(w)) for v,w in zip(reference_op[j],jets))
                    rounding_errors.append(abs(rounded_action-reference_action)*weight)
                    action_errors.append(abs(double_op_action-reference_action)*weight)
                    residuals.append(abs(reference_action-reference_target[j])*weight)
                result = dict(x=x,u=u,max_scaled_operator_entry_error=float(max(op_errors)),
                              max_scaled_source_error=float(max(source_errors)),
                              max_scaled_operator_action_error=float(max(action_errors)),
                              max_scaled_high_precision_operator_rounding_error=float(max(rounding_errors)),
                              max_scaled_reference_residual_frozen_jets=float(max(residuals)),
                              max_background_ricci=float(vacuum),scalar_pde_abs=float(pde))
    with mp.workdps(100):
        precision = max(abs(mp.mpf(v)-mp.mpf(w)) for a,b in zip(references[0]['op'],references[1]['op']) for v,w in zip(a,b))
        precision = max(precision,max(abs(mp.mpf(v)-mp.mpf(w)) for v,w in zip(references[0]['target'],references[1]['target'])))
        assert precision<mp.mpf('1e-30')
    result['max_absolute_precision_step_difference'] = float(precision)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    old = json.loads((ROOT/'data/derived/sgb-angular-density-cache-v1/report.json').read_text())
    assert not set(POINTS).intersection(map(tuple,old['test']))
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(audit,POINTS))
    paths = [Path(__file__),FIT,INPUT]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_refinement.py','sgb_rotating_pilot.py','sgb_spectral_precision_audit.py',
              'sgb_source_precision_audit.py','sgb_operator_precision_audit.py','sgb_kerr_source.py',
              'sgb_linear_metric_operator.py','sgb_rotating_decay_weights.py','sgb_rotating_fit_diagnostics.py','sgb_rotating_clustered.py')]
    report = dict(rows=rows,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Six proposed coverage points, not new fit or complete angular audit. Geometry compared at exact same binary64 a/r/u. Operator action uses frozen binary64 jets with high-precision contraction. Source comparison also includes scalar evaluation arithmetic. Does not bound basis/fit/truncation error.')
    out = OUT/'report.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Near-horizon assembly audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__ == '__main__':
    main()

