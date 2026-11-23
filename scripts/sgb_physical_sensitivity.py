"""Frozen corrected-design QR/SVD sensitivity audit, with singular-pair checks."""
import argparse
import json
from pathlib import Path

import numpy as np
import scipy
from scipy import linalg
import sgb_physical_qr as qr

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-sensitivity-v1'
PROTOCOL = ROOT/'docs/sgb_physical_sensitivity_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['arm'] == 'corrected'
    design_path = ROOT/protocol['design']
    with np.load(design_path) as saved:
        matrix = saved['corrected_design']
        columns = saved['corrected_columns']
    assert matrix.shape == (18504,1543)
    print('Economic QR of unchanged corrected design', flush=True)
    Q, R = linalg.qr(matrix, mode='economic', check_finite=True)
    print('SVD of triangular factor', flush=True)
    U, singular, Vt = linalg.svd(R, full_matrices=False, lapack_driver='gesdd', check_finite=True)
    selected = np.arange(len(singular)-1, len(singular)-4, -1)
    right = Vt[selected].T.copy()
    left = Q@U[:,selected]
    for i in range(3):
        sign = 1 if right[np.argmax(abs(right[:,i])),i] >= 0 else -1
        right[:,i] *= sign
        left[:,i] *= sign
    del Q, U, R, Vt
    wide = matrix.astype(np.longdouble)
    rw, lw = right.astype(np.longdouble), left.astype(np.longdouble)
    values = singular[selected].astype(np.longdouble)
    forward = wide@rw-lw*values
    adjoint = wide.T@lw-rw*values
    norm = lambda x: np.sqrt(np.sum(x*x, axis=0, dtype=np.longdouble))
    forward_norm, adjoint_norm = norm(forward), norm(adjoint)
    gram_left = np.max(abs(lw.T@lw-np.eye(3,dtype=np.longdouble)))
    gram_right = np.max(abs(rw.T@rw-np.eye(3,dtype=np.longdouble)))
    arithmetic = bool(np.max(forward_norm)/singular[0] < 1e-12 and
                      np.max(adjoint_norm)/singular[0] < 1e-12 and
                      max(gram_left,gram_right) < 1e-10)
    resolved = bool(np.max(forward_norm/values) < 1e-3 and np.max(adjoint_norm/values) < 1e-3)
    arrays = dict(singular_values=singular, indices=selected, right=right, left=left,
                  columns=columns, forward_residual=forward, adjoint_residual=adjoint)
    assert all(np.isfinite(value).all() for value in arrays.values())
    assert qr.inputs() == manifest
    hashes = {str(path.relative_to(ROOT)):qr.digest(path) for path in (Path(__file__), PROTOCOL, design_path, Path(qr.__file__))}
    result = dict(passed=arithmetic, selected_pairs_resolved=resolved,
                  shape=list(matrix.shape), condition_number=float(singular[0]/singular[-1]),
                  sigma_max=float(singular[0]), selected_singular_values=[float(v) for v in values],
                  forward_residual_l2=[str(v) for v in forward_norm],
                  adjoint_residual_l2=[str(v) for v in adjoint_norm],
                  forward_relative_to_sigma=[str(v) for v in forward_norm/values],
                  adjoint_relative_to_sigma=[str(v) for v in adjoint_norm/values],
                  gram_left_max=str(gram_left), gram_right_max=str(gram_right),
                  numpy=np.__version__, scipy=scipy.__version__,
                  longdouble_bits=int(np.finfo(np.longdouble).nmant+1),
                  hashes=hashes, input_manifest=manifest,
                  scope='Frozen corrected-design coordinate condition and three smallest singular pairs, not physical field uncertainty, admissible homogeneous modes, or continuum error bound. No fit changes.')
    path, archive = OUT/'report.json', OUT/'vectors.npz'
    if args.verify:
        with np.load(archive) as saved:
            matches = {key:bool(np.array_equal(saved[key],value)) for key,value in arrays.items()}
        if not all(matches.values()):
            with (OUT/'failed-replay-vectors.npz').open('xb') as stream:
                np.savez_compressed(stream, **arrays)
            with (OUT/'failed-replay.json').open('x') as stream:
                stream.write(json.dumps(dict(matches=matches,observed=result),indent=2)+'\n')
        assert all(matches.values()), matches
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with archive.open('xb') as stream:
            np.savez_compressed(stream, **arrays)
    result['array_sha256'] = qr.digest(archive)
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key not in ('hashes','input_manifest')},indent=2),flush=True)
    assert arithmetic


if __name__ == '__main__':
    main()
