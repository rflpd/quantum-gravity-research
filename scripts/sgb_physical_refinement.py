"""Three retained residual corrections for the actual physical baseline fit."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy import linalg

import sgb_physical_qr as qr

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-refinement-v2'
PROTOCOL = ROOT/'docs/sgb_physical_refinement_protocol.json'


def wide(value):
    num, den = value.as_integer_ratio()
    return mp.mpf(num)/den


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    protocol = json.loads(PROTOCOL.read_text())
    design_path = ROOT/protocol['design']
    rhs_path = ROOT/protocol['rhs']
    fit_path = ROOT/'data/derived/sgb-physical-qr-v1/baseline/corrected-0/solve.npz'
    fit_report_path = fit_path.parent/'report.json'
    fit_report = json.loads(fit_report_path.read_text())
    assert fit_report['level'] == 'baseline' and fit_report['arm'] == 'corrected'
    assert qr.digest(fit_path) == fit_report['array_sha256']
    with np.load(design_path) as saved:
        matrix, columns = saved['corrected_design'], saved['corrected_columns']
    with np.load(rhs_path) as saved:
        rhs = saved['rhs']
    with np.load(fit_path) as saved:
        initial = saved['solution']
    assert matrix.shape == (18504, 1543) and rhs.shape == (18504,)
    assert np.isfinite(matrix).all() and np.isfinite(rhs).all()
    wide_matrix, wide_rhs = matrix.astype(np.longdouble), rhs.astype(np.longdouble)
    current = initial.astype(np.longdouble)
    states, corrections, spot_errors = [], [], []
    spot_indices = np.linspace(0, len(rhs)-1, 32, dtype=int).tolist()
    for iteration in range(protocol['iterations'] + 1):
        residual = wide_rhs - wide_matrix @ current
        gradient = wide_matrix.T @ residual
        errors = []
        with mp.workdps(80):
            coefficients = [wide(v) for v in current]
            for index in spot_indices:
                exact = wide(float(rhs[index])) - mp.fsum(
                    wide(float(matrix[index, j])) * coefficients[j]
                    for j in range(matrix.shape[1]))
                errors.append(float(abs(wide(residual[index]) - exact)))
        state = dict(iteration=iteration,
                     residual_max=float(np.max(abs(residual))),
                     residual_l2=float(np.sqrt(np.sum(residual * residual, dtype=np.longdouble))),
                     gradient_max=float(np.max(abs(gradient))),
                     change_from_initial_max=float(np.max(abs(current - initial.astype(np.longdouble)))),
                     mp_spot_residual_max=max(errors), mp_spot_indices=spot_indices)
        states.append(state)
        print(json.dumps(state), flush=True)
        if iteration < protocol['iterations']:
            correction, _, rank, singular = linalg.lstsq(matrix, np.asarray(residual, dtype=float),
                                                          cond=1e-11, lapack_driver='gelsy',
                                                          check_finite=True)
            assert int(rank) == matrix.shape[1] and np.isfinite(correction).all()
            corrections.append(correction)
            current = current + correction.astype(np.longdouble)
    arrays = dict(solutions=np.asarray([current for current in []], dtype=np.longdouble),
                  corrections=np.asarray(corrections), columns=columns)
    # Recompute retained state vectors in a second pass so the archive stores all iterates.
    retained = []
    current = initial.astype(np.longdouble)
    retained.append(current.copy())
    for correction in corrections:
        current = current + correction.astype(np.longdouble)
        retained.append(current.copy())
    arrays['solutions'] = np.asarray(retained)
    paths = [Path(__file__), PROTOCOL, design_path, rhs_path, fit_path, fit_report_path,
             ROOT/'data/derived/sgb-physical-qr-v1/manifest.json',
             ROOT/'data/derived/sgb-physical-qr-v1/comparison.json']
    hashes = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    result = dict(passed=True, states=states, iterations=protocol['iterations'], rcond=1e-11,
                  driver='scipy.linalg.lstsq gelsy', hashes=hashes, manifest=manifest,
                  scope='Actual physical RHS on frozen corrected baseline matrix. Initial solution plus three binary64 residual corrections with longdouble accumulation. No best-iterate selection or physical qualification.')
    archive, report_path = OUT/'states.npz', OUT/'report.json'
    if args.verify:
        with np.load(archive) as saved:
            assert all(np.array_equal(saved[key], value) for key, value in arrays.items())
        result['array_sha256'] = hashlib.sha256(archive.read_bytes()).hexdigest()
        assert json.loads(report_path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with archive.open('xb') as stream:
            np.savez_compressed(stream, **arrays)
        result['array_sha256'] = hashlib.sha256(archive.read_bytes()).hexdigest()
        with report_path.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(states=states, array_sha256=result['array_sha256']), indent=2), flush=True)


if __name__ == '__main__':
    main()
