# GP Limit And Precision Diagnosis

## Outcome

The frozen absolute-tolerance limit check FAILED at15of143selected states.
The failure is retained, not retroactively passed. Follow-up at60and90decimal
digits separates finite-limit effects from floating-point error. It does not
identify a covariance formula error that explains the large posterior-region
disagreements. No sampler, prior or production likelihood was changed.

## Frozen Check

All eight cross-method archives were hash-verified. For each fixed length bin,
selected minimum/maximum logvariance and maximum-logweight rows, removing
duplicates. These include extremely unlikely early nested-sampling points,
not just representative posterior draws.143states survived deduplication.

| Comparison | Maximum absolute logL difference |
|---|---:|
| Centered constant-kernel formula vs dense Cholesky | 6.05336e-6 |
| Actual production vs whitened eigendecomposition | 2.98747e-6 |
| Production at variance1e-16 vs exact diagonal | 3.38554e-5 |
| Production at length1e8kpc vs exact constant kernel | 9.51218e-5 |

All used the fixed1e-6absolute threshold. The last two compare a finite parameter
value to its limiting model; their differences cannot automatically be labeled
roundoff. The protocol's choice of extreme finite values was insufficient to
guarantee that absolute tolerance for every large-residual state.

For actual (unchanged) length parameters,66states admit the perturbation bound
eta<1, and all66satisfy it. At77states this bound is unavailable; it does not
follow that their covariance is invalid. Actual finite-length vs constant-limit
logL differences reach326697.6among these deliberately extreme states. In the
longest bin, high GP amplitudes can still make the approximation poor. Length
alone is not a reliable criterion for replacing the full kernel by a constant.

## High-Precision Follow-Up

All15failed states were re-evaluated using mpmath1.3.0in the existing primary
environment. Residuals, measurement variances and scalar parameters were frozen
to their double-precision inputs: this isolates covariance algebra rather than
claiming high-precision verification of the halo model. Kernel, Cholesky and
normalization were then computed at60and90digits; all paired reference logL
differences are below1e-35. References are saved as decimal strings.

Maximum absolute double-minus-reference errors in these15states:

- Actual production likelihood:1.21334e-6.
- Centered constant-kernel expression:3.47602e-7.
- Dense constant-kernel Cholesky:6.05329e-6.
- Long-length diagnostic evaluation:1.28779e-5.
- Tiny-variance diagnostic evaluation:5.62924e-8.

The largest actual production error occurs at a row with normalized logweight
about-3.18billion: its numerical posterior weight is effectively zero. That is
a statement about this row in this failed/unqualified run, not a global error
bound. At the highest-weight row among the failures (logweight-9.86015), the
actual likelihood error is1.43e-10; its original failure was the finite-length
limit comparison. Exact finite-limit differences reach8.22440e-5(long length)
and3.41012e-5(tiny variance). Thus the failures contain both finite-limit effects
and floating-point effects. None of this validates mode exploration or proves
the likelihood accurate everywhere; it supplies no demonstrated explanation
for the observed order-.1region-weight disagreements.

## Records And Verification

`data/derived/sparc-ddo154-gp-limits-v1/` retains the frozen protocol/source/input
hashes, exact selected rows, failed gates and perturbation checks.
`data/derived/sparc-ddo154-gp-precision-v1/` retains follow-up design, input hashes,
15reference calculations at both precisions and normalized saved-row logweights.
Both runners reverified input hashes after execution; no raw archives changed.

Isolated posterior environment:72SPARC tests discovered,70pass,2high-precision
tests skipped because mpmath is not installed there. Primary environment: all6
GP-limit/precision tests pass, including the high-precision evaluator against an
independent two-by-two closed-form Gaussian calculation. All jobs finished.
No new astronomy fits, downloads, external review or new physics.

## Next Bounded Action

Stop this limit audit; do not rerun with a relaxed threshold to manufacture a pass.
Test prior-partition evidence recombination on a known-answer synthetic model
before attempting any conditional galaxy fits. The actual model has a normalized
prior: conditional evidence for a region must be multiplied by its prior mass
before summing, and posterior region weights use those same factors. Validate
that identity, full-space agreement and failure handling under a strict
likelihood-evaluation cap. A sampler's soft maxcall is not a strict resource cap.

Only after that control should a new finite design separate weak/strong GP-noise
and short/long length regions. Do not pool the existing failed runs as evidence,
raise budgets by default, or reinterpret the formula audit as a GR violation.
