# Disjoint Euclidean Exchange Results

October 4, 2026. The [bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
remains ACTIVE. This batch qualifies a previously conditional Euclidean
exchange and identifies the unevaluated time-join term in the selected
real-time placement. It does not complete that diagram or quantum entropy.

## Qualified Result

For fixed, disjoint, smooth Euclidean boundary sources, in the declared
bulk-only composite prescription, the complete graviton inverse gives

```text
D_s,E/G = (9/8) integral J1(b1)J2(b2)/|b1-b2|^6
```

for Q=:OO:, or coefficient9/16 for unit-normalized Q/sqrt(2). Canonical
half-vertices and the archived inverse normalization fix the coefficient;
nothing is fitted. An [independent analytic review](holographic_bulk_exchange_review_20261004.md)
proves absolute convergence of the COMPLETE double exchange for this
source domain. Fubini and dominated convergence then justify its common
radial cutoff. This is not a direct six-dimensional numerical run, and
does not hold uniformly for point sources or overlapping source supports.

For the actual fixed compact ket/bra preparation:

| Quantity | Value |
| --- | ---: |
| Finest cross norm | 1.7952953845512268e-6 |
| Previously frozen norm | 1.7952953881568917e-6 |
| Relative norm difference | 2.01e-9 |
| Limiting descendant bilinear | 2.2560347164519186e-5 |
| Unit-composite exchange divided by G | 1.009853653810065e-6 |

The finite radial cutoffs approach that bilinear without extrapolation:

| Cutoff | Bilinear | Relative Cutoff Error |
| --- | ---: | ---: |
| .1 | 2.2648869911429635e-5 | .00392382024 |
| .05 | 2.2543236708389032e-5 | .000758430533 |
| .02 | 2.255913224543332e-5 | .0000538519677 |

The last source-grid refinement changes the three values by at most
7.784e-6 relative, passing the frozen1e-5 tolerance. The finest grid is
32x64 per source. A nonzero continuum support gap, not merely quadrature
node separation, supplies the analytic disjoint-support assumption.

These are one topology and one separated ket/bra pairing, not the whole
interacting two-point function, all source self-pairings, an anomalous
dimension, a full order-G coefficient or an astronomical observation.

## Independent Coordinate Checks

The point-source bilinear at finite cutoff has both radial-Ward and
volume reductions. Their one-parameter integrands become algebraically
identical, so exact agreement between those reduced quadratures is not
an independent three-dimensional numerical test. We also performed that
direct test, integrating unreduced coordinate densities on the whole
domain at R=1, using Gauss orders32,64,96:

| Cutoff | Analytic Value | Finest Direct 3D Relative Error | Finest Direct 2D Face Relative Error |
| --- | ---: | ---: | ---: |
| .2 | 20.315847935710043 | 4.66e-15 | 3.33e-16 |
| .08 | 12.620369579022954 | 2.80e-14 | 1.11e-16 |

Both pass the prospectively frozen1e-9 bound. At .08, the32-point bulk
error was2.993e-9 and improved to floating-point precision at64 points;
subsequent errors fluctuate at rounding level. No strict monotonic
convergence is claimed at that level. The removed point-source limit is
4pi/R^6 only in the signed radial-cutoff sense. Its absolute logarithmic
divergence remains explicit in the argument and regression tests.

## Preserved Failure

The original64-node transformed quadrature failed its1e-8 accuracy
threshold at e/R=.03 and.01: errors4.12821e-6 and3.28150e-6. Its code and
outputs remain in the report. An exact integral recurrence followed by
symbolic cancellation gives a stable polynomial/logarithm evaluation;
the maximum relative error against the frozen60-digit references is
7.24e-16. Neither the target nor tolerance changed. The original failure
was numerical evaluation, not a failure of the physical model.

## Real-Time Gate Still Open

Keeping the paper's Figure4(a) vertex placement leads to a fixed-cap
metric leg of the form `h_cap=3G(H_L[F]+J_F)`, with

```text
J_F,mn(y)=integral_Sigma rho d rho dY
           C2_mn{}^{tb}(y;0,rho,Y) partial_b F_L(0,rho,Y).
```

The [argument](holographic_bulk_exchange_argument_20261004.md) gives its
finite-regulator parent formula, spatial faces and Wick factors. The
review derives the ordering and canonical normalization independently.
J_F has NOT been evaluated for the actual compact source. Reflection
sets its initial time derivative to zero, not its spatial derivatives.
It is therefore unjustified to drop J_F, but also unjustified to announce
that it is nonzero for this source. The scalar thermal counterexample
in the review shows why continuing an already integrated Euclidean
inverse does not generally equal integrating on a fixed cap.

The next bounded task is the actual regulated J_F contraction, followed
by its contribution to the selected causal fold, with all limits and
spatial faces retained. The evaluated bare EH charge remains a fixed
input. The selected diagram, renormalized entropy, full same-order ledger,
state matching, independent feasibility and unfitted total comparison
are still required by the active goal. No new physics is claimed.

## Reproducibility

[Protocol](holographic_bulk_exchange_protocol_20261004.md),
[argument](holographic_bulk_exchange_argument_20261004.md),
[review](holographic_bulk_exchange_review_20261004.md),
[script](../scripts/holographic_bulk_exchange.py),
[tests](../tests/test_holographic_bulk_exchange.py),
and [saved report](../data/derived/holographic-bulk-exchange-v1/report.json)
are local. The report pins four archived primary PDF/text receipts and
its source, prior-report and review hashes. It records17 passing gates.
Creation is exclusive; verification recomputes rather than overwrites.
Saved-report replay passes. All453 distinct regression tests pass:
376 holographic,67 entropy and10 citation. The23 new exchange tests
are included in that total, not added again. All parent command sessions
have completed.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_exchange.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

Report SHA256:
`f69cf5ae9c4d8af0d9e3aee93d74409c66b2ff46fc9f802f47f0c660d7da48d4`.
Final review SHA256:
`a9fba4e42981b6a6a31d261f9b4ab89c206e8ba3a5e8a6c933d13bc815e18b87`.
The independent reviewer ran its own symbolic checks, not the parent's
numerical suite. The parent inspected and replayed its standalone algebra
block successfully. The reviewer is finalized and closed. The later
direct coordinate quadratures are parent-run controls, not attributed
to the review.
