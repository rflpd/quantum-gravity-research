# Reduced state tangent test protocol

October 1, 2026. Frozen before running the new matrix comparisons.
Part of the active [bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
This is a finite-dimensional algebra test, not a regulated AdS field theory.

## Prediction

Let rho0 be a faithful density matrix, rho1 another normalized density
matrix, d=rho1-rho0, and B=rho0^(-1/2) d rho0^(-1/2). Then Tr(rho0 B)=0.
The normalized sandwich exponential

```text
sigma(t) = sqrt(rho0) exp(t B) sqrt(rho0) / Tr(rho0 exp(t B))
sigma(0) = rho0, sigma'(0) = d
sigma''(0) = sqrt(rho0) B^2 sqrt(rho0) - rho0 Tr(rho0 B^2) = c.
```

Compare this path with rho_aff(t)=rho0+t d. In the eigenbasis of rho0,

```text
Q(d) = (1/2) sum_ij |d_ij|^2 (log p_i-log p_j)/(p_i-p_j),
with diagonal/degenerate limit 1/p_i.
D(rho_aff(t)||rho0) = t^2 Q + O(t^3),
D(sigma(t)||rho0) = t^2 Q + O(t^3),
[t^2] S(rho_aff(t)) = -Q,
[t^2] S(sigma(t)) = (1/2) Tr(K0 c) - Q, K0=-log rho0.
```

The acceleration affects entropy but not relative entropy's Hessian.
The coefficient convention has NO hidden factor of two: c is the second
derivative, and Q is the coefficient of t^2, half the second derivative.
At order G, matching d at G=0 is insufficient; the reference and tangent
must also match through their relevant G corrections.

## Finite matrices and controls

Use a truncated single oscillator, diagonal normalized p_n proportional
to q^n, X=u a^dagger+v a, and rho1=X rho0 X^dagger/Tr(X rho0 X^dagger).
The fixed cases (dimension,q,u,v) are:

```text
(6, 0.4, 1, 0.3)
(8, 0.5, 0.7, 0.4i)
(10, 0.6, 0.4, 1)
```

These dimensions are illustrative finite regulators, not convergence to
the continuum or enough to test the old bulk spectral calculation.
Compute Q from divided differences and compare with direct eigenvalue
entropies at steps 0.001, 0.0005, 0.00025. Symmetric differences remove
odd powers. Reject if the finest scaled error exceeds 1e-4, with scaled
error |computed-predicted|/max(1,|predicted|). Check the tangent with
step 1e-6 and relative matrix-norm tolerance 1e-6. Check zero traces and
Hermiticity at 1e-11. Reject nonfaithful/nonfinite/invalid inputs.

Negative control: calling the tilted entropy curvature -Q while omitting
Tr(K0 c)/2 must be detected in at least one fixed case with discrepancy
greater than 1e-3. A matched Hessian is not a matched complete state.
A maximally mixed reference and a degenerate spectrum test the divided
difference limit. Complex v tests conjugation, not just real matrices.

In an infinite free thermal system, modular conjugation of linear X keeps
it linear and makes B a centered quadratic operator. This motivates a
Gaussian tangent construction only on a suitable common domain with a
finite normalization. Finite Fock cutoffs break the exact CCR at the top
level; these tests do not certify a continuum Gaussian preparation.

The actual source of 2512.11754v2 must be smooth, supported away from the
preparation slice, and produce the right reduced tangent. Neither the
matrix construction nor generic purification proves source accessibility.
No quadratic-only source is assumed to reproduce interacting corrections.

## Surface bookkeeping control

For an invertible symmetric Hessian H on a specified space of anchored
surface variations, stationarity of
F=F_fixed+x^T H x/(8G)+epsilon f^T x gives
x=-4G epsilon H^(-1)f and F-F_fixed=-2G epsilon^2 f^T H^(-1)f.
Verify symbolically for H=[[3,1],[1,2]], f=(2,-1), and test stationarity.
This is a finite-dimensional identity, not a QES calculation. In Lorentzian
signature H need not be positive; no universal sign claim is allowed.

## Integrity and limits

Save a new exclusive-create report with script/protocol hashes and Python,
NumPy and SciPy versions. Replay with tolerances for floating diagnostics;
verify exact flags, symbolic identities and hashes. Do not alter old data.
No novel physics, completed diagram, full UV renormalization, order-G match
or proof of a Euclidean source dictionary follows from passing this batch.
