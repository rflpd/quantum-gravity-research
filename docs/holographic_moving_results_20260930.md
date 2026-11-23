# Moving quantum entropy prediction and verification

September30,2026. Progress under the unchanged
[quantum extension goal](holographic_quantum_extension_goal_20260930.md).
The [frozen protocol](holographic_moving_protocol_20260930.md) contains the
derivation, assumptions, independent methods and rejection criteria.

## Result

The off-center, time-dependent nonlinear calculation passes17/17gates.
All62 selected holographic tests pass. The complete new report replays
exactly. The earlier centered nonlinear report also replays exactly.
No model coefficient was fitted to numerical results.

For the same normalized single-particle scalar state, Delta=3/2,
standard reflecting quantization and leading semiclassical orderG^0,
the prediction is

```text
D2=(16/35)(2 alpha R/sqrt(P))^6 [1+d2 R^2+O(R^4)],
P=D_plus D_minus, D_plus/minus=(center+/-time)^2+alpha^2,
d2=3[1/D_plus+1/D_minus
     -(10 alpha^2/9)(1/D_plus^2+1/D_minus^2)].
```

D2 denotes QUADRATIC relative entropy, not the entire quantum entropy.
The full relative entropy generally also has R^9 contributions, whereas
the tested D2 has an R^10 absolute remainder after the displayed correction.
At fixed time and center, this R^8 coefficient is earlier than the leading
three-cycle contribution. No full finite-radius entropy is claimed.

The coefficient follows from two boundary replica-pair reconnections and
exact residue polynomials. The challenge instead evaluates a bulk spectral
integral with mode coefficients derived from the transformed wavefunction.
These are independent calculation routes, not independent researchers.

The nine frozen cases use(time,center)=(.5,.7),(1.5,.7),(.5,-.7), radii
.08,.04,.02 and alpha1. The third setting is a reflection control, not a
third physically independent geometry. Improvement over leading-only
predictions ranges14.98-2463.48. Corrected relative remainders decrease by
16.011-16.099 when the radius halves. All are numerically resolved.

At time.5,center.7, d2=.4723842024608984; at time1.5,center.7,
d2=1.0058896008866813. The centered limit remains d2=-2/(3 alpha^2).
Thus the finite-size effect can have either sign across these configurations;
this is a consequence within the model, not a new force or observation.

## Mode and normalization checks

We derived the two complex shifts of the light-cone wavefunction, evaluated
their Fourier transforms, and retained their phases until showing that an
oscillator rotation leaves the thermal reference state unchanged. Explicit
complex density matrices corroborate this cancellation to5.56e-16 relative.
Direct Fourier integrals agree with the gamma-function transform to1.51e-36.

Normalization uses the complete frequency dependence. A fixed-frequency
small-radius approximation would miss normalization weight at high frequency.
We reduced the normalization to two gamma-function Laplace integrals and
verified those numerically at three fixed angles to1.51e-36 relative. The
symbolic normalization is exactly1 on the specified angle branches.

The off-center transformation introduces momentum dependence. Omitting it,
while retaining the same overall amplitude and average angle, changes D2
by .01026%-.26441% across the fixed cases and fails the rejection gate in
every case. This is why copying the centered formula was insufficient.

Grid and domain changes alter each D2 by at most1.221e-11 relative, compared
with the predeclared1e-8 tolerance. These are convergence checks, not a
certified all-error bound. Centered regression, separate time/space
reflections, dimensional scaling, exact integer-n replica sums and finite
oscillator cutoff checks all pass.

## Geometry and scientific boundary

The separate metric-response and bulk-modular integrals are evaluated at
the same order. We report the consistent truncations
Sbulk=Kbulk-D2 and Sboundary=Kboundary-D2. Their agreement with the area term
inherits the previous modular identity; it is NOT an additional independent
test of the full FLM formula. The new challenge is the unfitted boundary
R^8 prediction against the independently transformed bulk calculation.

No empirical data enter this calculation. It does not establish a final
theory, microscopic string completion, new black-hole observation or
many-worlds. See the [novelty and review decision](holographic_quantum_review_20260930.md).
The current result is not a claim of new physics.

## Reproduction

New source1705.01486v3 is archived with a receipt,819,693bytes and clean
text extraction. Printed Eqs3.19-3.21 and5.15 and the convergence discussion
were checked in the extracted PDF. The earlier source sets remain unchanged.

- Report `data/derived/holographic-moving-entropy-v1/report.json`:
  SHA256 `9937859e178d2762f9e74963fafb8972d5b2ea697a3438fe384d3079f6208413`.
- Code `scripts/holographic_moving_entropy.py`:
  SHA256 `19cc8f6c602aed0d0ee59af072c3968f5cef856fee78fb87fb111d5f241d7b7b`.
- Protocol SHA256 `266865541f892a753b7acc758bf145a5f36b3b2ebf88d1d38883629ccc8dd86b`.
- Source-fetcher SHA256 `f3a32f04f2c7b49bdf34f31a7ed7eec67a623712d958ae32a835e3a534bf12b3`.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_moving_entropy.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_relative_entropy.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

All numerical jobs are terminal. The goal remains active pending the
requirement-by-requirement completion audit; do not automatically begin a
larger grid or another coefficient campaign.
