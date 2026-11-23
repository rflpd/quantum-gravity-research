"""Experimental factorized products; not approved for production substitution."""
from dataclasses import dataclass

import numpy as np
from scipy.linalg import svd

from holographic_bulk_local_blas import LocalBlasExterior


@dataclass(frozen=True)
class Factors:
    left: np.ndarray
    right: np.ndarray


class FactorProducts:
    def __init__(self, dense):
        self.dense = dense

    def product(self, a, b):
        if not isinstance(b, Factors):
            return self.dense.product(a, b)
        return self.dense.product(self.dense.product(a, b.left), b.right)


class FactorizedExterior(LocalBlasExterior):
    def __init__(self, *, rank=64, **kwargs):
        if isinstance(rank, bool) or not isinstance(rank, int) or rank < 1:
            raise ValueError('Require a positive integer factor rank.')
        super().__init__(**kwargs)
        if rank > min(len(self.pk), len(self.pq)):
            raise ValueError('Rank exceeds multiplier dimensions.')
        self.rank = rank
        self.local_blas = FactorProducts(self.local_blas)
        self.cached_depth = None
        self.cached_factors = None
        self.cached_matrices = None

    def multipliers(self, z):
        # Cache one depth only; all constructor parameters must remain fixed.
        if not np.isscalar(z) or not np.isfinite(z) or z <= self.weight.radius:
            raise ValueError('Require finite exterior depth.')
        if self.cached_depth == z:
            return self.cached_factors
        matrices = super().multipliers(z)
        factors = []
        for matrix in matrices:
            u, s, vh = svd(matrix, full_matrices=False, check_finite=True)
            left = np.ascontiguousarray(u[:, :self.rank]*s[:self.rank])
            right = np.ascontiguousarray(vh[:self.rank])
            left.setflags(write=False)
            right.setflags(write=False)
            matrix.setflags(write=False)
            factors.append(Factors(left, right))
        self.cached_depth, self.cached_factors, self.cached_matrices = z, tuple(factors), matrices
        return self.cached_factors
