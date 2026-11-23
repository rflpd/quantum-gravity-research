# Paired Injection Results

## Results

All64 injected cases pass the unchanged numerator, denominator and probability
refinement criteria. The32 baseline source files remain byte-for-byte unchanged.
No actual galaxy residual was scored, and no physical alternative theory was fit.

| Branch | Mean posterior predictive probability | Below0.05 | Below0.01 |
| --- | ---: | ---: | ---: |
| Existing baseline | 0.46455 | 2/32 | 0/32 |
| Amplitude +20% | 0.45782 | 2/32 | 0/32 |
| Frozen shape, RMS2 noise units | 0.007813 | 30/32 | 26/32 |

The shape branch decreases probability in all32 pairs. Mean paired change
-0.45673, sample-based standard error0.04894. For the fixed design/injection and
descriptive0.05 cutoff,30/32 corresponds to93.75%, with a95% Wilson interval
79.85%-98.27%. Baseline2/32 has interval1.73%-20.15%. These wide finite-simulation
intervals do not calibrate rare tails or population-wide discovery thresholds.

Amplitude-only change leaves the true known-shape discrepancy invariant to
1.07e-14, as designed. Posterior averaging changes the mean probability by
-0.006728 (paired SE0.005663); the posterior can change stellar weights under
fixed priors even when the generating shape's projected discrepancy is invariant.
Therefore an exact invariance claim for the posterior average would be false.

## Frozen Design

Protocol written before inference: sparc_injection_protocol_20260925.md.
All32 prior-generated seed9500..9531 truth/noise realizations reused. Shape
direction: centered log radius, projected perpendicular to the generating
velocity/error vector and normalized to unit RMS, then multiplied by2*error.
No perturbation-strength or shape scan, no changed priors and no selection cuts.
This is one phenomenological shape stress test, not a quantum-gravity prediction.

## Evidence And Verification

- Script: scripts/sparc_injection_control.py.
- Data: data/derived/sparc-injection-control-v1/, including design written before
  inference, protocol/source/baseline hashes, all injected vectors and64 outcomes.
- Largest log-denominator change7.11e-15; log-numerator1.43e-14; probability
  change3.11e-15. All64 unique outcomes verified; all baseline hashes rechecked.
- Thirty-two single-threaded workers; all jobs finished. All42 SPARC tests pass.
- Wilson intervals computed with scipy.stats.binomtest(k,32).proportion_ci
  (method='wilson', default95% confidence); they describe this simulation setup.
- Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_injection_control`.

## Next Bounded Observation Check

The statistic is sensitive to this injected shape change and mostly ignores an
amplitude-only perturbation, within this small design. Do not generalize to all
physical deviations or to heterogeneous real data. Radial covariance and gas,
geometry and stellar systematics can also cause coherent shape discrepancies.

Next apply the frozen statistic descriptively to the pre-existing verified
control UGC07089 only, extending the implementation to its actual no-bulge
component structure without changing its priors. Check the new numerator and
denominator refinements against its verified normalization; retain any failure.
No real-data ranking, discovery threshold or sigma conversion is authorized.

All unresolved ledger cases remain visible. The synthetic positive-component
shortcut cannot silently be applied to negative-force real proposals; valid-domain
handling and normalization must match the existing model. A stable descriptive
control check would still not establish physical calibration, independent review
or a bridge between general relativity and quantum mechanics.
