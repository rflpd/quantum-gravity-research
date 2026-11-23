# Toward Unification: Next Ten Steps

2026-09-15. Revision 3. **APPROVED; FIRST MILESTONE REPORTED, PROGRAMME INCOMPLETE.**
The user approved execution. Read the
[continuation decision register](physics_bridge_v3_decision_register.md) and
[first-milestone report](physics_bridge_v3_milestone_20260915.md). The single
repair pilot passed software checks but failed convergence; its cost forecast
blocked the two longer fits. All milestone sessions have finished.
Approval is not completion; the planning history below remains preserved.

Prepared in response to the request for ten next steps toward a theory of
everything. This updates the research strategy after
[Batch 4](physics_bridge_v2_batch4_20260915.md); it does not mark unfinished
work complete, overwrite the frozen protocol, or reset resource allowances.
This planning turn reviewed local evidence and selected primary literature.
It did not run new fits, acquire observations or derive a new theory.

## Goal And Strategic Change

The long-term goal is a testable account of spacetime, quantum matter and all
fundamental interactions. Improving a classical gravity model is a narrower
achievement. The Standard Model already describes the electromagnetic, weak
and strong interactions but does not include gravity; a unification claim must
address its successful matter/interactions as well as GR.
[CERN's Standard Model overview](https://home.cern/science/physics/standard-model/).

No ten-step programme can guarantee a unique final theory. The next achievable
milestone is an independently checked, physically consistent prediction that
an accessible measurement can distinguish, or a defensible reach limit that
tells us which measurement to pursue instead.

Run measurement repair and theory discrimination in parallel. Give repeated
sampler work a finite budget. Explicitly ask what requires quantum gravity,
rather than assuming every black-hole measurement advances unification.
Use effective field theory as a controlled connection between regimes, not
an arbitrary weighted blend of GR and quantum mechanics. Quantum GR has a
low-energy EFT treatment; this does not supply its full high-energy completion.
[Donoghue, revision 2](https://arxiv.org/abs/2211.09902v2).

## Starting Evidence

- All 12 longer Batch 4 fits finished. Six of six Kerr-linked fits pass sampling
  checks; one of six agnostic fits passes and no agnostic two-seed pair passes.
  Sampling failure is inconclusive about the existence of a second mode.
- The 303,104-evaluation Kerr audit has adequate overlap for processing/noise
  stress controls, but inadequate overlap for both detector-removal cases.
  Conditional small shifts do not establish full instrument robustness.
- Start comparisons change both the amplitude-prior reference epoch and, in
  three detector/start comparisons, the sample-grid phase. Raw-data replication
  and full calibration uncertainty remain unresolved.
- Mercury's tiny numerical shifts have been explained. Antenna/trajectory
  origin mapping, nuisance fitting and the ordinary short-arc baseline remain
  incomplete. The historical perihelion discrepancy is not our target anomaly.
- No alternative theory has been fitted. Existing shortlisted families are
  the parity-even cubic-curvature EFT and the specified Bernus massless dilaton.
- All 67 software tests pass. Software correctness is not physical discovery.
  No numerical research job is currently active.

Evidence: [current state](RESEARCH_STATE.md),
[theory applicability cards](physics_theory_applicability_v1.md),
[reach assessment](physics_claims_and_reach.md). The completed evidence archive
is `data/verification/research_checkpoint_20260915T055903311909Z.tar.gz`.

## Ten Proposed Steps

### 1. Freeze The Questions And Decision Rules

Create a versioned continuation register linking each proposed claim to an
observable, competing explanation, independent falsifier and uncertainty target.
Separate measurement improvement, classical GR departure, quantum-gravity
discrimination and unification. Record every already inspected dataset and
failed analysis choice. Keep the original protocol immutable; any new search
rule gets a prospective amendment before calibration or holdout inspection.

Output: a claim/decision register and explicit dependency map.
Gate: every computational task answers a stated question; no completed fit is
counted as a discovery, and no inspected data become blind validation.

### 2. Repair The Free-Oscillation Measurement Once, Under A Fixed Budget

Diagnose the retained agnostic-chain geometry, boundaries and mode degeneracies.
Choose one prior-preserving reparameterization before new sampling. Verify its
physical prior, ordering Jacobian, likelihood, gradients, coincident-mode and
zero-second-scale limits against the original and independent Gaussian code.
Use the established ringdown machinery, not a new handwritten physics engine.

Start with one 10M pilot and two four-chain primary fits. Retain the existing
900 s pilot and 1,800 s per-long-run limits; forecast cost before launch. Freeze
the new run settings and seeds before sampling and retain all failures. No
automatic retries or new seeds selected to obtain a pass. If this attempt is
inadequate, issue a numerical feasibility result and advance the theory/reach
work; absence of convergence is not absence of a mode.

Output: equivalence tests, cost report and accepted primary measurement or a
specific failed gate. Acceptance remains two independent seeds, Rhat <= 1.01,
bulk/tail ESS >= 400 and zero divergences for reported physical parameters.
Passing diagnostics is necessary, not sufficient, for identifiability.

The orthonormal-mode literature is a useful methodological comparison, but its
amplitude-prior changes cannot be treated as a like-for-like numerical repair.
Transform the prior covariance with any basis change. Do not import a reported
significance into our pipeline.
[Suzuki et al., revised 2026-08-28](https://arxiv.org/html/2605.03576v2).

### 3. Separate Physical Information From Analysis Choices

Use fresh single-detector Kerr fits to replace the failed importance-overlap
checks. A weaker detector need not resolve the same modes; compare predictions
with its expected sensitivity rather than demanding matching marginal intervals.
Apply agnostic detector checks only after step 2 passes.

Freeze a finite matrix separating time cut, fixed-grid conditioning and
common-epoch amplitude prior. Include the declared 8M/10M/12M starts; never
choose the most attractive result. Preserve the old grid and reference-prior
results as different controlled analyses. Carry calibration/PSD uncertainty
where justified inputs exist; explicitly retain conditional status where they
do not. Exact raw recovery requires its own check, not merely small stress shifts.

Output: a nuisance/systematics budget and accepted joint frequency/decay
covariance. Gate: additional information survives relevant controls and is not
created by Kerr relations, prior truncation or a processing convention.

### 4. Calibrate What The Experiment Can Actually Resolve

After the relevant sampling/measurement gates, freeze a recovery statistic and
analysis rule. Run the existing proposed 32-realization throughput pilot with
known one-mode controls and two-mode injections, including nearly coincident
oscillations, weak second components and ordinary GR alternatives. Declare
parameters, noise treatment and nuisance refitting before generating outcomes.

Keep calibration and evaluation realizations disjoint. Use binomial uncertainty
and measured costs to size any larger ensemble; no numerical discovery claim
from an unsupported false-alarm tail. Distinguish a conditioned-Gaussian pilot
from full raw-pipeline calibration. An alternative-theory injection also needs
the equation/validity gates in steps 5-6. Broader calibration can follow step 8's
reach decision; it must not expand automatically to occupy CPUs.

Output: recovery, coverage and false-positive curves with uncertainties and
minimum resolvable departures. Gate: a calibrated decision rule, not a positive
amplitude interval or a flexible model's lower residual.

### 5. Derive Predictions From At Most Two Consistent Models

Continue the existing cubic-curvature EFT and Bernus massless-dilaton cards;
drop either if it cannot make a usable prediction. For each specify the action,
fields, matter couplings, dimensions, symmetries, GR limit, approximation order
and validity scale. Check conservation identities and physical degrees of
freedom, with quantum-consistency questions explicitly restricted to the regime
actually analysed. Algebraic checks are not proof of a UV completion.

Produce equation-to-observable code and independent symbolic/numerical checks.
For the EFT require spin-2 ringdown predictions, applicable polarizations,
source/detector mass conversion, spin accuracy and truncation error. For the
dilaton require linked dynamics and light propagation, not an unrelated
black-hole scalar model substituted under the same name. Cite each equation's
source and label genuinely new conjectures separately.
[Cano et al.](https://arxiv.org/abs/2307.07431),
[Maenaut et al.](https://arxiv.org/abs/2411.17893),
[Bernus et al.](https://arxiv.org/abs/2301.01186).

Output: executable prediction maps, uncertainty bounds and a falsifier for
each surviving family. Gate: predictions are valid and distinguishable after
nuisance fitting; arbitrary model-blending functions are not candidate theories.

### 6. Connect Weak Gravity, Strong Gravity And Matter Without Relabelling Couplings

Build a dependency-aware constraint map from the same underlying action.
Compare applicable planetary, pulsar, clock, equivalence-principle, cosmological
and particle results only after deriving their parameter mappings. Record
shared data and priors; a published posterior is not automatically a likelihood.
Use CERN constraints only if the model predicts the relevant particle process.

For Mercury, first estimate nuisance-projected reach. Close phase-center mapping
and complete a bounded ordinary short-arc fit only to the precision justified
by that question. If the proposed parameter cannot be identified, retain it
as a pipeline benchmark; do not interpret a spacecraft short arc as a new
planetary-precession measurement. Zero effect in a regime is also a prediction.

Output: allowed, excluded, unmeasurable and unknown regions, including theory
error. Gate: at least one theoretically valid allowed region is testable.
Different families remain alternatives, not parts of a unified theory just
because each improves a different dataset.

### 7. Specify A Test That Actually Concerns Quantum Gravity

Create a prediction/assumption table for a selected quantum-sensitive observable
and explicit classical competitors. Begin with a bounded low-energy quantum
gravity or gravity-mediated-entanglement calculation from primary literature.
Specify the observable, coupling, quantum state, approximation, nuisance
interactions and what distinguishes gravitational mediation from quantum matter
effects. Mark inaccessible precision honestly. Source review and a theoretical
benchmark are allowed here; no laboratory dataset or third observational theory
family is silently added.

Current literature disagrees about the scope of entanglement-based inference:
Di Biagio's paper, accepted 2026-09-01, stresses assumptions behind locality
theorems and quantitative model comparison, while Marletto and colleagues
defend the witness against a proposed classical counterexample. This is an
assumption audit to reproduce, not a debate settled by this plan.
[Di Biagio, PRD accepted article](https://journals.aps.org/prd/accepted/10.1103/r8ry-sp35),
[Marletto et al.](https://arxiv.org/abs/2511.07348v1).

Use string theory/holography as a source of explicit consistency and matching
calculations where applicable. A specified AdS/CFT example has special geometry,
field content and limits; it is not automatically a model of our observed
universe. A string-inspired EFT coefficient would not select a unique string
construction. An inference of unification additionally needs a justified route
to GR and the successful Standard Model matter sector.
[Maldacena's original duality proposal](https://arxiv.org/abs/hep-th/9711200v3).

Output: one source-grounded discriminant with assumptions and required precision,
or a documented inability to distinguish the selected alternatives. Gate:
identify what would require quantum structure; a classical ringdown deviation
alone cannot satisfy this step.

### 8. Choose The Next Measurement By Discriminating Power

Combine calibrated sensitivity where available, remaining theory parameter
space, nuisance degeneracy, theory error and acquisition/compute costs. Rank
prospective measurements by expected model separation with uncertainty, not
file count or apparent anomaly size. Use forecasts explicitly labelled as
forecasts where calibration or public data are unavailable.

Initially assess the existing GW and Mercury validation branches using metadata
and applicable published noise/response information. A lab, particle or
cosmological extension must have a concrete public likelihood/data product,
licensing/access check, byte estimate and equation-to-observation map before
acquisition. No bulk CERN/JWST downloads without an informative target.

Output: a ranked acquisition/experiment recommendation and signed-off manifest
for the chosen existing branch. Gate: a feasible measurement can discriminate
the surviving predictions. Preserve frozen holdout selection; a mass/spin-ranked
replacement needs a prospective amendment, not post-hoc event substitution.

### 9. Make Predictions Before Inspecting Reserved Data

Only after baseline, theory, sensitivity and decision-rule gates, freeze the
theory parameters and permissible nuisance updating. Follow the v1 metadata
rules for two locally uninspected BBH events or two eligible Mercury arcs.
Record selection and exclusions before inspecting strain/residuals. If the
selected data exceed the remaining allowance, defer acquisition instead of
choosing an easier holdout. Development material cannot become a new test.

Carry the same underlying couplings across observations, including justified
scale dependence; do not refit a new fundamental coefficient per event.
Propagate redshift, waveform and shared-calibration uncertainties. Use a
dependency-aware joint or predictive likelihood rather than multiplying
unrelated significance scores. Retain ordinary GR and instrumental alternatives.

Output: predictive survival/rejection report plus independent implementation
checks. Gate: a prospective prediction survives declared error controls.
Even success here would require further independent observations and expert
scrutiny before a discovery or unification claim.

### 10. Audit The Result And Choose The Next Decisive Test

Have separate derivation and implementation checks try to invalidate the result.
Agreement between generated explanations is not independent verification;
use mathematical identities, alternative numerical calculations and untouched
measurements. Archive equations, sources, hashes, commands, environments,
seeds, failures, cost measurements and bulk-data recovery recipes throughout.

Report the strongest justified result: replication, improved measurement,
sensitivity/exclusion limit, unresolved anomaly, supported classical deviation,
or quantum-model discrimination. Record which assumptions and competing models
remain. Do not rename these outcomes a theory of everything. Select one next
measurement by expected information gain, with uncertainty in that ranking.

Output: verified local checkpoint and a falsifiable next-cycle recommendation.
Gate: another researcher can reproduce the evidence and understand its limits.
External outreach, publication and off-machine backup require separate scope;
local snapshots alone are not durable external preservation.

## Dependencies And First Milestone

Step 1 begins the cycle. Measurement work follows 2 -> 3 -> 4. Theory work
5 -> 6 and the quantum-discriminant review in 7 can run concurrently without
waiting for sampler convergence. Preliminary reach screening in 6-8 may stop
uninformative work early; final rankings use calibrated results when available.
Step 9 waits for all applicable gates, not for every unrelated branch to finish.
Step 10 records rejected and incomplete branches as well as successes.

First bounded milestone after approval: the step-1 register, equivalence checks
and at most one pilot plus two primary free-mode fits in step 2, alongside a
fixed review of the two theory maps and step-7 witness assumptions. No new bulk
observations, injections, alternate-theory fit or reserved data in that milestone.
If either primary seed fails, stop this repair batch and report the failure;
theory/reach work can continue. Larger matrices need a costed finite manifest
recorded before launch, within the inherited resource envelope.

## Resources And Research Method

Use a machine-wide elastic pool of at most 32 logical CPUs, preferring physical
cores before SMT and ranking layouts by effective samples per wall/CPU hour.
The failed short 32-chain benchmark is not a production configuration.

| Ready work | Logical-CPU ceiling |
| --- | ---: |
| Independent GW fits and recovery work | 16 |
| Mercury baseline or reach calculations | 8 |
| Theory numerical cross-checks | 4 |
| Verification and independent checks | 4 |

These are shared ceilings, not promises of simultaneous utilization. Idle
allocation can move to ready work only within the total; avoid nested numerical
threads and hidden worker oversubscription. Retain one BLAS/OpenMP thread per
worker unless a measured alternative fits the same budget. Record actual
affinity, wall/CPU time, memory, accepted ESS and stopped jobs. A literature
review does not become faster merely by occupying numerical workers.

Retain the cumulative 10 GiB acquisition limit, 100 GiB free-disk reserve,
four HTTP transfers total and two per host. The latest check found 136 GiB
free; recheck before execution. No paid compute, automated deletion, publication,
external account changes or outreach. No new operational config or protocol
amendment has been frozen by writing this proposal.

Use LLM assistance for source comparison, explicit assumption tables, bounded
algebra/code generation and adversarial checks. Log proposed and rejected
hypotheses and inspected outcomes so additional iterations cannot quietly
overfit the same data. More fluent explanations are not more evidence.

## Source Review Scope

Links above were checked on 2026-09-15. This is a targeted planning update,
not an exhaustive frontier review or an independent rederivation of every
paper. In particular, the current entanglement debate and orthonormal priors
are reasons for explicit checks, not newly validated experimental findings.
Version-pin equations and downloadable artifacts again during execution;
retain later corrections rather than silently updating a completed analysis.
