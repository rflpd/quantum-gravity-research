# Actual four-leg complex exchange: bounded result

2026-10-24. The existing complete Einstein-real-scalar tree amplitude now
has a checked complex-log interface for six configurations from the actual
finite-T source. All15main gates and3scalar-replay gates pass. This is a
pointwise correlator calculation, not the smeared entropy coefficient or
the independent bulk reconstruction. No new amplitude or physics is claimed.

This goal turn is progress: it corrected an omitted completed boundary
result, supplied the same-angle primary benchmark, obtained a specific
four-leg convergence/continuation argument, and executed its bounded
implementation test. The full original reconstruction remains active.

## What changed

The [independent contour review](holographic_mixed_interacting_contour_review_20261024.md)
retains all four independent source legs, the two intrapair normalization
factors and opposite chiral modular boosts. Its Mellin logarithms are sums
of the individual continued denominator logarithms, not freshly chosen
logs of their products. A real projection of each diagram would erase
physical complex integrand values before the conjugate integration.

The review establishes a source-uniform absolute-convergence domain for
the specified TREE coefficient at T>=1. The Gamma factors dominate the
complex powers when |Im L_U|, |Im(L_U-L_V)| and |Im L_V| are all below
2pi, with a strictly positive uniform margin. It also controls the formal
tree modular endpoint. This does not prove a finite-G difference-quotient
bound or identify the interacting modular vector on a physical bulk
algebra. These are different outstanding requirements.

The [new adapter](../scripts/holographic_mixed_complex_exchange.py) reuses
the existing kernel, three exchange channels, leading pole and regular
term unchanged. It fixes D=3/2,H=1 and transports complex logarithms
through channel permutations. A stable even series treats the removable
small-log singularity of the explicit pole. Inputs outside the reviewed
phase tube are rejected. The old real-only APIs remain unchanged.

The [protocol](holographic_mixed_complex_exchange_protocol_20261024.md)
was frozen before evaluating these interacting values. The two source
tuples and three modular times were selected in the review, not adjusted
to make a numerical result pass. They are implementation probes, not a
quadrature, a changed physical source or selected astronomical data.

## Results and checks

Each source tuple was evaluated at s=0,+.3,-.3 on three grids, giving
18jobs. The finest values of the REDUCED F1, before its intrapair
prefactor and source integrations, are approximately:

| Tuple | s | F1 |
| --- | ---: | --- |
| 0 | 0 | .87565824512 |
| 0 | +.3 | .14869637463 + .04354177437 i |
| 0 | -.3 | .14869637463 - .04354177437 i |
| 1 | 0 | .51319587819 |
| 1 | +.3 | .13329267173 + .02197444366 i |
| 1 | -.3 | .13329267173 - .02197444366 i |

The full thermal integrand also includes d12^(-D)d34^(-D); its values
are saved separately. The nonzero imaginary parts demonstrate why a
real-only wrapper is not a valid interface for the finite-T problem.

| Check | Largest discrepancy |
| --- | ---: |
| Raw opposite chiral boosts, relative | 2.007e-16 |
| Two cross-ratio routes, relative | 8.790e-16 |
| Chiral/thermal denominator identity, relative | 2.708e-16 |
| GFF Wick sum with actual four-leg prefactors, relative | 3.051e-16 |
| Interacting grid or shifted-contour change, absolute | 7.610e-13 |
| Signed-s conjugacy, absolute | 1.754e-15 |
| Transported-log crossing, absolute | 7.113e-15 |
| Euclidean configuration versus old positive-U,V seed, absolute | 6.500e-15 |
| Old primary z=.3 correlator regression, absolute | 8.442e-17 |
| Scalar complex-inverse replay, absolute per channel | 4.747e-16 |

The raw-position wrong-boost control fails as required; inspecting only a
symmetric cross-ratio could conceal that mistake. Geometry gates passed
before interacting evaluation. Minimum phase margin among these probes
was5.76058, much larger than the conservative global margin; these six
easy points cannot certify full-support numerical cost or error.

The main run used18processes, one numerical-library thread each, and
took .7884seconds. Session10901 completed exit0. The separate replay
recomputed all three channels of tuple0,s=.3 using scalar math.fsum for
the real and imaginary inverse summands, and verified every saved case
and input hash. It shares the inherited amplitude; it is not an independent
derivation of that amplitude. All numerical processes are terminal.
The analytic reviewer is closed; no external human review occurred.

## Next decision

The bounded adapter task is complete. GO next for an evaluated
phase-sensitive error budget and a feasible four-leg smearing method.
NO-GO for treating this as a computed finite-T Q1 or blindly using the
old real-positive numerical bounds. Even a384point one-leg grid would
produce about2.17e10four-tuples per modular node. Reusing free Wick
factorization would change the connected interacting object.

The [next integration note](holographic_mixed_integration_next_20261024.md)
records a sharper source-domain estimate to investigate before choosing
the frequency window. Independent challenge and a predeclared convergence
or error criterion are needed before an entropy integration. Preserve the
same physical-D branch, global-module preparation, four-leg normalization,
and all original bulk reconstruction requirements. Do not append QES
terms to a complete boundary result or obtain the bulk answer by fitting
its residual.

## Artifacts

Original output data/derived/holographic-mixed-complex-exchange-v1 has
21files/60744bytes. It includes geometry preflight,18NPZcases, main report
and scalar replay. No frozen source or older output was overwritten.

| Artifact | SHA256 |
| --- | --- |
| geometry.json | d45c466ee9ec47f6e179d72dcc9e38744bbc223347057d01b1e10f76bdadaa1b |
| report.json | dd6b2f81cffb7f2c9c65f7692ca18484571e0ab86c1f9e09e5ed7402e7ad8b05 |
| replay.json | 98b3cef148cd963c9614551a4e91820866fdf2ea507b2465e95feb4e0d9179d2 |

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_complex_exchange.py --output data/derived/holographic-mixed-complex-exchange-independent --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_complex_exchange.py --output data/derived/holographic-mixed-complex-exchange-independent --replay
```

Dense progress672 and manifest hashes were rechecked unchanged. No dense
production or source80/96 run occurred; this is not a fresh audit of every
dense field. Full pure-source volume/surface reproduction, physical
interacting bulk algebra/state and complete unfitted entropy are open.
