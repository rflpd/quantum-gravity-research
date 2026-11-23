# Frozen Training Noise Protocol

Written after synthetic union-null controls, BEFORE any selected measured
amplitude is parsed. Purpose: determine whether a simple noise model is remotely
adequate for these clocks; no candidate search or physical sensitivity claim.

## Data Boundary

- Use only NPL_YbE3-NPL_Sr1 and PTB_Yb1E2_CombYb-PTB_Yb_CombKnoten from the
  already checksum-verified 2023 archive. Preserve publisher nonzero flags.
- Use the existing first-valid timestamp per 600-second bin, with the original
  integer-microday binning and MJD60000 anchor. This is a thinned diagnostic,
  not an averaged series or a qualified full-cadence inference pipeline.
- Training ends strictly before 2201767.488 seconds after MJD60000, the frozen
  coverage midpoint. Expected counts: NPL 930, PTB 2027. All later measurement
  amplitudes remain unparsed, including for exploratory plots or outlier tuning.
- Recheck archive hash, selected timestamp hashes, masks, field counts and
  finite values. Convert a measurement value only after its timestamp passes
  selection and training-boundary checks. Log invalid values; do not silently
  drop them or change the split. Divide comparators by frozen nu0B/sB scales.

## First Diagnostics

Report per-site count, span, median, robust dispersion (1.4826 times MAD),
ordinary standard deviation, a fitted offset/slope, and residual dispersion.
Report these also for two chronological halves WITHIN training, split at the
midpoint of each site's training span. These halves are noise diagnostics,
not additional physical-signal holdouts. No clipping or removal of large points.

Compute squared-difference structure functions in fixed lag windows around
600, 1800, 3600, 7200, 14400, 28800 seconds, tolerance +/-20% of each lag.
Use every eligible pair of selected training timestamps and report pair counts.
Pair products are correlated: do not assign independent-pair error bars.
Compute both before and after the stated single linear detrend. Detrending may
remove physical low-frequency power and does not certify noise stationarity.

Do not fit a periodogram, optimize signal frequency, estimate a coupling, or
convert these summaries to detection significance. Do not interpret per-row
systematic uncertainties as independent white-noise variances. No additional
campaign download is needed for this diagnostic.

## Subsequent Model Gate

Use these summaries to accept or reject proceeding with an explicitly labeled
white-plus-OU phenomenological noise fit on TRAINING only. A successful fit
will still require residual checks, covariance estimation uncertainty and a
held-out noise validation step before any signal inference. If summaries show
strong drift, changing dispersion or obvious structure incompatible with that
model, document it rather than enlarging the model until a candidate appears.
Any protocol amendment must precede its new amplitude access and preserve this
version. A chronological holdout is a guard against tuning, not an independent
instrument calibration or proof that shared instrumental contamination is absent.

## Format Amendment Before First Value Conversion

Initial reader expected five fields from the retained header and stopped on
the first NPL data row before converting any measurement values. Format-only
inspection of the first data row of each selected daily member found seven
fields for NPL and five for PTB. The revised reader enforces those widths on
every row; still uses only columns 0 (time), 1 (selected training value), and
2 (flag). Extra columns are not interpreted as noise or measurements. No split,
selection, numerical diagnostic or acceptance threshold changes. The initial
failed run produced no derived receipt and no training summary.
