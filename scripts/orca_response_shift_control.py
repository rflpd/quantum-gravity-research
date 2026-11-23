"""Overlap operator and information-loss control; not an ORCA nuisance fit."""
import hashlib
import json
from pathlib import Path
import numpy as np


def overlap(edges, scale):
    edges = np.asarray(edges, dtype=float)
    if edges.ndim != 1 or len(edges)<2 or not np.all(np.isfinite(edges)) or np.any(np.diff(edges)<=0) or not np.isfinite(scale) or scale<=0:
        raise ValueError('Invalid bin edges or scale')
    lo, hi = edges[:-1]*scale, edges[1:]*scale
    lengths = np.maximum(0, np.minimum(edges[1:,None],hi)-np.maximum(edges[:-1,None],lo))
    return lengths/(hi-lo)[None,:]


def main():
    edges = np.array([1.,2.,4.])
    transform = overlap(edges,2.)
    # Two unresolved subchannels with different energy dependence of C.
    coefficients = np.array([[1.,3.],[2.,4.]])
    response_a = np.array([[1.,0.],[0.,0.]])
    response_b = np.array([[0.,1/3],[0.,0.]])
    before_a = np.sum(coefficients*response_a,axis=1)
    before_b = np.sum(coefficients*response_b,axis=1)
    np.testing.assert_array_equal(before_a,before_b)
    after_a = np.sum(coefficients*(transform@response_a),axis=1)
    after_b = np.sum(coefficients*(transform@response_b),axis=1)
    assert not np.allclose(after_a,after_b)
    report = dict(scope='Algebraic non-identifiability example, not measured ORCA coefficients',
        edges=edges.tolist(), scale=2., coefficients=coefficients.tolist(),
        response_a=response_a.tolist(),response_b=response_b.tolist(),
        equal_released_weight=before_a.tolist(),shifted_weight_a=after_a.tolist(),
        shifted_weight_b=after_b.tolist(),naive_shift_of_weight=(transform@before_a).tolist(),
        conclusion='Marginal weights alone do not generally determine a shift of their underlying response',
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out=Path('data/derived/orca-response-shift-control-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
