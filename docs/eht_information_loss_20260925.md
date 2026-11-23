# EHT calibration and source-pattern information loss

## Outcome

Executed two complementary diagnostics on the same12 timestamps used in the
previous synthetic injection experiment. Keeping individual closure traces
instead of only their products does not produce useful recovery with our sparse
bounded linear classifier. A local visibility calculation independently shows
substantial degeneracy with station calibration and a stationary spatial pattern.
No real-data physics fit, observed significance or axion bound is warranted.

This goal turn is progress: two runs, numerical convergence controls, and tests
change the next action from classifier tuning to temporal identifiability.

## Trace versus product recovery

Runner `scripts/eht_spatial_injection_gate.py` now accepts `--observable traces`
and a new immutable `--output` directory. Product mode remains the default;
previous product reports are retained. In trace mode both T_ABCD and T_ADCB
enter the bounded transform separately; the same visibility noise realizations
feed every shared baseline. Directions are those already verified by the Jones
invariance test. 63cycles give252 real features. All other source parameters,
train/calibration/test counts and seed are unchanged.

Output `data/derived/eht-trace-injection-v1/report.json` and saved score arrays:

| Test case | Product triggers /1024 (previous) | Trace triggers /1024 |
| --- | ---: | ---: |
| Null | 39 | 48 |
| Time-varying spatial injection | 55 | 80 |
| Stationary spatial pattern | 36 | 72 |
| Uniform rotation | 48 | 49 |

Trace injected recovery7.81% (exact95% interval6.24-9.63%) versus null4.69%
(3.48-6.17%) is weak, and stationary-pattern responses are similar7.03%
(5.54-8.77%). Do not claim temporal recovery or optimize on these test draws.
The noiseless global-rotation control differs by only4.03e-16.
This is not an optimal-detector bound or proof that closure traces lack useful
information. Finite training, sparse cycles and bounded compression matter.

## Calibration tangent calculation

Runner `scripts/eht_calibration_tangent_gate.py`, output
`data/derived/eht-calibration-tangent-v1/report.json`.

At the unmodulated synthetic sky, write

    delta V_AB = E_A V_AB + V_AB E_B dagger.

Each station has8 real degrees of freedom in complex2x2 E, independently per
timestamp. Divide each complex visibility component by its supplied sigma and
stack real and imaginary components. Form the nuisance Jacobian J and project
the EVPA-amplitude derivative g orthogonally to its column space:

    g_perp = (I - U_r U_r^T) g; information = g_perp^T g_perp.

SVD rank threshold is1e-10 times the largest singular value. Ranks follow8N-1
for these groups (31 to71), consistent with an overall station-phase gauge.
This is a numerical observation for these matrices, not a general rank theorem.

Signal derivatives use symmetric amplitude differences at steps1e-3,1e-4,1e-5.
Summed projected oscillation information is852.6759004,852.6767245,852.6767328:
the last two differ by less than1e-8 fractionally. A uniform EVPA-rotation
derivative is absorbed by the calibration tangent space, with maximum residual
fraction9.43e-13. Tests check finite station perturbations and exact removal of
a nuisance-column-space vector.

At step1e-4:

- Known-calibration oscillation information19392.16449.
- After freely varying station Jones matrices852.67672 (4.397% retained).
- After additionally fitting one global stationary-spatial amplitude16.16783.

The last result uses summed projected inner products over all12times:
I_eff = g.g - (g.s)^2/(s.s), with s the stationary-spatial derivative.
It assumes a common stationary amplitude over the night, not independent
amplitudes per time. More flexible astrophysical nuisances can reduce it further.
The formal local amplitude0.3rad times sqrt(I_eff) is1.2063. This is NOT an
observed sigma level, finite-amplitude power result, limit or discovery.
The local linear result must not be substituted for nonlinear injection recovery.

## Verification and restrictions

12 focused unit tests pass across reader topology, closure algebra, injection
and tangent projection. Both batch processes exited zero. Raw checksum checked;
original data and previous falsifications retained. No external review.

Information numbers are conditional on a fixed illustrative sky, diagonal
thermal covariance, and unrestricted instantaneous station Jones nuisances.
They do not include empirical source fitting, calibration priors or full
astrophysical variability. Derivatives are with respect to a phenomenological
EVPA amplitude, not axion mass/coupling. Local Fisher information can overstate
finite-sample inference when calibration is weakly determined.

## Next decision

Do not tune the current sparse classifier until it gives a desirable answer.
Assess temporal identifiability on both2021 observing dates, allowing separate
stationary source-pattern amplitudes per night and additional spatial-mode
nuisances. Avoid assuming phase coherence or a frozen plasma map across years.
Use that calculation to decide whether a nonlinear nuisance-profiled injection
experiment is worth running. Before any empirical fit, acquire defensible
calibration/averaging provenance and source-variability assumptions. A signal
that is only distinguishable from an artificially rigid sky is not evidence
for axions or a gravity/quantum bridge.
