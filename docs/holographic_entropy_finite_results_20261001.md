# Finite quantum entropy prediction

Date: 2026-10-01. Previous goal turn: progress on the physical completion
comparison. This batch derives the missing finite entropy coefficient and
an explicit small-interval remainder at the same fixed perturbative order.
The larger goal stays active; community-open qualification remains partial.

## Prediction

For the fixed physical D=3/2 minimal Einstein-real-scalar model and the
specified affine primary/vacuum mixture, write
D(rho||sigma)=epsilon^2(Q0+G Q1+...)+o(epsilon^2). The interval width
theta is measured on the cylinder of circumference 2pi. The result is

```text
Q1(theta)=theta^4/40-(9/140)theta^6 log(theta)+C theta^6+o(theta^6),
C=a1/280+2941/58800,
-0.0029417303 <= C <= -0.0029410658.
```

The endpoints are rounded outward from exact rational intervals, not fitted
to finite-angle entropy values. The prediction was recorded in the
[protocol](holographic_entropy_finite_protocol_20261001.md) before the new
evaluations. The scalar input a1 comes from the previous residue/positive-
series calculation; this projection is not an independent gravitational
determination of that input.

The entropy coefficient at order G epsilon^2 is -Q1. Its finite theta^6
constant is positive, -C. The logarithm's coefficient is +9/140, but
log(theta) is negative for theta<1. This coefficientwise result does not
bound higher powers of epsilon or G.

The [independent review](holographic_entropy_finite_review_20261001.md)
checks the one-half convention, stress descendant, sine conversion,
digamma/log2 cancellation and entropy sign. The stress theta^6 coefficient
1/840 must be retained. The formal pair K=-9,a1=-36 instead gives
C_formal=-437/14700. Its entropy contact-invariant gap is the previous OPE
gap multiplied by -1/280, not another independent discriminator.

## Explicit remainder

Let A=sin^2(theta/2), and keep that relation exact:

```text
Qsmall(A)=2A^2/5+A^3[(8/35)(a1-9log A-9d3)+12/35],
d3=2log2-319/210, 0<A<=1/16.
```

The [pointwise derivation](holographic_scalar_remainder_bound_20261001.md)
gives explicit Gamma-based constants for

```text
|F1(z,z)-T(z,z)-z^3(-9log z+a1)|
 <= C_X z^(13/4)+C_D z^(7/2)+C_4log z^4|log z|
                     +C_4 z^4+C_5log z^5|log z|.
```

It retains all residues, the collision term, crossed argument variation
and full stress subtraction. Whole-line Gamma moments bound the remaining
integrals; no unknown supremum or numerical frequency tail remains in the
constants. A second agent challenged this derivation and its implementation
in the projection review's follow-up. These are agent checks, not external
peer review.

Each power/log term projects exactly through beta/log-beta moments. If
E_R is their sum and E_T=32A^4/[105(1-A)] the positive stress tail, then

```text
Qsmall(A;a_lower)-E_R <= Q1(A)
                         <= Qsmall(A;a_upper)+E_R+E_T.
```

This explicit fixed-tree bound has leading O(A^(13/4)) error with bounded
constants as A tends to zero. It justifies the finite theta^6 coefficient.
The finite-radius bound is against Qsmall with exact A, not directly a
truncated theta polynomial. Constants are evaluated at 60/90 digits;
their floating displays are NOT outward-certified numerical endpoints.

## Finite-interval checks

The full beta/log-beta integration uses the original Mellin correlator,
not its small-z residue approximation, but shares the exchange input.

| A | Finite-theta estimate of C, approximately | E_R+E_T, approximately |
| --- | ---: | ---: |
| 2^(-6) | -0.00244834 | 1.88949e-4 |
| 2^(-8) | -0.00278029 | 1.82864e-6 |
| 2^(-10) | -0.00288821 | 1.87761e-8 |
| 2^(-12) | -0.00292447 | 1.98306e-10 |

The estimates approach the prediction, but the bound is too loose to resolve
C at ANY of these amplitudes. At the largest it does not even establish
Q1's sign from Qsmall alone. At the smallest, the bound divided by theta^6
is about 0.213, much larger than |C| about 0.00294. Agreement inside these
broad bounds is not a precision measurement of C. The exact asymptotic
coefficient certificate stands separately.

The refined grid uses 1024 spectral weights, spacing .03 and frequency
cutoff 12, with old-grid and longer-series comparisons. At A=2^(-12), the
covered exact-arithmetic integration error falls from about 1.51e-14 to
6.57e-17 (rounded up); the observed grid change is about 2.42e-19. Neither
bounds roundoff or input-angle error. Approximation error, covered numerical
error and unbounded physical higher orders stay separate in the report.

## Reproduction

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_entropy_finite.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_entropy_finite.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_scalar_remainder.py'
```

The [report](../data/derived/holographic-entropy-finite-v1/report.json) has
SHA-256 `50e1765929b6f1ea695ebe5f6b049229a3496e4e2a6588546c736b76b6a49de9`.
It records rational certificates, numerical rows, remainder components,
scope flags and code/protocol/input hashes. Tests include symbolic
normalization, Gamma/beta moments, exact replay, a 1e-80 certificate
perturbation and a small positive-tail perturbation. All 291 tests pass:
214 holographic, 67 entropy and 10 citation tests. The standalone report
replay also passes. Both reviewers are closed and all command sessions
are terminal.

Retained execution issues: an early hash check returned file-not-found
while report generation was confirmed live; that process finished without
restart or overwrite. A documentation patch then failed its expected-text
check atomically; the file was reread and a corrected patch applied.
Neither issue changed the scientific values or suppressed a failed test.

## Decision

Include the finite-coefficient result in the technical comparison packet,
with its explicit limits. Do not append separate area/QES terms to this
combined correlator observable. A termwise bulk reconstruction would be an
additional independent calculation, not another contribution to append.

Next prioritize a focused source-grounded assessment of the complete model
comparison and its review suitability, not more fitted parameters or
asymptotic coefficients. An independently published lowest-spin benchmark
could confirm, contradict or contextualize it. The community-open gate is
still partial. No new force, final theory, experiment, novelty or publication
error is claimed. Moving numerical-roundoff gaps, finite-G control and the
interacting-epsilon remainder are unchanged. No external contact.
