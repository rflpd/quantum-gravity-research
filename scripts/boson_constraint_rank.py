"""Local phase tangent rank, not a physical posterior or detector Fisher matrix."""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def design(x):
    # Parameters: phase offset, carrier, log-chirp amplitude, log scale, correction.
    h = x/(1+x)
    return np.column_stack((np.ones_like(x), x, np.log1p(x), -h, h))


def main():
    previous = json.loads((ROOT/'data/derived/boson-phase-gate-v1/checks.json').read_text())
    x = np.linspace(0, 1, 1001)
    matrix = design(x)
    normalized = matrix/np.linalg.norm(matrix, axis=0)
    prior = np.array([[0., 0., 0., 1., 0.]])
    r = previous['b_Hz']/previous['a_Hz']
    result = dict(parameter_order=['offset', 'carrier', 'amplitude', 'log_scale', 'correction'],
                  phase_rank=int(np.linalg.matrix_rank(normalized)),
                  ideal_scale_constraint_rank=int(np.linalg.matrix_rank(np.vstack((normalized, prior)))),
                  null_vector=[0, 0, 0, 1, 1],
                  null_residual=float(np.max(abs(matrix@np.array([0, 0, 0, 1, 1])))),
                  singular_values=np.linalg.svd(normalized, compute_uv=False).tolist(),
                  correction_ratio=r, first_order_matching_scale_change=-r,
                  actual_fitted_scale_change=previous['nuisance_fit']['scale']-1,
                  scope='Ideal additional row demonstrates rank only; no observed timescale prior exists here')
    out = ROOT/'data/derived/boson-constraint-rank-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
