# RN Response Pilot: Pre-run Contract

The user approved the response-audit recommendation on 2026-09-18. This new
batch authorizes numerical evaluation of the recovered mathematical formulas,
not unrestricted Mathematica execution. Earlier audit-only prohibitions and
records remain intact for that earlier batch.

## Scope And Gates

Use the frozen `config/discovery_rn_response_pilot_v1.json`: M=1,
kappa4^2=2, ell=2, g=2, fixed-M,Q microcanonical comparison. Three baseline
charges, two parities, three polynomial degrees and two arithmetic precisions
give 36 baseline cases. Track the fundamental branch from Q=0; do not select
whichever eigenvalue gives a desired correction. Recompute the Schwarzschild
reference with the installed qnm continued-fraction implementation.

Implement Chebyshev-Lobatto collocation on y in [0,1], including the endpoint
regularity equations. Only moderate charges are included; this is not the
paper's n=300, 100-digit near-extremal reproduction. Start from a double-
precision quadratic eigenvalue seed and refine the frequency/eigenvector
together with mpmath. Normalize Y(0)=1. Check polynomial differentiation,
grid and precision drift, the independent Schwarzschild frequency, parity
isospectrality, and residuals on points not used for collocation.

Independently transform the axial master potential
`V=ell(ell+1)/r^2-(3M+sqrt(9M^2+4Q^2 mu^2))/r^3+4Q^2/r^4`
using the published boundary factor. Compare its p/q/r ratios to the archive
at interior points. Check aOmega=-d_omega r and bOmega=-d_omega q in the
archive normalization; do not count the frequency dependence twice.

Only if every baseline gate passes, run 16 response cases (two charges,
two parities, two degrees, two precisions). Solve the bordered linear system
for c4 through c8. Require linear residual, grid/precision drift, c4 null,
the invariant null c5+0.5c7-2c8, and the even-parity axion null c7-2c8.
These follow at kappa4^2=2 from the three invariant vectors. No control is
discarded because it fails. If they pass, report the H,A,B coefficients of
the scalar/Dirac lifetime expressions; H is not set to zero and no physical
particle mass/charge is selected. Numerical drift estimates are not rigorous
error bounds or EFT truncation estimates. No discovery claim is authorized.

## Input Handling And Resources

Read only the previously hashed ZIP. Parse assignment boundaries, then a
restricted arithmetic grammar: integer literals, named variables, +,-,*,/,
integer powers, parentheses and Sqrt. Reject other syntax before evaluation.
Use Python's AST parser on a narrowly translated expression and a whitelisted
arithmetic interpreter, never eval/exec, imports, notebooks or Wolfram kernels.
Archive equations are numerical inputs, not executable general-purpose code.
Preserve source expression hashes and check integer arithmetic is promoted
before division so no double precision enters high-precision coefficients.

One new dependency is allowed: the 536,198-byte mpmath 1.3.0 wheel, verified
against its PyPI SHA-256, retained locally and installed without dependencies.
Its pinned requirement and installation log must be saved. No bulk data,
observations, holdouts, samplers, external fits, paid service or outreach.

Use at most 12 processes, one inner thread each, below the machine's 32-thread
limit. Independent parity/grid/precision chains may run concurrently; charge
continuation within each chain is sequential. Resource limits are in the
manifest. Keep run directories immutable, checkpoint completed jobs, preserve
failures, enforce wall limits, and do not automatically enlarge a failed
pilot. Freeze the manifest and this contract before any mode output is seen.
Implementation fixes may be rerun only with the failed attempt retained and
the code change documented; a failed scientific tolerance is not a bug fix.

Primary method: Boyce-Santos, JHEP12(2025)017, Eqs. (2.14)-(2.16), (3.17),
Sec. 4.1 and Appendix A. The supplement is attributed to its authors; our
collocation, safety parser, tests and numerical diagnostics are local code.
The broader quantum-gravity programme remains open regardless of pilot success.
