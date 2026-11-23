# Frozen-matrix QR control

## Prespecified comparison

Two separately retained SciPy `gelsy` QR solves of the same (18504,1543)
matrix were compared with both retained NumPy SVD solutions. Numeric cutoff
remains1e-11, but the drivers use different rank-decision algorithms. Both
QR solves report full rank1543. No basis, weights, data, or coverage changed.
No run selected as an accepted physical solution.

## Results

QR run0 and run1 solution arrays are bitwise identical. Their maximum solver
coefficient differences from the respective SVD solutions are1.44817e-10 and
1.44803e-10. This is much larger than the original SVD replay discrepancy;
parameter/physical sensitivity cannot be inferred solely from residual norms.

All four solutions were evaluated with64significand-bit extended accumulation:

| Quantity | SVD original | SVD replay | Both QR runs |
| --- | --- | --- | --- |
| Residual L2 | 3.3709310596821894e-10 | 3.370930749979188e-10 | 3.37092723302639e-10 |
| Max residual | 8.19882821140704e-11 | 8.19897631778569e-11 | 8.198042765069644e-11 |
| Max abs A-transpose residual | 3.511844327307794e-13 | 3.292295847800351e-13 | 2.738488570085323e-14 |
| L2 A-transpose residual | 4.480995151733192e-12 | 3.833894189781944e-12 | 3.724816994025715e-13 |

QR improves the stationarity measure by roughly an order of magnitude but
reduces the residual norm only about one part per million. It does not remove
the frozen-system residual. Stationarity here is a diagnostic, not a rigorous
optimality bound or proof that approximation limitations are the only cause.
These are normalized solver-space quantities, not fresh physical residuals.

The comparison replay recomputes all residual and gradient arrays and matches
them and the report exactly. This is NOT a third QR solve: two QR solves were
performed, followed by an audit and its replay. Bitwise equality of the two
QR runs does not erase the SVD replay failure or automatically qualify QR.

## Provenance and reproduction

Script:`scripts/sgb_coverage_qr_control.py`.
Artifacts:`data/derived/sgb-coverage-qr-control-v1/` with separate run directories,
`diagnostics.npz`, and `comparison.json`. Run manifests record NumPy1.26.4,
SciPy1.11.4, source/input hashes, environment settings and mapped-library hashes.
Loaded libraries are recorded, not asserted to be independent implementations.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_control.py --run 0
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_control.py --run 1
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_control.py --audit
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_control.py --audit --verify
```

All exit0. Four independent residual/gradient evaluations use4workers;
the LAPACK solve's actual thread count is not established by environment flags.
Outputs are exclusive and the failed SVD artifacts remain intact.

## Next

Recover QR physical parameters with the same100/120precision checks and compare
both QR runs with both SVD candidates on the already inspected regression
points, retaining all outcomes. Their near-equal training norms do not ensure
near-equal physical fields. Keep the24reserved validation residuals untouched
until the diagnostic comparison and any new acceptance policy are fixed.
Do not substitute the QR result into the accepted pipeline simply because it
has a lower residual or repeated bitwise. No qualified metric or new physics.
