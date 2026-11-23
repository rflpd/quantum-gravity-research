"""Independent algebraic baseline for the pinned exact CP notebook, no solver."""
import hashlib
import json
from pathlib import Path
import numpy as np


def apply_channel(choi, state):
    # Convention J[out,in;out',in']; contraction requires input transpose.
    return np.einsum('aibj,ij->ab', choi.reshape(4, 4, 4, 4), state)


def main():
    source = Path('data/raw/gme-channel-sources-v1/completely-positive-time-evolution.ipynb')
    out = Path('data/derived/gme-exact-channel-baseline-v1')
    out.mkdir(exist_ok=False)
    g, hbar, mass, d, dx, time = 6.674e-11, 1.055e-34, 1e-14, 4.5e-4, 2.5e-4, 2.5
    phases = time * g * mass**2 / (hbar * np.array([d, d+dx, d-dx, d]))
    unitary = np.diag(np.exp(1j * phases))
    vector = unitary.reshape(-1)
    choi = np.outer(vector, vector.conj())
    tensor = choi.reshape(4, 4, 4, 4)
    trace_residual = np.max(np.abs(np.einsum('aiaj->ij', tensor) - np.eye(4)))
    constraint_errors = []
    all_errors = []
    for i in range(4):
        for j in range(4):
            e = np.zeros((4, 4), dtype=complex)
            e[i, j] = 1
            expected = unitary @ e @ unitary.conj().T
            error = float(np.max(np.abs(apply_channel(choi, e) - expected)))
            all_errors.append(error)
            if i == j or (i ^ j) in (1, 2):
                # Literal notebook multiplication uses E_ji before input trace.
                literal = (choi @ np.kron(np.eye(4), e.T)).reshape(4, 4, 4, 4)
                result = np.einsum('aibi->ab', literal)
                constraint_errors.append(float(np.max(np.abs(result - expected))))
    psi = unitary @ (np.ones(4) / 2)
    state = np.outer(psi, psi.conj())
    ppt = state.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)
    ppt_eigenvalues = np.linalg.eigvalsh(ppt)
    # Independent pure-state Schmidt formula, not the partial-transpose routine.
    schmidt = np.linalg.svd(psi.reshape(2, 2), compute_uv=False)
    expected_ppt = np.sort([schmidt[0]**2, schmidt[1]**2,
                            schmidt.prod(), -schmidt.prod()])
    phase_invariant = phases[0] + phases[3] - phases[1] - phases[2]
    negativity = abs(np.sin(phase_invariant / 2)) / 2
    assert trace_residual < 1e-14
    assert len(constraint_errors) == 12
    assert max(constraint_errors + all_errors) < 1e-14
    assert np.linalg.eigvalsh(choi).min() > -1e-14
    np.testing.assert_allclose(ppt_eigenvalues, expected_ppt, atol=1e-14)
    np.testing.assert_allclose(-ppt_eigenvalues[0], negativity, atol=1e-14)
    np.testing.assert_allclose(apply_channel(choi, np.ones((4, 4))/4), state, atol=1e-14)
    report = dict(
        status='ideal_unitary_feasible_baseline_not_SDP_optimality_or_experiment',
        source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        notebook_constraints_checked=len(constraint_errors),
        max_constraint_error=max(constraint_errors),
        max_matrix_unit_error=max(all_errors),
        trace_preservation_error=float(trace_residual),
        choi_eigenvalues=np.linalg.eigvalsh(choi).tolist(),
        partial_transpose_eigenvalues=ppt_eigenvalues.tolist(),
        schmidt_check_error=float(np.max(np.abs(expected_ppt-ppt_eigenvalues))),
        phase_invariant_rad=float(phase_invariant), negativity=float(negativity),
        assumptions=['exact Newtonian phases', 'exact basis-state preservation',
                     'completely positive trace-preserving channel',
                     'initial pure product state', 'no calibrated experimental inputs'],
    )
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
