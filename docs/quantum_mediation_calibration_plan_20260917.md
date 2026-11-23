# Quantum Mediation: Calibration Before Interpretation

Date: 2026-09-17. Status: **APPROVED AND COMPLETE FOR ALL FIVE BATCH STEPS**.
The user approved the proposal below. Read the
[results and decision](quantum_mediation_calibration_results_20260917.md) and
[pre-run derivation/source audit](quantum_mediation_calibration_derivation_20260917.md).
269 exact quadratic histories and the out-of-domain control passed; all 152
main tests passed in that batch. The subsequently approved
[prior-art/apparatus audit](mediation_prior_art_results_20260917.md) is also
complete: the restricted ceiling is a known-method corollary, not established
novelty. Stop expanding this branch as a discovery search. All 156 current
main tests pass; the next proposed task is an apparatus phase/noise audit,
not separately approved or run.
The original proposal below is preserved as the pre-execution contract.

## What Changed

All five [filter-batch steps](discovery_next_steps_20260917.md) are complete.
The [results](discovery_filter_results_20260917.md) verify a synthetic
bias/noise tradeoff, not new physics or an error in a published paper.
**Stop expanding that branch.** Its 198 histories, 48 controls, independent
artifact verification and 138 passing main tests remain reproducible locally.

The [discovery programme](quantum_gravity_discovery_plan_20260917.md) retains
its long-term objective: independently testable progress connecting gravity
and quantum dynamics. Its original selection steps 1-3 are complete; the
restricted filter pilot does not complete discovery milestones 4-10. This
proposal advances candidate B to the next priority, without claiming that it
is novel or that it will solve unification. Astronomy and Mercury work remain
separate, inactive lanes, not evidence for this proposed laboratory model.

## Exact Question

**Under a declared matter-only model, which measured transfer probabilities,
and possibly coherent transfer amplitudes, suffice to bound a false-positive
entanglement signal?** Test sufficiency; do not assume that population
measurements are either always sufficient or always insufficient.

Start with a restricted, fully specified model:

- Two fixed, spatially defined subsystems A and B, each with two orthogonal
  accessible modes; two identical bosons total, initially one in each
  subsystem in a known product path state.
- Closed, number-conserving quadratic matter dynamics only:
  `H_m(t) = hbar sum_ij h_ij(t) a_i^dagger a_j`, with `h = h^dagger`.
  The endpoint single-particle propagator is
  `U1 = T exp(-i integral h(t) dt)`; the fixed-two-boson space has dimension 10.
- Exact induced evolution, not a low-order perturbative truncation. No
  unmodelled modes, loss, two-body interactions or occupation-dependent
  couplings. These exclusions are limitations, not facts about an apparatus.
- Local number projection selecting one particle in each subsystem, with
  success probability `p_s` reported and bounded below by `p_min > 0`.
- A fixed logical basis and witness
  `W = I/2 - |Phi+><Phi+|`, where
  `|Phi+> = (|0_A 0_B> + |1_A 1_B>)/sqrt(2)`.
  Freeze the input and any readout rotations before evaluating results.

Compare three explicitly different calibration records: total retained
particle number only; transfer probabilities for every prepared single-mode
basis input; and phase-sensitive transfer information if necessary. Record
all output populations, including cross-subsystem transfer. Conservation of
total particle number does not by itself exclude exchange between A and B.

Let `C` describe those calibration intervals and their uncertainty convention.
The proposed target is a certified upper bound on

```text
B(C, p_min) = sup <Phi+|rho_success(U1)|Phi+>
             over unitary U1 consistent with C and p_s >= p_min.
```

Unknown coherent phases are nuisance variables constrained by a common
unitary, not independently adjustable probabilities. If the feasible set is
empty, report inconsistent assumptions/calibrations, not a discovery. A loose
bound of 1 is valid but provides no discrimination. A witness comparison must
include calibration, state-preparation and readout uncertainty; do not silently
apply a pure-input, perfect-readout result to uncertain laboratory data.

An observed Bell fidelity above a valid bound, with its uncertainty accounted
for, would exclude **this specified nuisance class**. It would not establish
gravity as the cause, quantization of gravity, a unique microscopic theory or
a bridge to GR. No apparatus, calibration dataset or measurement reach has
yet been established for this project.

## Next Five Steps

### 1. Audit The Nearest Results And Set A Novelty Gate

Use the four already cached, versioned primary papers and the
[source audit](discovery_source_audit_20260917.md). Locate exact assumptions,
subsystem definitions, postselection rules and any existing calibration bounds.
Compare propositions/equations, not just abstracts or positions in a debate.

Known exchange-induced entanglement, species/barrier controls and generic
continuity inequalities are prerequisites, not novelty targets. Stop early
if the proposed result is already covered and no precise, useful gap remains.
If essential prior art is unavailable locally, record the gap and defer the
novelty claim; this batch has no new source-acquisition allocation.

Output: source-to-assumption table, nearest known bound and a specific
candidate improvement or a documented no-go decision.

### 2. Freeze The Measurement And Model Contract

Specify the prepared product state, subsystem/readout basis, calibrated inputs
and outputs, uncertainty sets, allowed dynamics and success-probability floor.
Distinguish an exact-identifiability question from a conservative robustness
bound. Transfer probabilities alone might already give a useful bound; do
not demand phase-sensitive measurements without showing their added value.

Require calibration and witness runs to constrain the same matter channel.
A nominally gravity-off setting is not automatically a valid calibration if
it also changes matter propagation. List apparatus quantities that would need
measurement, without assuming experimental access or achievable precision.

Output: hash-linked proposed execution specification and claim/failure
criteria, frozen before numerical exploration. Do not modify parent protocols
or add a fitted physical theory family.

### 3. Derive A Bound Or A Within-Class Ambiguity

Seek an analytic or otherwise certified conservative bound first; attempt a
tighter bound only where that improves a stated measurement requirement.
Separate standard norm inequalities from any candidate new operational result.

Alternatively, construct two admissible propagators with the same specified
calibration record but different witness predictions. Such a pair establishes
non-identifiability for that record, not automatically the absence of any
useful worst-case bound. State the minimal extra calibration it motivates.

Output: derivation, assumptions, limits and strongest attempted counterexample.
The conclusion may be that the proposed measurement is insufficient or that
the useful bound was already known. Do not replace a failed proof with a scan.

### 4. Independently Challenge The Derivation

If the novelty and specification gates pass, compare exact induced
single-particle transformations with evolution in the ten-dimensional Fock
basis. Use declared constant/piecewise-constant generators for independent
time-evolution checks. Freeze grids, tolerances, phase cases and any seeds.

Include block-local evolution, exchange with postselection, normalization,
unitarity and small-success-probability controls. Vary permitted phases
adversarially. A controlled two-body phase interaction with no particle transfer
is an explicitly out-of-domain limitation control, not a counterexample to a
theorem limited to quadratic dynamics. Random samples and optimizer output
cannot certify a global supremum or replace the analytic argument.

Output: bounded reproducible checks, failures retained, independent artifact
verification and focused regression tests. No numerical run is started by
this planning update.

### 5. Assess Novelty, Measurement Reach And Whether To Continue

Return to the closest published result and identify the exact difference, if
any. Map a surviving bound to needed calibration accuracy and success rate;
keep missing apparatus data explicit. State which other explanations remain
outside the model and what an independent verifier would need to reproduce it.

- **Continue** only with a defensible candidate contribution and a concrete
  operational consequence; propose the next validation, do not launch it.
- **Revise** only for a named missing assumption or measurement that can be
  resolved in another bounded task, not to tune around a negative result.
- **Stop** if already known, non-discriminating, out of scope or unsupported by
  the stated evidence. Preserve the negative result and do not widen the scan.

Output: decision report, source/assumption ledger, restart instructions and
verified local checkpoint. A gate-triggered early stop is a valid batch
outcome; skipped derivations/tests must remain marked not executed.

## Proposed Budget And Boundaries

On approval, execute these five steps conditionally through the decision,
including early termination at a failed gate. Proposed new ceiling:
**300 seconds aggregate numerical experiment/verification time, one worker,
one numerical-library thread, 1 GiB working memory and 20 MB generated output**.
Freeze exact accounting before execution; report derivation, implementation
and regression-test time separately. This is a proposed new allocation, not
permission to spend unused filter-pilot time or a promise of five-minute total
turnaround. A ten-dimensional control does not justify 32 parallel workers.

No new downloads, paid services, outreach, observations, MCMC, physical fits,
holdout inspection or automatic deletion. Preserve the 100 GiB free-space
reserve, frozen parent protocol/register and all previous artifacts. Retain
source identifiers, exact methods, hashes, results and failed attempts locally.
Checkpoints remain local snapshots, not off-machine or public archives.

## Local Primary-Source Starting Set

These are the already audited versions, not a fresh or exhaustive literature
search. Step 1 must establish whether they cover the proposed bound.

- [Aziz and Howl, arXiv:2510.19714v3](https://arxiv.org/abs/2510.19714v3).
- [Marletto et al., arXiv:2511.07348v1](https://arxiv.org/abs/2511.07348v1).
- [Gundhi et al., arXiv:2604.19696v3](https://arxiv.org/abs/2604.19696v3).
- [Vidal and Iyer, arXiv:2607.03429v1](https://arxiv.org/abs/2607.03429v1).

At proposal time this update changed documentation and active priorities only.
The later approved execution and its limited claims are in the report above.
