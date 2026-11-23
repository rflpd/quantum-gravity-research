# Physics Bridge: Next Ten Steps

Revision 1, 2026-09-14. **APPROVED; EXECUTION IN PROGRESS.**

This is the updated cross-project execution plan requested after discussing
black-hole signatures, parallel computing, effective theories, CERN and fusion.
The user's subsequent "lets go" approves the ordering and local resource limits
below. The pre-approval revision is preserved in the previous dated checkpoint.
Progress is recorded in RESEARCH_STATE.md; approval is not completion.

Execution checkpoint: [2026-09-14 batch](physics_bridge_execution_20260914.md).
Two converged real-strain development fits and the Mercury rounding audit are
complete. Exact ringdown reproduction and the Mercury orbit fit are not.

## Objective

Find a reproducible, physically interpretable connection between measurements
of gravity and matter across different regimes. Seek a correction to established
physics only when it makes distinguishable predictions and survives controls.
The long-term goal remains a better account of gravity and quantum physics;
a classical gravity anomaly alone would not establish their unification.

Concrete success for the next cycle is a validated baseline plus a defensible
measurement, exclusion limit or sensitivity limit. A new theory is a possible
outcome, not an assumed deliverable or a guaranteed reward for more compute.

## Starting Point

- Mercury: two real tracking arcs, calibration/trajectory/attitude support,
  reproducible artifact audits and a precise-time pilot. Four small residual
  changes and the antenna origin mapping need resolution. No dynamical orbit fit.
- Black holes: real GW250114 H1/L1 strain and published GR posterior samples
  downloaded. Data gaps and injection flags identified. No local strain fit.
- Forecast: 2,048 synthetic trials used 32 worker processes. A single complex
  mode can absorb frequency changes into mass/spin; extra information is needed.
- JWST: candidate spectra and two imaging epochs. Not a sufficiently sampled
  light curve for a periodicity claim, and not direct horizon-scale imaging.
- CERN/fusion: source review only. No local collision or fusion-data analysis.

The old Mercury plan remains a historical progress record: its steps 1-2 have
a verified pilot and step 3 is unfinished. This revised numbering is a new
work cycle, not a relabelling of those unfinished steps as complete. All ten
steps below are approved; inherited evidence does not make their gates pass.

## Ten Approved Steps

1. **Freeze evidence and the evaluation protocol.** Inventory observations,
   published model-dependent estimates and simulations separately. Record
   uncertainties, units, clocks, frames, provenance and shared inputs. Declare
   success metrics, tuning limits, control cases and rules for selecting new
   validation observations before examining their residuals. The two inspected
   Mercury arcs and GW250114 pilot are development data, not untouched tests.
   Deliverable: versioned protocol, evidence manifest and validation-selection
   register. Gate: no reused input counted as independent evidence.

2. **Close Mercury's measurement-model gaps.** Explain the four small changes
   in the precise-time rerun; resolve mechanical origin versus trajectory center
   of mass; apply antenna offsets with spacecraft MET-derived event epochs and
   the correct transmit/receive geometry. Preserve flagged observations and
   justify any later exclusion with independently reproducible quality rules.
   Deliverable: calibrated measurement model, regression tests and uncertainty
   inventory. Gate: unresolved instrumental terms cannot be called gravity.

3. **Fit and validate an ordinary Mercury baseline.** Reproduce a published
   short-arc reduction using established orbit-determination software, adequate
   force modelling and nuisance-parameter fitting. Check numerical convergence,
   parameter recovery and residual correlations. A spacecraft short-arc fit
   does not automatically identify planetary precession or a new force.
   Deliverable: fitted baseline, parameter covariance and comparison to the
   reference method. Gate: demonstrate relevant parameter sensitivity; otherwise
   constrain the scope or obtain a better observation before equation search.

4. **Reproduce a real black-hole ringdown analysis.** Use GW250114 as a known
   benchmark and reproduce released settings with an established likelihood.
   Handle gaps, quality flags, continuous-wave injections, calibration, noise
   estimation, mode covariance and ringdown start-time sensitivity. Use an
   appropriate sample rate for the declared precision. Compare ringdown with
   separately fitted inspiral information or genuinely resolved extra modes,
   tracking shared assumptions and correlations. Do not use the published
   full-signal GR posterior as independent proof of GR.
   Deliverable: reproducible strain fit and mass/spin/mode uncertainty report.
   Gate: baseline recovery is stable across justified analysis choices.

5. **Build ordinary astrophysical alternatives.** For light-based candidates,
   compare accretion/plasma, star formation, dust, blending and instrument
   effects before invoking new gravity. Use published laboratory-plasma work
   to inform applicable reconnection/heating models; justify scaling from lab
   conditions to astrophysical conditions. A temporal search requires suitably
   sampled time-series data, not our two-epoch images. EHT imaging is a bounded
   optional extension only after selecting a concrete visibility-domain test;
   a ring-shaped reconstructed image alone is not a gravity likelihood.
   Deliverable: competing-model and discriminating-observable table. Gate:
   either identify an informative measurement or defer the light-based test.

6. **Choose at most two physically specified alternative families.** Keep GR
   as the baseline. Review an effective-field-theory correction and/or a
   specified scalar/dilaton model, choosing only families with usable prediction
   machinery. Write their action, parameter definitions, matter couplings,
   validity scale, classical/GR limits and required stability conditions.
   Derive or source predictions for each relevant observable. Check whether
   the chosen theory actually modifies vacuum black-hole ringing; a modified
   weak-field force need not do so. Treat an arbitrary frequency shift or
   model-blending function as a diagnostic, not a fundamental theory.
   Deliverable: reviewed equations-to-observables maps and falsifiers. Gate:
   calculate distinguishable predictions in a stated regime of validity before
   fitting an alternative. If no family passes, continue baseline science only.

7. **Apply external constraints before expensive searches.** Map the selected
   model to applicable collider/particle measurements, equivalence-principle
   tests, clocks, planetary/pulsar results and cosmological constraints. CERN
   constraints apply only when the proposed interaction predicts a relevant
   laboratory effect. Prefer published likelihoods, covariance tables and
   validated reinterpretations; do not bulk-download collisions without a
   defined measurement. Track scale-dependent parameter mappings and shared
   data rather than multiplying unrelated scores or double-counting posteriors.
   Deliverable: parameter-constraint and applicability matrix. Gate: a remaining
   allowed region with measurable predictions, or a documented exclusion.

8. **Measure real pipeline sensitivity using parallel recovery tests.** Replace
   arbitrary forecast errors with validated noise and joint parameter models.
   Run null controls and injected effects through the entire reduction,
   including selection, nuisance refitting and all permitted search choices.
   Start with a throughput pilot, then size the ensemble to the uncertainty in
   the false-alarm rate and detection power we need to report. A thousand null
   trials cannot establish a five-sigma tail. Label known-answer recovery as
   unblinded; genuine blind injection requires independent custody of the answer.
   Deliverable: recovery, coverage, false-alarm and compute-cost curves. Gate:
   credible sensitivity after systematics, not just a lower training residual.

9. **Make and test independent predictions.** Freeze candidate parameters and
   the declared updating rule before inspecting reserved measurements. Obtain
   the selected fresh tracking arcs or other merger events within the approved
   acquisition envelope. Compare predictive performance with GR, refitting
   only nuisance terms allowed in advance. Carry the same underlying theory
   across regimes with justified mappings, not a new coefficient per object.
   Cross-check with an independent implementation; require external expert
   review before a public discovery claim, without contacting anyone under this
   approval alone. Deliverable: reproducible survival/rejection report. Gate:
   independence, search-wide error control and robustness to known systematics.

10. **Archive results and select the next decisive measurement.** Preserve
    negative results, failed fits, model exclusions, seeds, exact commands,
    versions, checksums and recovery recipes. Report separately: replicated
    physics, improved measurement model, sensitivity limit, unresolved anomaly,
    and any independently supported deviation. Rank follow-up work by expected
    discrimination per unit cost. A quantum-gravity claim additionally needs
    quantum-consistent predictions distinguishable from classical alternatives.
    Deliverable: verified local checkpoint and next-cycle recommendation.
    Gate: another researcher can reproduce the stated conclusion and its limits.

## Parallel Scheduling

After approval, step 1 establishes the common protocol. Then independent work
can overlap: Mercury steps 2-3; gravitational-wave step 4; astrophysical step 5;
and theory/constraint review for steps 6-7. The latter may proceed before a
baseline finishes, but alternative-model fitting must wait for the relevant
baseline and physics gates. Step 8 uses only ready pipelines, step 9 requires
its sensitivity checks and frozen predictions, and step 10 records every outcome.

Initial local CPU allocation when all computational work is ready:

| Work | Worker Ceiling |
| --- | ---: |
| GW fits and recovery batches | 16 |
| Mercury fits and sensitivity checks | 8 |
| Astrophysical comparisons | 4 |
| Verification and cross-checks | 4 |
| Total active numerical workers | 32 |

This is a shared elastic pool: idle capacity can move to ready jobs, up to 32
workers for one batch. Limit BLAS/OpenMP/Numba internal threads to one per worker
unless a measured alternative stays within the same total. Serial setup and
dependencies cannot be made parallel by merely requesting more threads.
Record actual workers, wall time, summed CPU time, memory and throughput.
These are local compute workers, not a request to purchase additional agents.

## Approved Resource Envelope

- Local machine only; no paid compute, telescope bookings, external account
  changes, publication or outreach under this approval.
- Initially at most four simultaneous HTTP transfers in total, at most two per
  archive host. Count internal ranged connections in that total as well.
- Acquire at most 10 GiB of additional data/support products in this cycle and
  retain at least 100 GiB of free disk; recheck actual capacity first. A dataset
  exceeding the remaining allowance gets a manifest and recommendation, not an
  automatic download. Software/scratch space must also respect the free reserve.
- Preserve existing active data. Do not delete raw observations to meet a limit;
  propose retention changes with hashes, URLs and rerun recipes separately.
- No unbounded hypothesis generation or automatic search expansion. Report at
  baseline, sensitivity and validation milestones; checkpoint each finished batch.

## Stop Or Redirect Rules

If support data or a calibration cannot be validated, document the exact gap
and advance another ready branch. If a candidate is already excluded, cannot
be distinguished after nuisance fitting, or predicts no effect in an experiment,
record that result and stop testing it there. If adequate holdout data do not
exist within the envelope, deliver a sensitivity result and an acquisition
proposal rather than relabel inspected data as independent validation.

Do not keep fitting the same noise to occupy the CPUs. More samples are useful
when they address a measured uncertainty or test a genuinely new prediction.

## References And Continuity

This revision builds on the source review already recorded on 2026-09-14;
it does not claim a new literature search or any newly completed analysis.
Recheck release versions and relevant new publications when executing each step.

- [Current evidence and commands](RESEARCH_STATE.md).
- [Existing Mercury plan and unfinished gates](mercury_discovery_next_10_steps.md).
- [Black-hole forecast, real-data manifest and limitations](black_hole_equation_evidence.md).
- [EFT, CERN and fusion connections with primary sources](physics_bridges_and_laboratory_constraints.md).
- [Lessons from research-agent evaluations](agent_research_lessons_20260914.md).

Approval covers this ten-step revision and its bounded, parallel local execution.
The frozen v1 protocol is recorded in config/physics_bridge_protocol_v1.json
and docs/physics_bridge_protocol_v1.md. Amendments must be separate versions.
