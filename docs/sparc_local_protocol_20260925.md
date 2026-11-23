# SPARC Local Analysis Contract

## Historical Replay Decision

Bounded author-source checks found no documented correction explaining the
UGC07524-concentrated mismatch. The author index at
https://astroweb.case.edu/SPARC/ links the current tables and gives a last-update
date, but no relevant per-object revision history was established. Queries:
`site.astroweb.case.edu/SPARC "update"`,
`site.astroweb.case.edu "UGC07524" "RAR"`, and
`site.federicolelli.eu SPARC UGC07524 correction`.
Search non-detection is not proof that a correction does not exist.

Close exact historical sample reproduction as unresolved unless new source
information arrives. Do not retry this search or expand rounding tolerances.
Keep all input files and mismatch diagnostics. Do not drop UGC07524.

## Separate Sample

`data/derived/sparc-local-sample-v1/sample.json` freezes the labelled local sample:
153 galaxies,2696 points, with the previous explicit Q/inclination/velocity cuts.
It is NOT the historical2693-point sample. All local observations have already
been inspected during data qualification; no pristine or external holdout exists.

Galaxy IDs sorted by SHA256 of `sparc-local-v1:` plus ID are assigned by rank
modulo5. Folds have31/31/31/30/30 galaxies and736/491/560/492/417 points.
All radii of a galaxy stay together. These are exploratory cross-validation
folds, not independent replication. Any later claim requires genuinely new
validation data and independent review. No anonymous RAR row labels are inferred.

## Forward Model

Method source: https://arxiv.org/html/1803.00022v2, Section2. Source HTML and
author index saved with SHA256 receipts under data/raw/sparc-local-methods-v1/.
The following is our specified conditional implementation, not a claim to have
reproduced the authors' full inference pipeline.

At catalogue distance D0 and inclination i0, let q=D/D0. Scale radii by q and
component velocities by sqrt(q), so gbar is distance-independent. Use signed
component contributions with shared positive stellar mass-to-light ratios.
Baseline relation: gtot=gbar/[1-exp(-sqrt(gbar/a0))], a0=1.2e-10 m/s^2.
Predicted velocity in the *original published coordinate* is
sqrt(gtot*q*R0)/1000 * sin(i)/sin(i0), with R0 in metres. Compare this directly
with published Vobs and errV; do not also rescale those errors or double-count
inclination/distance uncertainties point by point. This coordinate choice avoids
a parameter-dependent data transformation and its normalization ambiguity.

Implementation: scripts/sparc_forward_model.py. Nonpositive gbar proposals are
outside this RAR model's domain, not silently clipped. No inclination-dependent
reconstruction of the baryonic surface-density profile is attempted. Global
inclination offsets cannot capture arbitrary warps. This is a conditional
approximation requiring sensitivity checks, not a complete measurement model.

## Next Numerical Batch

1. Baseline only: fixed a0, no fitted new force, exponent or galaxy-specific a0.
2. Explicit local priors: log10(M/Ldisk)~Normal(log10(.5),.1), analogous bulge
   prior around.7; D~Normal(D0,eD) truncated to D>0; i~Normal(i0,ei) truncated
   to0<i<90deg. Omit bulge dimension where identically absent. These are local
   choices informed by the methods paper, not verified historical configurations.
3. Initially use independent Gaussian velocity errors conditional on shared
   galaxy parameters, with normalized likelihood. Keep gas normalization fixed
   only for this baseline; gas calibration, radial covariance, selection effects
   and model discrepancy must be assessed before uncertainty or anomaly claims.
4. Integrate shared nuisance parameters; do not report optimized training
   residuals as predictions. Use deterministic seeded Sobol prior draws with
   two resolutions and independent scrambles. Record log integral, importance
   effective sample size and replicate disagreement. Escalate integration only
   if resolution checks justify it; never hide unconverged galaxies.
5. For a numerical pilot use the first five IDs in frozen hash order, determined
   without looking at residuals. Require replicate log-integral range<0.1 and
   importance ESS>=100 at the larger resolution before expanding. These are
   computational stopping rules, not evidence of likelihood correctness.
6. Future global parameter fitting must use four folds, then score whole held-out
   galaxies with their nuisance priors integrated. The baseline has no trained
   global parameter, so its pilot is not a cross-validation result. Do not score
   nuisance parameters learned from a held-out galaxy as out-of-sample predictions.

Parallelism: independent galaxy integrations can use up to32 processes, with
BLAS threads limited to1 per process and measured memory use. A five-galaxy
pilot needs at most five workers; do not inflate work to occupy all cores.

## Verification And Limits

Twelve SPARC tests pass, including order-independent fold assignment, common
radius feasibility, signed gas forces, projection, sqrt(distance) scaling and
the high-acceleration Newtonian limit. Test command:
`.venv/bin/python -m unittest tests.test_sparc_local_model tests.test_sparc_rounding_gate tests.test_sparc_acceleration_replay tests.test_sparc_table_comparison tests.test_sparc_selection_gate`.

No fit, nuisance integration or anomaly search ran in this batch. This known
weak-field relation is not a quantum-gravity theory and cannot alone distinguish
dark matter from modified gravity. A useful end product is a falsifiable,
calibrated comparison; matching the RAR is not a unification discovery.
