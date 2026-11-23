# Static entropy accuracy and review readiness

Date: 2026-10-01. Goal ACTIVE. Previous turn classified as progress:
full static tree F1 and Q1 were evaluated and the logarithm independently
derived. This batch implements the analytic error budget, eliminates the
last numerical entropy quadrature, and completes a targeted source audit.
It does not establish a new theory, a paper error or certified decimals.

## What is now controlled

The [reviewed Mellin proof](holographic_mellin_inverse_review_20261001.md)
already bounded omitted poles, frequency mesh spacing and finite frequency
range. The [new implementation](../scripts/holographic_mellin_error_budget.py)
evaluates those inequalities at 60 and 90 decimal working digits, retaining
the actual rounded-up lattice extent and all three asymmetric pairing
powers. The contour shift is selected from a fixed admissible list by
minimizing the proven bound, not by fitting to observed discrepancies.

The remaining entropy-variable quadrature has now been removed in a
second implementation. Every retained Mellin node is integrated using

```text
(1/2) integral_0^1 z^p(1-z)^q dx
 = A^p J(p) hypergeometric_2F1(-q,p+1;p+3/2;A),
z=A(1-x^2), J(p)=sqrt(pi) Gamma(p+1)/[4 Gamma(p+3/2)].
```

Its finite hypergeometric series has a uniform binomial tail bound.
The explicit leading-pole sum is separately written as L(z)log(z)+B(z),
with rational Taylor coefficients; beta and logarithmic-beta moments
integrate every retained term. A Cauchy bound controls the omitted terms.
The [independent series review](holographic_entropy_series_review_20261001.md)
checks all factors, domains, asymmetric powers and the combined error.

The implementation forms z*R(z) before convolving with log(1-z)/z.
This includes the extra logarithm coefficient required by R's Laurent
pole; it does not prematurely truncate the removable singularity.
The series pilot uses 0<a<pi/6, safely within A<3/8<1/2. This restricts
the numerical series route, not the previously established existence of
the static tree coefficient at any fixed a<pi/2.

In exact arithmetic, the resulting finite approximation has an error
bound covering five components: exchange-pole truncation, frequency mesh,
frequency window, integrated node-series tail and explicit-pole-series
tail. They are consecutive comparisons of the same observable, so they
can be added without another entropy factor or an interaction cross term.

## Numerical estimates and remaining gap

All values refer to the fixed-physical-D=3/2, order-G epsilon^2 coefficient
Q1 of relative entropy. The entropy contribution is -G epsilon^2 Q1.

| theta=2a | Analytic-series Q1 estimate | Covered exact-arithmetic bound, approximately |
| --- | --- | --- |
| 0.60 | 0.00476616926492 | 5.799e-12 |
| 0.30 | 0.000257269878011 | 1.385e-12 |
| 0.16 | 0.0000183151439788 | 3.916e-13 |
| 0.08 | 0.00000106581355977 | 9.799e-14 |
| 0.04 | 0.0000000648356326752 | 2.462e-14 |

The displayed bounds have been rounded upward for readability, but the
whole computation has NOT been evaluated with outward-rounded interval
arithmetic. The estimates use ordinary complex floating arithmetic and
special functions; the bounds use mpmath and conversion to floats.
Therefore these are not certified decimal enclosures. Special-function,
input, recurrence and summation roundoff remain unbounded. Precision or
grid agreement is a diagnostic, not a substitute for that missing control.

At a=0.3 the new node-series and explicit-pole-series tails are below
4.598e-29 and 1.106e-40 respectively; the frequency-window bound dominates.
The analytic-series estimates agree with the older final Gauss quadrature
to about 1.4e-16 or better in these five cases. The older report is kept;
its decimal estimates are not silently relabeled as certified results.

The exact logarithm +9/140 in entropy is unchanged and does not depend on
these decimal estimates. None of the five analytic error components bounds
the omitted physical orders in G or the higher powers of mixture epsilon.

## Verification defect found and fixed

The old generic report verifier used an absolute tolerance of 2e-10.
An explicit negative control demonstrated that it accepted a doubled
pole-error bound of order 1e-13. That tolerance is unsuitable for these
small certificates, even though it was adequate for its original mass
benchmark. New local verifiers now require relative agreement with zero
absolute tolerance for bound fields; the entropy-value tolerance remains
separate. Negative controls reject doubled tiny bounds. No frozen report
or physical value was changed to make a test pass.

## Literature and next decision

The [fresh targeted audit](holographic_static_entropy_prior_art_20261001.md)
matches real/complex field conventions, one-body renormalization, source
quartic assumptions and finite-spin scope. The relevant method and input
amplitude are prior art. The formal VMFT versus full EFT lowest-scalar
coefficient is a concrete candidate for technical review, not a certified
paper error or a newly solved community problem. The audit does not find
a matching completed calculation in its inspected sources, which is not
an exhaustive absence result.

A [local review packet](holographic_static_entropy_review_packet_20261001.md)
states the precise question, assumptions, checks and possible falsifiers.
No external message or submission has been sent. The stricter original
community-open qualification remains unresolved; suitability for a narrow
external technical review is a separate, positive assessment.

The [moving-extension gate](holographic_order_G_moving_gate_20261001.md)
now permits a coefficient-level state-mapping pilot, with its checks
required before evaluating any moving order-G result. It does not permit
claiming full finite-G or finite-epsilon moving entropy.

## Reproducibility

- [Mellin error report](../data/derived/holographic-mellin-error-budget-v1/report.json):
  SHA256 `07f8914091e5ee627ad44738dc971e103e90a80369bdbeeb568b6c831881bb21`.
- [Analytic-series report](../data/derived/holographic-entropy-series-v1/report.json):
  SHA256 `3772765939e3402156b669e5bc2eab8be45002fc26a29ab42224ea68446c516f`.
- [Series implementation](../scripts/holographic_entropy_series.py),
  [7 series tests](../tests/test_holographic_entropy_series.py) and
  [7 error-budget tests](../tests/test_holographic_mellin_error_budget.py).
- The error report retains the proof hash and previous-report hash;
  the series report retains the previous-report hash and exact settings.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_mellin_error_budget.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_entropy_series.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

170 holographic + 67 entropy + 10 citation tests pass: 247 total.
Both new replays pass numerically, not as interval verification. Both
reviewers are closed and all command sessions are terminal at checkpoint.
Local reports, previous failures and source records remain preserved.

Next work: a validated-arithmetic evaluation if certified decimals are
needed; the gated original-quench mapping; and resolution or rejection of
the precise finite-spin comparison question. Do not replace that last
scientific gate with an endless increase in numerical digits.
