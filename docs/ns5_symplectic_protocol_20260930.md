# NS5 Canonical Data and Symplectic Flux Protocol

Frozen before numerical execution, September 30, 2026. Advance the approved
quantum-information goal by deriving the canonical structure missing from
the finite classical pulse calculation. Do not label a classical response a
quantum correlation. Keep the previous pulse reports and scripts unchanged.

## Questions and Scope

Derive a first-derivative representative of the retained action in the fixed
null chart, retaining its exact divergence. Recover all three evolution
equations; the two metric constraints remain imposed separately. Derive
the symplectic current and its off-shell variational identity. Compare the
potential with the parent covariant potential restricted to conformal
variations. This is not a completed null boundary action or gauge reduction.

Check whether the incoming amplitudes a,b alone span a symplectic subspace.
They control different initial segments with fixed corner geometry, so the
pullback is expected to vanish: neither opposite-leg variation changes any
field on that segment. This does not prohibit entanglement between two
independent physical modes; it means these data omit conjugate directions.

Complete four linear directions (f_u,g_u,f_v,g_v), where f is the prior
compact bump and g(s)=(s-0.25)*f(s)/0.3. Compute their initial Gram matrix
by independent adaptive quadrature, normalize it, propagate all four on the
exact vacuum, and check the complete two-leg future flux. No positive
frequency, Fock vacuum, tensor-factorization or global state is asserted.

## Numerical Checks

Use grids N=128,256,512, the existing finite domain, pulse, boundary focusing
and nonlinear solver. Linear modes use the existing algebraic diamond
scheme generalized to four boundary profiles. Midpoint edge integration
evaluates symplectic flux; the analytic initial integrals use scipy.quad.

For nonlinear checks use a=b=0.02 and centered amplitude derivatives with
epsilon=1e-5 on all grids, plus epsilon=5e-6 at N256. Reuse each baseline
within the derivative calculation. Retain gravity, varying X in the matter
potential, and matter terms separately. Initial flux should be exactly
zero for the a,b family. Record future matter-only flux as a deliberately
incomplete control, not a supposed conservation law. Independent cases may
run in up to 32 processes, one BLAS/OpenMP thread each. Store summaries,
not full grids. No existing report is overwritten.

Acceptance: all symbolic residuals zero; normalized analytic initial Gram
matrix within 1e-11 of two unit antisymmetric blocks; fine-grid full linear
flux max error below 1e-3 and smaller than N128; cross-leg initial pairing
exactly zero. Nonlinear full future flux absolute error below 1e-4 and
smaller than N128; changing epsilon at N256 shifts it by less than 1e-5.
Matter-only discrepancy is diagnostic, not required to exceed a tuned
threshold. Antisymmetry and zero self-pairing are unit-tested. Preserve any
failed result; do not relax thresholds to make this batch pass.

## Source and Interpretation Gates

Archive versioned primary papers 1906.08616v3 (Harlow and Wu) and
2008.10551v2 (Shi et al.), with retrieval receipts, byte counts and hashes.
The first explicitly excludes null boundaries; the second studies Einstein
gravity null boundaries, not our dilaton model. Use them for the general
variational framework and boundary cautions, not as a ready-made NS5 action.
Our model-specific algebra is derived locally.

Track the overall action coefficient C: multiplying the entire action by
C leaves source-free classical evolution unchanged but rescales the
symplectic form and its inverse. A numeric quantum commutator or covariance
cannot be inferred from the existing amplitude response alone. A quantum
state, physical normalization, complete mode/source prescription and the
gravitational boundary/gauge treatment remain necessary. The batch should
end with these precise next requirements, not another precision scan.
