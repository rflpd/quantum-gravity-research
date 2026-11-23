"""Fixed-fit selected-row rounding decomposition, not a continuum error bound."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_native_paired_design as build

ROOT = build.ROOT
OUT = ROOT / 'data/derived/sgb-native-rounding-budget-v1'
QR = ROOT / 'data/derived/sgb-native-paired-qr-v1'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def exact(value):
    numerator, denominator = value.as_integer_ratio()
    return mp.mpf(numerator) / denominator


def evaluate(task):
    arm, local, component = task
    index = int(SELECTED[local])
    flat = index * 8 + component
    outcomes = []
    for digits in (80, 100):
        with mp.workdps(digits):
            z = [exact(v) for v in SOLUTIONS[arm]]
            a = [exact(v) for v in MATRICES[arm][local, component]]
            scale = exact(SCALE[index, component])
            norm = exact(NORMS[component])
            native = [exact(v) * scale / norm / exact(c)
                      for v, c in zip(PRODUCTS[arm][local, component], COLUMNS[arm])]
            source_exact = mp.mpf(EXACT[index, component].split('/')[0])
            if '/' in EXACT[index, component]:
                source_exact /= mp.mpf(EXACT[index, component].split('/')[1])
            source_float = exact(TARGETS[index, component])
            rhs = exact(RHS[flat])
            rhs_native = source_exact * scale / norm
            matrix_change = mp.fsum((v - w) * q for v, w, q in zip(a, native, z))
            source_change = (source_float - source_exact) * scale / norm
            rhs_change = rhs - source_float * scale / norm
            residual_float = mp.fsum(v * q for v, q in zip(a, z)) - rhs
            residual_native = mp.fsum(v * q for v, q in zip(native, z)) - rhs_native
            closure = residual_float - residual_native - matrix_change + source_change + rhs_change
            if abs(closure) >= mp.mpf('1e-65'):
                raise ValueError('Decomposition closure failed')
            values = dict(float_design_residual=residual_float,
                          stored_action_residual=residual_native,
                          matrix_normalization_and_cast=matrix_change,
                          source_binary64_cast=source_change,
                          rhs_weighting_and_cast=rhs_change,
                          total_rounding_effect=matrix_change-source_change-rhs_change)
            outcomes.append({key: mp.nstr(value, 50) for key, value in values.items()})
    if outcomes[0] != outcomes[1]:
        raise ValueError('80/100 precision disagreement')
    return dict(arm=arm, point_index=index, component=component,
                x=float(POINTS[index, 0]), u=float(POINTS[index, 1]),
                values=outcomes[1], precision_agrees=True)


def main():
    global SELECTED, POINTS, SCALE, NORMS, EXACT, TARGETS, RHS
    global SOLUTIONS, MATRICES, PRODUCTS, COLUMNS
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if __debug__ is False:
        raise RuntimeError('Run without Python optimization')
    design_path = build.OUT / 'design.npz'
    source_path = build.combined.OUT / 'operators.npz'
    paths = [Path(__file__), Path(build.__file__), design_path, source_path,
             build.OUT/'report.json', QR/'comparison.json']
    report = json.loads((build.OUT/'report.json').read_text())
    assert digest(design_path) == report['array_sha256']
    for name, value in report['manifest']['hashes'].items():
        assert digest(ROOT/name) == value
    audit = json.loads((QR/'comparison.json').read_text())
    for name, value in audit['hashes'].items():
        assert digest(ROOT/name) == value
    SOLUTIONS, MATRICES, PRODUCTS, COLUMNS = {}, {}, {}, {}
    with np.load(source_path) as source:
        EXACT = source['exact_targets']
        TARGETS = source['targets'].astype(float)
    with np.load(design_path) as design:
        SELECTED, POINTS, NORMS, RHS = [design[k] for k in ('selected', 'points', 'norms', 'rhs')]
        p = float(1+np.sqrt(1-.85**2))
        SCALE = build.combined.pilot.physics.frame_scale(POINTS, 4, p).astype(np.longdouble)
        for arm in ('raw', 'corrected'):
            solutions = []
            for run in (0, 1):
                path = QR/f'{arm}-{run}'/'solve.npz'
                paths.append(path)
                with np.load(path) as saved:
                    solutions.append(saved['solution'])
                    assert np.array_equal(saved['columns'], design[f'{arm}_columns'])
            assert np.array_equal(*solutions)
            SOLUTIONS[arm] = solutions[0]
            PRODUCTS[arm] = design[f'{arm}_selected_products']
            COLUMNS[arm] = design[f'{arm}_columns']
            MATRICES[arm] = design[f'{arm}_design'].reshape(len(POINTS), 8, -1)[SELECTED]
            reconstructed = np.asarray(PRODUCTS[arm]*SCALE[SELECTED, :, None]
                                       /NORMS[None, :, None]/COLUMNS[arm], dtype=float)
            assert np.array_equal(reconstructed, MATRICES[arm])
    hashes = {str(p.relative_to(ROOT)): digest(p) for p in paths}
    tasks = [(arm, i, k) for arm in ('raw', 'corrected') for i in range(len(SELECTED)) for k in range(8)]
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        records = list(pool.map(evaluate, tasks))
    with mp.workdps(100):
        summary = {arm: {key: mp.nstr(max(abs(mp.mpf(row['values'][key]))
                                          for row in records if row['arm'] == arm), 50)
                         for key in records[0]['values']}
                   for arm in ('raw', 'corrected')}
    assert hashes == {str(p.relative_to(ROOT)): digest(p) for p in paths}
    result = dict(passed=True, hashes=hashes, records=records, summary=summary,
                  precision=[80, 100], serialized_digits=50, workers=32,
                  points='Existing 19 selected training points, all eight components, both arms; repeated solutions verified identical.',
                  scope='Exact-ratio arithmetic on stored longdouble actions, float weights, stored column norms and binary64 fit. Not a fresh native operator evaluation. Matrix term combines normalization arithmetic and binary64 cast. Source term isolates exact rational to binary64 rounding; RHS term combines weighting and final cast. Does not bound action-storage, operator, map, fit conditioning, truncation, off-grid or physical errors. No fit or threshold selection.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == '__main__':
    main()
