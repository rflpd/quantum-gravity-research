# Native Paired Design Protocol

Frozen before assembly of the new full designs, 2026-09-27.

## Purpose

Measure the effect of native horizon correction while controlling for the
move to high-precision local operators and native field evaluation. This is
a manufactured-solution numerical experiment, not a physical discovery test.

## Fixed Inputs

- Combined operator cache: `sgb-combined-native-operators-v1/operators.npz`.
- All2313points in their saved ordering; same8component norms.
- Rounded1592x1543coordinate map, n26,L30,a=float(.85).
- Production p=float(1+sqrt(1-.85**2)); r=float(p/x) before mpmath conversion.
- Field evaluation at effective x=p/r; horizon correction at true Kerr root.
- Existing direct manufactured source, including saved exact rational values.
- No reserved24 physical validation points and no new sampling tuned to results.

## Paired Construction

At100decimal digits, evaluate raw fields and stable native corrections for
each column/point. Reuse angular contractions and boundary profiles across
radii. Contract with the same high-precision local operator for both arms.
Apply the existing r^4component frame scaling and fixed component norms.

Retain separate raw/corrected products and recompute separate column norms;
the norms change because the basis functions change. Accumulate norms in
longdouble and cast normalized solve matrices to binary64, as in the prior
solver protocol. Do not round field jets or operator entries to binary64
before contraction. Record every conversion and the actual longdouble
significand width. Keep both arms regardless of comparative performance.

For source normalization retain the prior source-to-binary64 rounding policy
before longdouble frame/weight arithmetic, so the right-hand side is the same
in both arms. Do not manufacture the source from either new matrix.

## Verification And Interpretation

1. Replay full assembly; compare saved arrays and dependency hashes.
2. Check actions at the19existing selected points and six fixed pilot columns
   using fresh100/120geometry calculations. The high-precision action closure
   gate remains1e-60; separately report storage/normalization rounding errors.
3. Use the same QR solver family and fixed1e-11cutoff as the previous controls.
   Report rank for both arms, residuals and stationarity; never choose the
   better retry silently. Preserve failed or non-reproducible solves.
4. Recover coefficients with the existing dual-precision recovery convention
   and evaluate raw/corrected candidate fields as appropriate to each arm.
   Compare with the unchanged known target at the already-inspected diagnostic
   points, including values, derivatives and fresh equation actions.
5. Quantify the target's small rounded/true-horizon representation mismatch
   rather than claiming exact corrected-space representability. Do not change
   the target or source to eliminate it after inspecting results.

Neither numerical improvement nor a small training residual alone qualifies
a physical metric. No physical qualification or GR/quantum-gravity conclusion
follows from this experiment. Successful benchmark behavior would justify
subsequent resolution, regularity and physical-source tests, not bypass them.
