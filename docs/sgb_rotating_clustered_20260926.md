# Clustered Collocation And Field Stability

## Experiment

At spin 0.85, assemble 576 training points: 32 radial and 18 angular
Chebyshev-Gauss-like locations mapped to (0.01,0.99). Add 42 fresh interior
validation points and nine exterior stress points (x=0.007,0.982,0.997;
u=0.007,0.483,0.995). Eight worker processes, one BLAS thread each, build the
cache. Positive-angle training exploits reflection symmetry.

Fit all eight nonzero mixed components with the existing necessary boundary
and constant-kappa constraints. Compare row normalization and component-RMS
weighting at degrees (10,14), (14,14), (10,18), (14,18), (18,18).

Evaluate H1-H4 and physical-coordinate derivatives (r,u,rr,ru,uu) on a separate
195-point grid including horizon and axis endpoints. These are smooth ansatz
field evaluations, not direct evaluations of the coordinate-singular metric
or curvature at those endpoints. The field comparison is coordinate-dependent.

Command:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_clustered.py`

Add `--verify` for numerical replay (atol=1e-10, rtol=1e-8, exact hashes and
discrete metadata). Replay passed. It refits the hashed cache, not a fresh
independent tensor assembly. All coefficients and comparisons are retained in
`data/derived/sgb-rotating-clustered-v1/report.json`.

## Residuals

Maximum absolute mixed-Ricci residuals, test / edge:

| Radial / angular degree | Row norm | Component RMS |
| --- | ---: | ---: |
| 10 / 14 | 0.002005 / 0.009932 | 0.002207 / 0.009402 |
| 14 / 14 | 0.001705 / 0.013951 | 0.004559 / 0.003396 |
| 10 / 18 | 0.0002059 / 0.001250 | 0.0000591 / 0.0003512 |
| 14 / 18 | 0.00003672 / 0.0003293 | 0.00004006 / 0.0003480 |
| 18 / 18 | 0.00003760 / 0.0003270 | 0.00004228 / 0.0003459 |

All systems retain full column rank at rcond=1e-11. Row-normalized condition
numbers reach 4.30e5; component-RMS reaches 2.39e10, so nominal full rank does
not imply a well-constrained solution. The remaining radial-order plateau at
fixed angular degree is not evidence of a physical deviation.

## Field Stability Warning

At degree 14/14, maximum field disagreement between weights is 807.719, despite
small equation residuals. At 18/18 the field disagreement remains 4.19993;
the uu derivative disagreement is 10.6919. This is a failed robustness check,
not evidence for different physical black holes. Residuals alone were hiding
poorly constrained directions in this fitting setup. A residual gauge freedom,
boundary/normalization issue, sampling, or numerical conditioning may contribute;
their relative roles are not established here.

Within the row-normalized sequence, 14/18 -> 18/18 changes the field by at most
2.433e-5, r/u derivatives by 1.001e-4/9.480e-5, and rr/ru/uu derivatives by
0.01316/0.02916/0.006627. Derivative convergence is not yet demonstrated.
Angular refinement at fixed radial degree 14 changes some second derivatives
by up to 1.202. These numbers are absolute differences in the fixed coordinate
and perturbation convention, not fractional physical uncertainties.

## Decision And Next Action

DIAGNOSTIC_ONLY; no qualified metric, QNM prediction, or discovery.
The next priority is identification of poorly constrained homogeneous directions,
not blind resolution increases or choosing a weight because it gives the lowest
residual. Inspect singular vectors and the difference between weighting solutions;
test their unsourced field-equation residuals, boundary behavior, and asymptotic
mass/spin/gauge interpretation. Then use column scaling and controlled truncation
only as diagnostics, with unchanged physical acceptance requirements. Preserve
all unstable fits and report parameter/field sensitivity explicitly.
