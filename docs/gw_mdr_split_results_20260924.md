# Frozen chronological dispersion check

2026-09-24. Prior turn reproduced the published43-event baseline. This batch
uses the previously frozen8O1/O2 versus35O3 membership, without removals,
under the same flat signedphysicalA0 prior. No new physical model or data fit.

All values below are in1e-21peV^2. Delta means A0(O3)-A0(O1/O2), formed from
the product of the two separately normalized posterior densities, assuming
independent groups and their stated priors. This is a descriptive consistency
distribution, not a sampling-calibrated hypothesis test.

| Quantity | q05 | Median | q95 | P(value<0) |
| --- | ---: | ---: | ---: | ---: |
| O1/O2 | -5.28204 | -1.21450 | 2.69340 | .696744 |
| O3 | -1.63539 | -.581124 | .497020 | .812435 |
| Delta | -3.41410 | .643035 | 4.85193 | .397210 |

Both groups includeGR0 in their90% intervals. Their difference includes0.
No discrepancy motivates event removal, exponent scanning or a newphysics
claim. These data have already been analyzed in the same published pipeline;
the split is not an external validation, and shared systematics can remain.
No positive-mass posterior, p-value or Bayes factor is reported.

## Verification

`scripts/gw_mdr_split.py` rechecks the baseline, archive hashes and frozen
membership. It evaluates the two groups on32769 and65537 uniform grid points,
within each group's own common released support. Outside tabulated support
the numerical density is zero, not a claim about physical likelihood tails.
Largest group edge/peak is8.028e-9. FFT convolution includes the grid spacing;
negative roundoff is permitted only below1e-12 of peak before clipping.

Group product recovers the all-event density with maximum relative-to-peak
error1.03e-13. Recombined quantiles match the previous union-knot baseline
within1.7e-7. Grid refinement changes any reported quantile by at most4.14e-7.
A two-Gaussian analytic difference checks convolution direction, origin and
width to3.94e-8. Exact offline replay passes with `--check`.
Artifact: `data/derived/gw-mdr-v1/split.json`.
No full-project suite run; no shared older science code modified.

## Decision and next dataset

Close this O1-O3 compact-grid consistency exercise with no anomaly. Preserve
baseline and split results; do not expand alpha or remove inconvenient events.
The ultimate goal remains open, not achieved by reproducing established bounds.

A specific new-data lead was verified: [GWTC-4 parameterized-test release,
P2600129-v2](https://dcc.ligo.org/LIGO-P2600129/public) lists an O4a-associated
MDR.tar.gz at189.4MB and links companion full samples. Its version note says
the update concerns FTI/TIGER, not a certified MDR change. This page alone does
not certify which events, priors or products are inside the MDR archive.

Next bounded action: acquire only that MDR archive, maximum200MiB retained
source/support, preserve100GiB free and10GiB cumulative cap. Inspect metadata
and README without executing author code; freeze genuinely new O4 event
membership before reading alpha0 values. Require physical-parameter/prior and
calibration compatibility before using the O1-O3 result as a comparison.
Never append a cumulative-catalog product as independent of its constituent
older events. If only cumulative or incompatible summaries are supplied,
record that and stop combination. No companion bulk sample acquisition,
installations, strain rerun, outreach or deletion.

No new retained acquisition this batch; cumulative3,838,025,885bytes. No jobs.
