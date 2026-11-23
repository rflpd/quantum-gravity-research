# Same-Input Solver Comparison

## Setup

Previous batch: progress through exact input/layout capture, without resolving
the historical replay failure. This batch builds the degree26 system once and
compares NumPy lstsq, SciPy gelsd and SciPy gelsy with cutoff1e-11. All use the
same normalized matrix/RHS; fingerprints agree with the earlier v2 capture.
Inputs are checked unchanged after each solve. Every outcome is retained.

Runner: `scripts/sgb_solver_driver_audit.py`.
Outputs: `data/derived/sgb-solver-driver-audit-v1/`.
The report's `coefficient_max_change_from_original_fit` means the freshly built
baseline fit in this batch, not the historical saved angular-sequence fit.

## Results

| Driver | Rank | Training L2 | Interior scaled max | Corner scaled max |
|---|---:|---:|---:|---:|
| NumPy | 1347 | 1.87565169e-12 | 5.27708369e-8 | 2.17700157e-6 |
| SciPy gelsd | 1347 | 1.87565169e-12 | 5.27708369e-8 | 2.17700157e-6 |
| SciPy gelsy | 1347 | 1.87534163e-12 | 5.27320818e-8 | 2.17694571e-6 |

Holdouts use extended-precision jet-first evaluation on the frozen double
cache/basis. Training L2 is the ordinary double normalized least-squares norm.
NumPy/gelsd coefficients agree exactly. Gelsy differs by at most2.678768e-11.
Maximum pointwise scaled holdout residual difference is6.443211e-9. Maximum
field-jet differences in value,r,u,rr,ru,uu order are approximately
[3.966e-11,2.173e-10,2.309e-10,1.892e-8,2.676e-8,1.867e-8].
These are measured differences, not rigorous error bounds or convergence proof.

The solve durations were6.50s,6.26s,10.24s respectively on this execution.
OS task sampling every20ms observed exactly two process threads for every solve,
including one monitoring thread. This supports one remaining solver-process
thread at sampled instants, not an assertion about internal library settings
or unobserved short-lived activity. Numeric configuration and environment are
saved. The methods share the system numerical libraries and are not fully
independent implementations.

## Interpretation and Verification

Changing to the QR-based method does not remove the remaining held-out error.
Do not select it merely for its slightly lower maxima. No explanation of the
historical last-bit variation is established and no previous failure is cleared.

All solves completed. `--verify` checked saved artifact hashes and coefficient
fingerprints; it does not recompute fits or numerical metrics. Inputs and
dependency provenance are recorded, with the baseline solver report retaining
its existing source/cache hashes. No scientific validation or discovery claimed.

## Next Batch

Return to the corrected radial sequence at fixed angular30, radial22/26/30,
with frozen weights, dense cache and coefficient infinity constraints. Retain
all outcomes including failed replays. Compare corrected exterior/horizon
residuals and field derivatives against refinement as well as the numerical
sensitivity observed here; the present degree26/26 driver spread is not a
universal uncertainty bound for other resolutions. Do not delay all convergence
testing until bitwise reproducibility is solved, and do not relax qualification
criteria to bypass that unresolved issue.
