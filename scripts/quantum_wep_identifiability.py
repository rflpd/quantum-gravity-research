"""Conditional switching-design algebra; no experimental data or inference."""
import json
from pathlib import Path
import hashlib
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/quantum-wep-identifiability-v1'


def calculate():
    s=np.array([1,-1,1,-1],dtype=int)
    t=np.array([1,1,-1,-1],dtype=int)
    one=np.ones(4,dtype=int)
    h=np.column_stack((one,s,t,s*t))
    design=np.column_stack((one,one,s,t,s*t))
    null=np.array([1,-1,0,0,0],dtype=int)
    if not np.array_equal(h.T@h,4*np.eye(4,dtype=int)) or np.any(design@null):
        raise AssertionError('Switching algebra failed')
    rank=int(np.linalg.matrix_rank(design))
    if rank!=4:raise AssertionError('Unexpected rank')
    mean_weights=np.ones(4)/4
    return dict(status='CONDITIONAL_IDENTIFIABILITY_OBSTRUCTION',
        model='phase(s,t)=q+b0+a*s+b*t+c*s*t, q=S*eta with fixed known S',
        parameter_order=['q','b0','a','b','c'],design=design.tolist(),
        rank=rank,parameter_count=5,null_direction=null.tolist(),
        contrast_transform=(h.T/4).tolist(),
        averaged_parameter_response=(mean_weights@design).tolist(),
        assumptions=['same known scale factor in all configurations','unrestricted common instrumental phase offset',
                     'additive idealized switch-odd terms; not a full instrument likelihood'],
        consequences=['switch average retains q+b0, not q alone','additional repeats do not remove this exact degeneracy',
                      'independent common-offset calibration or a known distinct signal modulation is required'],
        actual_data_analyzed=False,published_analysis_refuted=False,new_physics=False)


if __name__=='__main__':
    if OUT.exists():raise FileExistsError('Preserve control')
    result=calculate()
    OUT.mkdir()
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
