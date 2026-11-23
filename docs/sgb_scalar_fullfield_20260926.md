# Scalar Full-Field And Derivative Check

Previous goal turn: progress (compactified radial scalar solve).
This batch checks the reconstructed stationary field, not gravitational ringing.
No new physics; published leading-order sGB scalar equations are reproduced.

## Implementation

New `scripts/sgb_scalar_fullfield_check.py` imports the frozen radial solver,
leaving its previous results intact. Three spins:.85,.9423976337094839,.99.
Even Legendre modes0through64; Chebyshev degrees96and128.
New source modes22through64 are independently checked against256point angular
quadrature at3radii per spin. Maximum absolute source discrepancy1.47e-11;
tiny source coefficients are governed by absolute, not relative, tolerance.

The reconstructed field and derivatives are evaluated at152radial points and
123angular points, including horizon and axes. Interior radial points are not
collocation nodes. x=r_plus/r, mu=cos(theta); derivatives checked:
theta, theta_x, theta_mu, theta_xx, theta_xmu, theta_mumu.
Infinity is enforced by the underlying solver; it is not a point of the PDE grid.

Crucially the full equation residual is evaluated against the unprojected
curvature invariant, not a sum of the same truncated source coefficients:

    R = {x^2[A theta_xx + A' theta_x]
         + (1-mu^2) theta_mumu - 2mu theta_mu}/Sigma + Q_sGB.

The stationary scalar equation requires R=0. This checks the angular truncation
in addition to radial solves. Same published source formula underlies both
routes; this is an implementation check, not an independent physical theory.

## Results

| Spin | Max abs PDE residual at ell20 | At ell64 |
| --- | --- | --- |
| .85 | 3.93898e-8 | 7.10543e-15 |
| .9423976337 | 4.37580e-6 | 1.11022e-14 |
| .99 | 2.14874e-4 | 3.55271e-14 |

At spin.99, largest derivative change from ell32to48 is3.48019e-6
(second mu derivative), falling to5.85842e-12 from ell48to64.
Largest derivative change from radial degree96to128 is5.38570e-10
(second x derivative). These checks illustrate why radial residual alone was
insufficient. All tested spins pass the predeclared sampled absolute1e-7 gate
for full PDE residual, final angular refinement and radial refinement.

The numerical gate is not an observation-derived precision budget. Tiny PDE
residuals are NOT claims of comparable solution error or gravitational QNM error.
The tests do not cover all spins continuously, all exterior points, finite
coupling, near-extremal spin1, or covariant derivative conditioning. Converted
physical/covariant derivatives must be tested where used in backreaction.

## Decision

The stationary scalar prerequisite passes this bounded numerical screen.
Retain degree128coefficients in the report for the next stage. Stop scalar
precision polishing here unless backreaction reveals a specific problem.

Next assemble the metric-response source from the published action, explicitly
matching scalar normalization/coupling and coordinate conventions. Check source
conservation and the static limit before solving the coupled metric equations.
Do not insert this scalar field into a Kerr gravitational waveform and call it
a modified-gravity prediction. Metric backreaction and gravitational operator
remain unfinished; existing observational production holds remain active.

## Verification

    env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/sgb_scalar_fullfield_check.py --verify

Report: `data/derived/sgb-scalar-fullfield-v1/report.json`, including source hash,
grids, per-cutoff results and radial degree128coefficients. The report key
`sampled_absolute_1e7_gate_passed` denotes the1e-7 threshold in the code.
No tensorial or astrophysical discovery established; ultimate goal incomplete.
