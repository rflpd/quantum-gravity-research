# Finite spectral-factor residual results

## Result and exact scope

At four selected depths and Fourier orders 24/32, rank-64 factors approximate
the stored exterior P and Pz matrices with an enclosed relative Frobenius
residual no larger than 1.5985884093051665e-14, conditional on the stated
IEEE754 arithmetic assumptions. All 16 saved matrix/factor cases have finite
absolute and relative endpoints. This is a finite-matrix numerical result,
not a new physical model or a bound on the final gravitational response.

Primary report:
`data/derived/holographic-bulk-spectral-factor-bound-v1/report.json`
SHA256 `797e7ab6639c8068d1128f5ff2feb16a949e868f24657177d7117ddb3429f9e0`.
It freezes 128 input hashes and 16 NPZ artifacts containing the original
matrix, both factors and singular values. Session 48234 completed exit0.
The matrix sizes are 336x432 at order24 and 448x576 at order32.

| Depth | Maximum relative residual upper bound over P/Pz and both orders |
| --- | ---: |
| 0.4106592704278897 | 1.5636949776e-14 |
| 0.8 | 1.5985884093e-14 |
| 2.0 | 1.2072970467e-14 |
| 7.351557289164234 | 1.2400727383e-14 |

Source2 is used only to construct these source-independent multipliers;
this is not replacing source48/64 in a physical calculation. The original
radial36/Q36, cutoff128 and transition64 definition is unchanged.

## Replay and review

`scripts/holographic_bulk_spectral_factor_replay.py` regenerated every stored
P/Pz matrix exactly from the frozen evaluator, checked artifact coverage and
factor shapes, and reproduced all 16 residual certificates exactly. It also
compared 48 selected residual entries with exact rational products of the
stored binary64 inputs. Session 70550 completed exit0.

Replay report SHA256:
`68ff025857cd48f8254ce851b16fa74cd884650332d4885098198ab9ec5f34ca`.

Independent agent review:
`docs/holographic_bulk_spectral_factor_review_20261015.md`, SHA256
`a39c32da4b74278ce9a3fb927ee372c610ec1df341c870143e3d0d4b474b0e70`.
The review supports the absolute residual/norm recurrences under their stated
assumptions, identifies an extreme relative-overflow reporting defect, and
does not authorize physical adoption. It is not external peer review.

The arithmetic assumptions include round-to-nearest binary64 elementwise
multiplication, addition, subtraction, square root AND scalar division,
correct nextafter adjacency and gradual underflow. The report's shorter
assumption string omitted an explicit mention of division; this supplement
makes it explicit without changing the frozen report. Runtime rounding-mode
and subnormal probes are sanity checks, not a hardware proof.

The frozen certificate may return infinity when a relative quotient or its
outward step overflows. That would make the original final JSON writer fail;
none of the 16 actual cases has this problem. Future consumers should use
`holographic_bulk_spectral_factor_safe.finite_certificate`, which preserves
the absolute certificate and returns null plus an explicit unavailable-bound
status for relative overflow or a zero target-norm lower bound. Such a null
must NEVER be interpreted as a zero error or an acceptance pass. Absolute
interval/norm overflow still raises an error conservatively.

Thirteen focused factor tests pass, including exact rational product/sum
oracles, zero/subnormal norm cases, signed half-subnormal cancellation,
relative-bound rational comparison and explicit overflow reporting/rejection.
Six separate end-to-end spatial aggregation tests also pass on the full
2688-job geometry with manufactured volume-weighted identity terms. Those
synthetic terms are not physical stress solutions or production checkpoints.

Final combined run: 70 focused tests passed in 45.59 seconds with the optional
local BLAS backend explicitly enabled and no skips. JUnit output is preserved
at `data/derived/holographic-bulk-spatial-factor-tests-v1/results.xml`.
This is not the full historical project suite. All command sessions and the
review agent are terminal/closed.

## Retained exploratory evidence

A preceding read-only singular-spectrum probe at order32 used scipy svdvals
and examined ranks 8,16,32,64. Rank32 numerical tails ranged from about
5.89e-15 to 1.12e-9 across the four depths and two matrices; rank64 tails
were at or below about 1.10e-15. The later SVD with vectors reports tails
around the numerical floor near 2e-15. These algorithm-sensitive tiny
singular values are diagnostics, not certified errors. The saved-factor
residual enclosure does not depend on SVD accuracy or orthogonality.
The initial probe was session40743, terminal exit0; the reproducible frozen
matrix/factor experiment above supersedes it for acceptance purposes.

## Adoption remains pending

No factorized backend has replaced the dense production evaluator, and no
whole-ring speed improvement from factorization has been measured. Before
adoption, propagate absolute residual and matrix-product reassociation
rounding through each field and derivative, including the psi/(2z) term;
then through both legs, original positive source weights, quadratic stress
and actual Green-function contractions. Small relative matrix error need
not imply small relative field error in a cancelling sum.

Pz has its own enclosure; these samples do not prove it is the derivative
of any interpolated approximate P. Four depths do not establish uniform
control. Continuum Fourier construction, cutoffs, source/radial quadrature,
spatial/domain tails and the complete metric/entropy ledger remain separate.
Use physical checkpoint comparisons and whole-ring timing as additional
gates. Keep the current dense crossed study moving unless a fully qualified
alternative provides a justified advantage without changing the state.
