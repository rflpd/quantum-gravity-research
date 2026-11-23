# SPARC Nuisance Integration Pilot

## Numerical Result

Three of five preselected galaxies pass; two fail. Do not expand to all galaxies
or interpret these absolute likelihood integrals as physical significance.

| Galaxy | Points | High-resolution log-integral range | Maximum refinement change | Minimum ESS | Gate |
| --- | ---: | ---: | ---: | ---: | --- |
| UGC07089 | 9 | 0.00164 | 0.00642 | 1437.4 | pass |
| IC4202 | 31 | 0.25537 | 0.39340 | 26.0 | fail |
| NGC4559 | 29 | 0.00346 | 0.01340 | 1499.4 | pass |
| UGC05716 | 11 | 7.24167 | 17.18218 | 1.0 | fail |
| UGCA442 | 7 | 0.000947 | 0.00270 | 11968.1 | pass |

The failures show insufficient sampling of concentrated likelihood regions under
the specified priors, not a departure from gravity theory. UGC05716 is dominated
by roughly one effective weight. Increasing hardware parallelism does not itself
repair this numerical problem. IC4202 also has inadequate importance ESS.

## Frozen Implementation

Pilot IDs are the first five in the frozen hash order, without residual-based
selection. Each galaxy was integrated at2^14 and2^16 scrambled Sobol draws,
with seeds7301/7302/7303. Priors, fixed RAR and original published velocity
coordinate follow sparc_local_protocol_20260925.md. Each parameter draw is shared
across every retained radius of its galaxy. Gaussian velocity likelihoods include
their normalization. No global acceleration scale or new-force parameter was fit.

The implementation additionally requires paired refinement changes<0.1, alongside
the protocol's high-resolution replicate range<0.1 and ESS>=100. This stricter
rule was implemented before seeing results; neither failed case is rescued by
omitting it. Log-integral units depend on the velocity data measure (km/s);
cross-galaxy absolute values are not directly comparable goodness-of-fit scores.

Product priors are explicitly conditioned on positive baryonic acceleration at
all selected radii. Invalid-domain draws receive zero weight, and the integral
is divided by the valid prior fraction. This domain convention is now explicit;
it must stay fixed in later comparisons. Sobol ESS is a weight-concentration
diagnostic, not proof of independent samples or an error bound.

## Reproducibility

- Script: scripts/sparc_nuisance_pilot.py.
- Full per-resolution/per-seed values and valid-domain fractions:
  data/derived/sparc-nuisance-pilot-v1/results.json.
- Input receipts rehashed; sample hash stored. Original result remains immutable.
- Five worker processes; OPENBLAS_NUM_THREADS,OMP_NUM_THREADS,MKL_NUM_THREADS=1.
- Each worker took0.45-0.85 seconds; peak RSS about113-126MiB per worker.
- Fourteen SPARC tests pass. New tests compare vector likelihood with the scalar
  forward implementation and verify constant-likelihood/domain normalization.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_nuisance_pilot`.
Output folder must not already exist.

## Next Bounded Repair

Keep the same two failed galaxies, model, priors and sample. Construct an adaptive
importance proposal in unconstrained prior coordinates using a separate pilot;
retain a broad prior-mixture component for support. Score fresh draws with exact
prior/proposal weights and Gaussian normalization. A fitted proposal is numerical
machinery, not a changed prior or scientific model. Verify against an analytic
Gaussian integral and a passing galaxy before trusting the failed cases. Repeat
ESS, seed and resolution checks, reporting failures unchanged. Do not simply
raise draw counts indefinitely, loosen thresholds or remove the failed galaxies.

Radial covariance, gas calibration, geometry and model discrepancy remain outside
this conditional baseline. No Bayes factor, anomaly claim or independent physical
validation has been produced. The broader quantum-gravity objective is unfinished.
