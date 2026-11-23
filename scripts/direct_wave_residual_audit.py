"""Frozen residual projections onto declared unremoved modes; no detections."""
import hashlib
import json
from pathlib import Path

import numpy as np


def project(time, residual, calibration, poles):
    design = np.column_stack([np.exp(-1j*p*(time-5)) for p in poles])
    scales = np.linalg.norm(design[calibration],axis=0)
    normalized = design/scales
    coef, _, rank, singular = np.linalg.lstsq(normalized[calibration],residual[calibration],rcond=None)
    return normalized@coef, dict(rank=int(rank),condition=float(singular[0]/singular[-1]))


def main():
    base = Path('data/derived/direct-wave-nr-prediction-v1')
    report = json.loads((base/'report.json').read_text())
    sources = dict(high=Path('data/derived/direct-wave-pair-boundary-v1/report.json'),
                   low=Path('data/derived/direct-wave-resolution-filter-v1/report.json'))
    rows, inputs = [], {}
    for setting in report['results']:
        level=setting['level']
        frozen = next(r for r in json.loads(sources[level].read_text())
                      if r['sim']=='0305' and r['end']==140 and r['taper']==40)
        poles = {label:complex(*frozen['frequencies'][i])*frozen['mass']
                 for label,i in [('223',3),('retrograde220',7),('320',9)]}
        name=f"{level}_{setting['dt']}_{setting['end']}_{setting['model']}.npz"
        path=base/name
        inputs[name]=hashlib.sha256(path.read_bytes()).hexdigest()
        with np.load(path) as d:
            t,y,model=d['time'],d['target'],d['model']
        residual=y-model
        cal=(t>=-7)&(t<=5)
        hold=(t>5)&(t<=15)
        assert cal.sum()==setting['calibration_samples']
        assert hold.sum()==setting['prediction_samples']
        baseline=float(np.linalg.norm(residual[hold])/np.linalg.norm(y[hold]))
        assert abs(baseline-setting['prediction_relative_error'])<1e-12
        projections=[]
        for label,values in [(k,[v]) for k,v in poles.items()]+[('joint',list(poles.values()))]:
            fitted,diagnostics=project(t,residual,cal,values)
            projections.append(dict(mode=label,**diagnostics,
                calibration_residual_fraction=float(np.linalg.norm((residual-fitted)[cal])/np.linalg.norm(residual[cal])),
                prediction_relative_error=float(np.linalg.norm((residual-fitted)[hold])/np.linalg.norm(y[hold]))))
        rows.append(dict(level=level,dt=setting['dt'],end=setting['end'],model=setting['model'],
                         baseline_prediction=baseline,
                         prediction_to_calibration_target_norm=float(np.linalg.norm(y[hold])/np.linalg.norm(y[cal])),
                         prediction_residual_to_calibration_target_norm=float(np.linalg.norm(residual[hold])/np.linalg.norm(y[cal])),
                         projections=projections))
    out=Path('data/derived/direct-wave-residual-audit-v1')
    out.mkdir(exist_ok=False)
    result=dict(results=rows,inputs=inputs,
                pole_report_hashes={k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in sources.items()},
                scope='Exploratory projections with frozen source fit; not physical mode detection')
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    for r in rows:
        print(r['level'],r['dt'],r['end'],r['model'],r['baseline_prediction'],
              [(p['mode'],p['prediction_relative_error']) for p in r['projections']])


if __name__=='__main__':
    main()
