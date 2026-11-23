# Rotating Metric-Response Source

Previous goal turn: progress (static corrected metric regression).
This batch implements the leading sGB source on Kerr, not the rotating metric
solution or its gravitational quasinormal modes. No new physics claimed.

## Construction

`scripts/sgb_kerr_source.py` constructs Kerr g_ab in(t,r,u=cos(theta),phi),
M=1, with the non-diagonal t/phi block. SymPy differentiates metric entries
analytically through second order; numerical inversion and tensor contractions
assemble Christoffels and Riemann. The inverse derivative uses
partial(g_inverse)=-g_inverse*(partial g)*g_inverse.

The stored radial-degree128/angular64 scalar coefficients supply field first
and second derivatives. Coordinate transformation x=r_plus/r includes both
terms of the radial second derivative and the mixed derivative. Subtracting
Gamma*gradient constructs the covariant Hessian. The Eq11 generalized-delta
contraction is identical in convention to the static implementation, but all
raising operations now use the FULL inverse metric, not its diagonal.

Compute A, then S_R=Tbar-A, and trace reverse to S_G. Source components are
stored with first index lower, second index upper. Coupling zeta is factored
out; this is not additional independently observed matter.

## Executed Checks

Twelve points: a=0,.85,.9423976337094839,.99, each at
(r/r_plus,u)=(1.2,.2),(2,-.6),(5,.7). These are exterior points away from
coordinate axes and horizon. The a=0 branch uses the exact analytic scalar.

- Background Ricci components: max absolute4.62e-14.
- Contracted Riemann invariant versus explicit Kerr expression: max3.82e-14.
- Covariant box(scalar)+GB: max3.56e-15.
- Static source versus independently stored symbolic matrix: max1.39e-17.

Covariant source divergence is evaluated with fourth-order centered finite
differences for the partial derivatives and explicit connection terms. Steps
1e-3,5e-4,2.5e-4, scaled by r for radial derivatives and unscaled for u.
At the most demanding sampled spin.99 near-horizon point, maximum component
residual decreases1.42806e-8 ->8.41652e-10 ->5.72666e-11. Final residuals
at every point are below1e-7. Several small residuals reach roundoff and are
not monotonically decreasing; no formal convergence-order claim there.

These are coordinate-component sampled absolute errors, not invariant norms,
rigorous error bounds, boundary-limit checks, or full spin-domain validation.
Conservation is necessary but not sufficient for physical/source correctness.
The finite-difference refinement checks source differentiation; it does not
independently refine the scalar coefficients, which were checked previously.

## Next Required Step

The source is ready for a bounded interior linearized metric-operator test.
Before a global solve, match the paper's four-function stationary axisymmetric
metric ansatz, identify gauge and asymptotic mass/spin freedoms, and derive
linearized Ricci action on perturbations. Validate on the static regression
after explicit gauge matching, plus pure-gauge/parameter-shift null tests.
Horizon regularity and axis parity must be imposed deliberately; do not feed
Boyer-Lindquist coordinate singularities into an unconstrained collocation solve.
No metric interpolation or source-only substitute for a gravitational waveform.

## Replay

    env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_kerr_source.py --verify

Existing system NumPy1.26.4/SymPy1.12. Report:
`data/derived/sgb-kerr-source-v1/report.json`, including scalar/static input
hashes and all tested source matrices. No external data downloaded this batch.
Broad goal incomplete; observational holds and heavy-field falsifications remain.
