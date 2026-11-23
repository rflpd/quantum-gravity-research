# Fixed Analytic Calibration Grid

Freeze before execution. Same known-answer mixture as earlier control: likelihood
.3N(-3,.2)+.7N(3,.5), priorUniform[-10,10]. True evidence1/20 and left-mode
mass.3 up to negligible Gaussian tails. No astronomical observations are fitted.

Factorial grid: rslice(slices5) and unif, each200and800live points; eight seeds
10101..10108 per configuration,32runs total. dynesty3.0.0,multi bounds,dlogz.05,
maxcall150000 perrun; up to32workers with single-threaded BLAS. No reruns, no
seed deletions, no modifying the .3absolute-error/.08mode-mass historical gates.
Both initialization and sampling warnings must be captured; omit irrelevant
method-specific keywords. Archive previous source before that wrapper cleanup.

Report all raw draws, weights, evidence traces, final estimates/errors, remaining
logZ estimate, call counts, gate outcomes, warnings and hashes. Summarize each
configuration's signed error mean/SE, RMSerror, mean reported error, standardized
error mean/RMS, within1and2reported-error coverage (counts and Wilson intervals),
historical absolute-gate and mode-gate failure counts, and cost. Separate capped
or nonfinite outputs from valid finite diagnostic estimates; never silently drop.

Eight realizations per configuration are small-sample diagnostics, not rare-tail
calibration. A single ~3reported-error miss does not by itself prove a defect.
This grid cannot guarantee astronomical mode exploration. There is no automatic
galaxy-run gate or declaration of a calibrated production sampler in this batch.
Use the results to decide whether an estimator problem merits investigation or
a newly specified galaxy-refinement design is justified. Previous failures stay.
