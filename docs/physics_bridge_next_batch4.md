# Batch 4: Is A Second Mode Measurable?

Status: **BOUNDED COMPUTATIONS COMPLETE; INDEPENDENT-MODE GATE NOT MET**
after renewed approval on 2026-09-15.
See the [execution report](physics_bridge_v2_batch4_20260915.md) for completed
configuration/input verification, likelihood controls, two pilots, all 12
longer fits and the 303,104-evaluation primary Kerr robustness audit. Six of
six Kerr fits pass, but no agnostic two-seed pair passes; this is not evidence
of mode absence. No active jobs remain. Steps 1-2 and the finite step-3 grid
are complete, step 4 is partial, and conditional step 5 was not launched.
The current step-6 decision is no-go for alternative-gravity fits.
The scale-dependent-force/model-blending discussion is recorded in
[the physics bridges note](physics_bridges_and_laboratory_constraints.md).
The scientific objective and wider programme are not marked complete.
Builds on the approved revision-2 programme and the
[completed third batch](physics_bridge_v2_batch3_20260914.md). This document
does not amend the frozen protocol or authorize a discovery claim.

## Objective

Determine whether GW250114 provides an additional, data-informed oscillation
constraint beyond the current single-mode measurement. Measure the joint
uncertainty, rather than impose Kerr relations and then claim to have tested
those same relations. Success may be an informative limit on what this dataset
can resolve, not detection of another mode or a new theory.

## Next Steps

1. **Review the existing configurations.** Extract only the six indexed
   configuration files near the current 10M reference time, about 6.3 kB total,
   from the existing archive. Verify the archive and extracted-file hashes.
   Check exact target epochs, strain, covariance, priors, mode definitions,
   ordering conventions, units and dependencies. Folder names are not enough.
   Provisional priorities are the ordinary `220+221` reference and the
   `agnostic` two-oscillation configuration, subject to what the files actually
   specify. Do not expand to every mode family or inspect all result posteriors.

2. **Verify the extended likelihood.** Add a separately versioned multimode
   implementation using the existing ringdown/QNM machinery. Preserve each
   reference model's own priors, shared quadratures, ordering and Jacobians.
   Check the optimized calculation against the original implementation and an
   independent Gaussian calculation before sampling. Retain single-mode
   regression tests and add multimode and vanishing-second-signal controls.
   The previously used 1e-7 likelihood-ratio and 1e-6 gradient tolerances remain
   the software targets; failure requires investigation, not relaxed cutoffs.

3. **Freeze and run a finite development comparison.** Keep 10M as the primary
   benchmark. Provisionally use 8M and 12M as start-time sensitivity controls,
   with exact GPS epochs derived from the released reference mass/time
   convention, not a newly fitted mass. Confirm compatibility and write the
   operational configuration before inspecting new posterior results. Use
   two independent seeds, four chains per run and the validated longer-run
   pattern. A short multimode throughput pilot precedes long runs. Require
   Rhat <= 1.01, bulk/tail ESS >= 400 and zero divergences for each seed.
   Report all declared starts, not only the most favorable one.

4. **Test identifiability and robustness.** For the phenomenological branch,
   measure frequency/decay jointly without forcing the tested GR relationships.
   Compare posterior information with the actual prior, including label/order
   effects; inspect degeneracies, nuisance correlations and detector consistency.
   Repeat appropriate processing and noise sensitivity checks for the new
   models. The tiny single-mode arithmetic effects do not automatically transfer
   to a poorly identified second mode. Compare models on compatible inputs;
   different priors are not numerically equivalent models. A nonzero amplitude
   under a positive-only prior, or a better flexible fit, is not a detection.

5. **Calibrate only after the preceding gates.** Freeze a separate finite
   analysis/decision-rule specification before running the planned 32-realization
   recovery/throughput pilot. Include known one-mode controls and two-mode
   injections with noise and nuisance treatment appropriate to the experiment.
   If only a conditioned-Gaussian likelihood-level pilot is justified, label
   it as such; do not claim full raw-pipeline or instrument calibration.
   A small pilot cannot establish a rare false-alarm probability. Broader null
   and injection ensembles require demonstrated throughput, defined precision
   targets and disjoint calibration/evaluation realizations. No blind claim
   for analyst-known injections.

6. **Make a go/no-go decision.** Deliver joint mode constraints, prior and
   systematic sensitivity, convergence results and the supported recovery limit.
   If the second component is not identified, record that result and propose
   a more informative measurement; do not add modes until something fits.
   If it is informative, use it to design a calibrated Kerr consistency test
   and assess the already limited theory families. Additional modes, classical
   GR tension and evidence for quantum gravity remain distinct claims.

## Execution Boundaries

- First execute steps 1-4 as the bounded measurement batch. Step 5 is conditional
  on successful verification, adequate sampling and a frozen calibration design.
- No fresh bulk download is needed for configuration review. Reuse local data;
  any later acquisition remains subject to the existing cumulative 10 GiB
  allowance and 100 GiB free-disk reserve.
- Initially run at most four independent four-chain jobs on disjoint physical
  cores, up to 16 CPUs. Keep all work within the machine-wide 32-logical-CPU
  ceiling. This is a conservative scheduling choice, not a claim that concurrent
  independent fits have already been benchmarked. Do not adopt the failed
  short 32-chain pilot as a production configuration.
- Start with the existing 900-second pilot and 1800-second longer-run limits,
  with outer termination grace and checkpointing. Record stopped/incomplete
  runs. If a new model needs a different budget, forecast and document it before
  launching a larger run; do not repeat silent, unmatched long jobs.
- Raw provenance, calibration and precision caveats stay explicit. Conditional
  development measurements are not exact end-to-end replication. Alternative
  gravity fits and held-out observations remain behind the existing gates.
- No new theory families, paid services, external outreach, publication or
  automatic deletion. Mercury and the broader quantum-gravity programme remain
  open, but this batch does not silently add another observational branch.

## Deliverable

A locally reproducible answer to: **does a second independently measured
oscillation parameter add useful information, or are we fitting noise or prior
structure?** Save configurations, hashes, code snapshots, seeds, failed runs,
joint posterior/covariance plots, diagnostic tables and the next-measurement
decision. No guarantee of detection, a GR violation or a final theory.

Inputs: `data/index/gw250114_multimode_metadata_v1.json` and the existing
archive/reference manifests. No additional configurations or posteriors were
extracted while preparing this plan.
