# Two-observable contact exclusion

Date: 2026-10-01. Progress under the active quantum-correction goal, not
completion of the unification ambition. The minimal action is unchanged.

## What changed

The previous calculation allowed a single derivative-free scalar quartic
to match the lowest scalar energy shift. That was a one-datum fit in a
changed action, not a successful identification of two physical theories.
We have now derived a second observable, the finite squared OPE coefficient,
from the complete three-pairing exchange, without fitting small-z data.
The same contact cannot match both stipulated formal VMFT data.

The precise setup remains a real minimally coupled scalar in AdS3 Einstein
gravity, physical external dimension D=3/2 and unit two-point normalization,
at first order in G. Write Delta_X=3+G K+... and C_OOX^2=2+G a1+....
The baseline K=-9/2 and the contact response from the previous batch give
the contact-invariant I=a1-(5-8 log2)K. The explicitly stipulated formal
two-chirality target is K=-9, a1=-36, I=9-72 log2.

## Derivation and certificate

Read the [parent argument](holographic_scalar_finite_argument_20261001.md)
together with both independent agent reviews. The
[direct review](holographic_scalar_finite_direct_review_20261001.md)
supplies the uniform contour remainder, exact cubic stress subtraction,
and a_pair=-3/8. These analytic steps are required; symbolic tests alone
do not establish the finite-coefficient limit. The
[crossed review](holographic_scalar_finite_number_review_20261001.md)
checks both remaining channels, the pinching-pole constant, real integral,
endpoint control, positive-series tails and rational implementation.
These are independent agent checks, not external expert peer review.

The assembled result is

```text
a1 = 33/8 + 144 L/pi - 36 log2,
I_EFT - I_formal = 141/8 + 144 L/pi,
L = pi^2/64 - (3pi^2/256) B,
B = integral_0^1 [(2F1(-1/2,-1/2;2;x)-1)/x]
                  2F1(3/2,3/2;4;1-x) dx.
```

Positivity and elementary bounds already prove
505/24 < I_EFT-I_formal < 1383/56, excluding zero without quadrature.
Exact rational positive-series sums with bounded omitted tails sharpen it:

```text
a1:                  [-14.8284463844, -14.8282603390]
I_EFT - I_formal:     [ 23.6248521157,  23.6250381612]
```

These decimal endpoints are rounded outward from rational enclosures.
They certify the derived perturbative coefficients, not finite-G physics.
After choosing the contact to match K, the remaining a1 discrepancy is
exactly this invariant gap. No choice of that one coupling removes it.

The unfitted finite-z estimates approach the integral value: at z=.03
the estimate is -14.0595960, and at z=.0001 it is -14.8185338. These are
diagnostics, not the proof or certified asymptotic error bars. Independent
quadrature suggests L=pi/24, but we have not proved or adopted that identity.

## Reproduction

Run from /home/rfl/jwst using the established system Python environment:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_scalar_finite.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_scalar_finite.py'
```

The [report](../data/derived/holographic-scalar-finite-v1/report.json) records
exact fractions, all diagnostic rows, scope flags, script/argument hashes
and upstream input hashes. Its SHA-256 is
`89f1b760f4deddddc2a5340852c664f19707137abfde5fd62f8352eacca7c314`.
The verifier requires exact certificate equality, including a negative
control that changes one rational bound by 1e-80. All six focused tests
and the report replay pass. The broader suites pass all 274 tests:
197 holographic, 67 entropy and 10 citation tests.

Retained execution failure: the first focused test used .venv/bin/python,
which lacks sympy and failed at import. No dependency was silently installed
or environment modified. Repeating with system python3 passed. This was
an environment selection failure, not a failed coefficient test.

## Limits and next decisions

This excludes only reconciliation by one derivative-free contact under
the stated normalization and formal target. It does not exclude derivative
interactions, additional fields, a different completion, or all physical
realizations of vacuum-block data. It proves neither a publication error
nor novelty. The source audit's community-open-question gate remains
partial. No astronomical observation or many-worlds evidence is involved.

1. Update the finite-spin comparison with this two-observable exclusion;
   explicitly challenge the operator identification and formal target
   against prior work before calling it a research discovery.
2. Determine whether the full crossing completion explains the discrepancy
   without adding a fitted interaction. Use a controlled calculation or
   source identification, not an arbitrary extra parameter.
3. Propagate the finite coefficient to the already defined entropy expansion
   if that supplies an independently checkable discriminator. Clearly label
   shared-input consequences as such, not independent confirmation.
4. Assess external-review suitability with conventions and counterexamples
   exposed. Additional decimal precision is not the scientific priority.

The moving-entropy numerical rounding/quadrature gaps and finite-G remainder
are unchanged. Reports and rejected hypotheses remain preserved locally.
Both reviewers are closed; no external researcher has been contacted.
