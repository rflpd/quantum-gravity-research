"""Independent Gaussian marginalization check with shared unit-normal quadratures."""

import numpy as np
from scipy.linalg import cholesky, cho_solve, solve_triangular


def marginal_log_likelihood(strains, factors, designs):
    """Return log p(y|M,C), omitting only the parameter-independent 2*pi term.

    Each detector is independent conditional on the SAME quadratures q~N(0,I).
    The supplied design includes the physical amplitude scale.
    """
    if not (len(strains) == len(factors) == len(designs)) or not len(strains):
        raise ValueError("Expected aligned nonempty detector inputs")
    rank = designs[0].shape[1]
    precision, rhs, noise = np.eye(rank), np.zeros(rank), 0.
    for y, factor, design in zip(strains, factors, designs):
        y, factor, design = map(np.asarray, (y, factor, design))
        if y.ndim != 1 or factor.shape != (len(y), len(y)) or design.shape != (len(y), rank):
            raise ValueError("Incompatible detector dimensions")
        if not all(np.isfinite(x).all() for x in (y, factor, design)) or np.any(np.diag(factor) <= 0):
            raise ValueError("Nonfinite input or invalid Cholesky diagonal")
        if not np.array_equal(factor, np.tril(factor)):
            raise ValueError("Expected lower Cholesky factor")
        white_y = solve_triangular(factor, y, lower=True)
        white_design = solve_triangular(factor, design, lower=True)
        precision += white_design.T @ white_design
        rhs += white_design.T @ white_y
        noise -= .5 * (white_y @ white_y) + np.log(np.diag(factor)).sum()
    chol = cholesky(precision, lower=True)
    return float(noise + .5 * rhs @ cho_solve((chol, True), rhs) - np.log(np.diag(chol)).sum())
