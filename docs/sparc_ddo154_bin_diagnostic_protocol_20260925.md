# Fixed-Bin Saved-Draw Diagnostic

No new likelihood evaluations or sampler runs. Diagnose both pISO models from
all eight cross-method runs and all four historical 400-live pilot runs.
Keep every seed/method separate, with its original numerical-gate status.

Freeze log10(length/kpc) edges [-2,0,.5,1,2,2.9,3] before executing the
diagnostic. Bins are left-closed/right-open, except the final bin includes3.
These span the full prior, the central transition, long correlations and the
previously inspected extreme tail. This is exploratory diagnosis after seeing
the earlier summary quantiles, not a new confirmatory test or a tuned gate.

For each bin report normalized posterior weight, retained-point count, within-bin
weight ESS=1/sum(normalized conditional weights squared), maximum conditional
weight, and conditional 16/50/84 quantiles of log halo mass, log concentration,
log stellar M/L, log GP variance and log length. Quantiles use the inverse
weighted empirical CDF, not interpolation; they are diagnostic summaries, not
a replacement for the previous dynesty quantile convention. Empty bins return
null quantiles/ESS, never fabricated zeros for parameter estimates.

Weight ESS is not independent sample count and cannot rule out missed modes.
Finite nonzero bin occupancy is not evidence that its integrated weight is
correct. No pooling, new qualification claims, or parameter/error estimates
promoted from failed runs. Verify raw archives against recorded SHA256 and
verify bin masses sum to one. Save source/input hashes and package versions.
