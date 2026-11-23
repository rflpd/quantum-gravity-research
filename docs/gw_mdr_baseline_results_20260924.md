# Signed alpha0 baseline reproduced

2026-09-24. Scope/tolerances frozen in `gw_mdr_baseline_scope_20260924.md`.
Previous batch acquired and audited the grids; this batch combines them using
the documented prior and reproduces a published result. No new measurement,
physical anomaly, graviton detection or independent detector validation.

## Prior contract

[Baka et al.2511.00497v2](https://arxiv.org/html/2511.00497v2), SecII.4 Eq25,
reweights effective-amplitude samples to a flat physical-amplitude prior.
SecIII.6 and Eq5 justify multiplying the resulting event densities under
that prior on common support. Table1 gives the updated alpha0 reference:
q05=-1.63,q95=.41 in units1e-21peV^2; P(A0<0)=.841.
SecII.5 distinguishes flat mass from flat amplitude. We did not combine or
reinterpret the separate mass-prior files in this batch.

## Result

All43 events, common tabulated support[-6.3678552,7.6820195] in scaledA0:

| Quantity | Reproduced value |
| --- | ---: |
| 5th percentile | -1.634275237 |
| Median | -0.626443931 |
| 95th percentile | 0.407024568 |
| P(A0<0) | 0.840922724 |

The endpoints and CDF agree at the reference's printed precision and pass
the frozen tolerances. Zero lies inside the central90% interval. P(A0<0)
is a posterior quantile, NOT a p-value or evidence against GR. NegativeA0
is a signed phenomenological diagnostic, not a real positive graviton mass.
This result does not select a microscopic theory or quantify discovery odds.

## Numerical and provenance checks

`scripts/gw_mdr_baseline.py` reruns the source/hash/grid audit, interpolates
each density linearly without extrapolation or a density floor, sums logs
and normalizes the product. Union grid111671knots; midpoint refinement223341.
Maximum quantile change3.908e-8; CDF change2.866e-9. Edge densities/peak
6.322e-15 and8.592e-33. These checks demonstrate numerical stability within
the provided support, not a bound on unknown tails outside the release.

An independent analytic Gaussian-product fixture agrees within9.37e-8;
individual-density normalization rescaling and order reversal preserve its
quantiles to1e-12. Exact offline artifact replay passes with `--check`.
Artifact: `data/derived/gw-mdr-v1/baseline.json`.
No new science code shared with older lanes was changed; full suite not run.

The KDE bandwidths, original event fits, calibration/window reweighting,
waveform adequacy and possible common systematics have not been independently
validated. Matching a released result cannot establish these assumptions.
The compact grids also lack the joint nuisance information for a new
waveform/calibration refit. No Bayes factor is inferred from normalized grids.

## Next bounded check

Use the already-frozen8O1/O2 versus35O3 partition, with no event removals.
Compute their signedA0 posterior summaries and a descriptive difference
distribution under the same priors. Verify their product recovers this43-event
baseline. Report any difference with its assumptions; do not call it an
external validation, calibrated significance, or discovery. If no discrepancy
survives basic numerical/prior checks, close this compact-grid consistency
exercise rather than expand the alpha scan. A substantive new physical claim
would require an independent signal-level test and a specified prediction.

No acquisition or running jobs. Retained source bytes remain3,838,025,885.
Standing research goal remains open.
