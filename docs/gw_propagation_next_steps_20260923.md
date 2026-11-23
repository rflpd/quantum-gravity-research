# GW propagation qualification plan

Update: steps1-2 subsequently approved and audited. See
[results](gw_input_audit_results_20260923.md): baseline BLOCKED, no step3 execution.
Original proposed plan below is retained as history.

2026-09-23. PROPOSED, not executed or approved by this planning request.
Based on [completed target selection](target_selection_results_20260922.md).
Supersedes earlier forward-looking target-selection recommendations, not their
results, contracts or branch closures.

## Goal and change of direction

Long-term goal: contribute verifiable evidence toward a theory compatible with
gravity and quantum physics. Immediate goal: establish whether one physically
specified GW propagation departure is distinguishable from astrophysical and
instrumental uncertainty. Even a real departure would not establish unification.
No guarantee of discovery or justified probability ranking is available.

GW propagation is the next QUALIFICATION target because a concrete release was
verified, not because it passed the production gate. The previous constant-w
candidate stays retired. BAO-only CPL fitting is parked after its local sensitivity
degraded about 25-fold with parameter freedom. Independent ringdown remains
closed pending a justified resolution of its measurement/convergence gates.
Do not rerun these screens, synthetic controls or failed samplers unchanged.

## Next five steps

1. **Inventory the complete inference inputs.** Start with the cached metadata for
   [GWTC-5 cosmology](https://zenodo.org/records/20378418), its README and event
   lists. Produce one manifest covering event posterior samples, their sampling
   priors and waveform/calibration assumptions, selection injections and search
   thresholds, population definitions, and galaxy redshift/completeness inputs.
   Record exact versions, URLs, checksums, sizes, licenses and missing items.
   Catalog hyperposteriors are reference outputs, not event likelihoods. Spectral
   and dark-siren results share events and cannot serve as independent replications.
   Exit: complete dependency map for ONE published baseline, or a precise blocker.

2. **Choose the smallest reproducible baseline.** Prefer one published GR
   spectral-siren baseline to reduce initial galaxy dependencies; use the existing
   gwcosmo or icarogw implementation if compatible inputs and environment are
   available. This is an engineering control, not a population-independent test.
   Inspect dependencies and author code before execution. Specify the matching
   event set, selection normalization, priors and population model. Document an
   exact public reference output and quantitative agreement/convergence criteria
   BEFORE running. A smaller event subset can validate plumbing but cannot count
   as reproducing a full-catalog result. Exit: one costed, pinned execution contract
   and full required acquisition size; stop if necessary inputs cannot be obtained.

3. **Reproduce and audit GR before adding a departure.** After the resource gate,
   reproduce that baseline and its uncertainty, not merely its published median.
   Check prior removal in event-posterior reweighting, coordinate Jacobians,
   selection dependence on model parameters, injection Monte Carlo uncertainty,
   effective sample sizes and sampler convergence. Check simple likelihood terms
   independently and replay fixed seeds. Exit: matched result within the frozen
   tolerances; otherwise diagnose a finite list of discrepancies and stop. Replotting
   released hyperposteriors alone does not pass this step.

4. **Measure empirical detectability against realistic alternatives.** Use
   R(z)=dL_GW/dL_EM=Xi0+(1-Xi0)/(1+z)^n as a known phenomenological benchmark,
   not an invented theory. At Xi0=1, n is unidentifiable: freeze a justified n or
   calibrate an explicitly declared search over it; do not use regular chi-square
   asymptotics blindly. Include merger-rate/mass-population flexibility, selection
   and justified calibration uncertainty. Specify the effect-size range from a
   named physical hypothesis or external constraint, not whichever injection wins.
   Freeze finite null/injection grids, statistic, false-positive target, required
   power and Monte Carlo precision before simulation. Report the smallest
   detectable departure under these assumptions; no arbitrary cross-lane ranking.
   Exit: demonstrated sensitivity and valid error control, or a quantified limit
   on what the available experiment can test. Failure ends this candidate batch.

5. **Freeze a separate prediction or decline production.** Before examining
   extension-fit outcomes, fix development/test event IDs using a reproducible
   metadata-only rule and audit event aliases/duplicates. Predict a held-out
   distance-redshift distribution or other explicit observable without refitting
   the theory to test residuals. Shared population and calibration uncertainties
   must be propagated; event disjointness alone does not imply independence.
   Existing public data are not genuinely blind, and all prior exposure must be
   disclosed. Galaxy-informed or future bright-siren validation may provide
   independent redshift leverage but must itself meet input and sensitivity gates.
   Exit: a production-ready prediction contract with power after splitting, or
   NO_PRODUCTION_TARGET_QUALIFIED and an exact missing measurement/input list.

The split rule in step 5 must be recorded before extension outcomes are inspected
in step 4; injection studies may then assess the frozen split. Whole-catalog GR
baseline reproduction is disclosed engineering work, not hidden holdout tuning.

## Conditional science run

Only after all gates pass: run the frozen comparison once, apply predeclared
robustness checks and report effect estimates, sensitivity and all trials.
Do not change samples, add seeds or tune equations to cross a threshold.
A surviving departure requires an independent prediction and external scrutiny
before a new-physics claim. The theoretical task is then to derive linked
observables from a consistent model with a GR limit, not infer quantum gravity
from a better phenomenological fit. No automatic alternate-target substitution.

## Resources and stopping rules

First executable batch proposed: steps 1-2 only, up to 8 MiB new retained source
payload, no bulk archives, installs, sampler or author-code execution. Inspect
at most two documented inference routes; end with one executable contract or
named blockers, not another indefinite literature scan. Use cached sources first.
Browser access failed for the README on today's recheck; this is not evidence
the release disappeared. Reverify direct access during step 1 against the saved
2026-09-22 inventory and receipts.

Steps 3-5 need a separately frozen compute/download budget derived from the
actual manifest and pilot timings; this plan is not blanket acquisition approval.
Preserve the 100 GiB free-space floor and parent acquisition cap. Up to 32 workers
for independent fixed-seed simulations after benchmarking; numerical-library
threads=1 per worker. Use 1-2 download connections, hashes and validated resumes.
Do not spend on redundant CPU work when calibration or identifiability is limiting.

Keep data handling reproducible: URL/version/hash, transformations, environment,
event IDs, seeds, full results and rejection reasons. No deletion in this batch;
future re-downloadable raw-file removal requires a verified provenance manifest
and preserved essential derived products. Preserve old immutable artifacts.

## Current status

Planning only. Steps 1-5 above have not run. No acquisition, fits, installations,
deletions or background jobs in this update. Counted retained scientific source
acquisition remains 2,317,505,607 bytes. Yesterday's five verification tests apply
to the completed target screen, not to this proposed inference pipeline.
