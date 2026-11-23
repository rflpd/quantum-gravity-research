# Geometric exhaustion of the assembled balance

## Numerical result

The shrinking geometric bottom boundary tends to zero, while the bulk
stress sum remains nonzero. An independent open-node integration of
the full wedge agrees with the exhausted finite-domain calculation.

At zero geometric cutoff, order32 and source32x64:

| Term | G=1 coefficient |
| --- | ---: |
| Independent symplectic volume difference | -8.76480653722e-6 |
| Oriented full RT combination | -8.90224880000e-6 |
| First stress integral | +7.24647169352e-7 |
| Second stress integral | -5.87204932946e-7 |
| RT plus both stress integrals | -8.76480656360e-6 |

Relative balance error3.010e-9; omitting the stress sum changes it by
1.5681%. Refining the source to40x80 changes the volume to
-8.76480601951e-6 and the RT term to-8.90224831152e-6.
Largest relative source change among all four terms is5.907e-8;
order24/32 change is3.104e-11. Identity accuracy and source accuracy
remain distinct; these are not empirical errors or entropy predictions.

| Geometric cutoff w | Bottom term | Volume difference from zero reference |
| --- | ---: | ---: |
| .08 | 1.38647499904e-7 | 1.48156752416e-7 |
| .04 | 3.30382250814e-9 | 3.49341065530e-9 |
| .02 | 5.73544677617e-11 | 6.05064955709e-11 |
| .01 | 9.20068506275e-13 | 9.70027850362e-13 |
| .005 | 1.44709991277e-14 | 1.52089475183e-14 |

The last entries are not certified to all displayed digits. The
predeclared convergence test includes an explicit absolute1e-12 floor
for comparisons sensitive to finite-difference/quadrature cancellation.
No fitted power or zero-limit coefficient generates these values.

## Evidence

Report: data/derived/holographic-bulk-balance-exhaustion-v1/report.json
SHA256: 11ed238f4e9323cf2637545525f4ab4bd415a1e4492acf678d60f7a1c8c9b15c.
All six predeclared gates, fresh full replay, six declared input hashes
and the domain-measure unit test pass. The
test checks the full half-disk area, both coordinate ranges, strictly
positive z nodes, and absence of fictitious bottom evaluations atz=0.
The smallest order32 integration height is2.43550430830e-6. No metric
was evaluated directly at its conformal boundary. Six worker processes,
BLAS/OMP1. No failed gate occurred; no full-project suite claim.

## Scientific interpretation

The [uniform exhaustion argument](holographic_bulk_balance_exhaustion_argument_20261013.md)
proves separate absolute limits for both currents, both stress integrals
and both charge forms: bottom O(w^6), bulk excision O(w^6), RT tails
O(w^8). Internal read-only reviewer Pasteur confirmed the component and
derivative bounds, including uniformity at the boundary endpoints. This
is not a theorem inferred solely from the numerical convergence gates.
Reviewer completed and was closed; production, replay and tests all
terminated successfully. No external review is claimed.

This is geometric cutoff removal for the already specified limiting
representatives, not interchange of heat/preparation-wall regulators.
It does not remove source/reference contacts on the Euclidean caps or
identify the physical constrained mixed inverse. The geometric matter
shape pairing from the previous batch is a different object; do not
add it to the stress sum or declare a cancellation without deriving
the complete matter and embedding transformation.

Next use the exhausted expression to formulate that full matter/surface
gauge transformation, while keeping physical mixed-inverse and contact
selection explicit. Repeating finite-domain or isolated charge grids is
not a substitute for those remaining requirements. The complete selected
diagram, missing matter contribution and unfitted full entropy remain open.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_balance_exhaustion.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_balance_exhaustion.py -v
```
