# Physics Bridge: Next Steps, Revision 2

2026-09-14. **APPROVED; THREE BOUNDED BATCHES REPORTED, PROGRAMME INCOMPLETE.**

The user approved this revision on 2026-09-14. Execution begins with the bounded
benchmark, profiling and reach milestone below. This is not completion of all
ten steps and does not amend the frozen protocol.

First batch: [milestone report](physics_bridge_v2_milestone_20260914.md),
[claim/reach table](physics_claims_and_reach.md), and
[theory applicability cards](physics_theory_applicability_v1.md).
Next batch approved separately; see its
[processing and sampler report](physics_bridge_v2_batch2_20260914.md).
The user's subsequent "lets go" executes the
[posterior-sensitivity and scaling batch](physics_bridge_v2_batch3_20260914.md).

Prepared after the real-strain development fits and Mercury rounding audit.
This refines the unfinished [approved ten-step programme](physics_bridge_next_10_steps.md).
It does not restart its data allowance, erase failed runs, change the frozen
protocol or mark inherited work complete. Preparation of this plan included a
targeted primary-source update, not new numerical research or a comprehensive
literature review.

## Final Goal

Develop and test a physically consistent account connecting gravity and quantum
physics: recover established results where they work, derive distinguishable
predictions where they may fail, and test those predictions on new measurements.

An unexplained residual, a better classical fit, or an extra scalar field would
not alone establish quantum gravity. No finite observational programme can
guarantee discovery of a unique final theory. The achievable next milestone is
a validated measurement with demonstrated power to discriminate a specified
model, or a defensible conclusion that this experiment cannot discriminate it.

The strategic change is to run **measurement validation and theoretical
discrimination in parallel**, so that we do not spend indefinitely perfecting a
dataset that cannot answer the fundamental question. Creative derivation is
welcome; data-driven alternative fitting remains gated by baseline validation.

## Starting Evidence

- Two converged GW250114 development fits estimate about 246 Hz and 4.6 ms
  decay under a single Kerr mode. They are not independent events or a GR test.
- Native detector timestamps match a released 10M reference, but conditioned
  strain differs. The actual reference autocovariance is available locally.
- A provisional 0.6-second smoke run stopped after 612 wall seconds without
  a posterior. It must inform throughput planning, not be counted as success.
- Mercury's four tiny timing changes are explained by rounding. Phase-center
  geometry and the dynamical orbit fit remain incomplete. The historical
  perihelion discrepancy is not an outstanding anomaly in these data.
- JWST two-epoch imaging cannot establish periodicity. CERN/fusion inputs
  remain source review, not locally fitted experiments.

Evidence, versions and commands: [execution checkpoint](physics_bridge_execution_20260914.md).

## Ten Next Steps

### 1. Define What Would Count As Progress

Create a claim-to-test table for three distinct outcomes: improved measurement,
departure from the specified GR/astrophysical baseline, and evidence relevant to
quantum gravity. For every proposed effect record its predicted size, physical
scale, adjustable parameters, ordinary confounders and independent falsifier.
Perform an initial order-of-magnitude reach assessment before expensive fitting.

Deliverable: `docs/physics_claims_and_reach.md`.
Gate: an explicit observable and a reason the available measurement could
constrain it. A vague "missing variable" or oscillation is not a target model.

### 2. Separate GW Likelihood Replication From Raw-Data Replication

Choose the locally available companion **10M single-220 result** as one precisely
specified benchmark. Preserve the earlier 10.5M discovery comparison separately.
Pin its amplitude prior, mass bounds, noise covariance, duration, target times,
source commit and dependencies. Verify the full commit behind the abbreviated
released version before claiming an exact runtime match.

In one subtask, test the likelihood on the released processed strain and its
covariance. In a second, independently reconstruct those samples from public
native-rate strain. Inspect calibration release, window boundaries, filter order,
edge trimming, sample alignment and implementation changes. Quantify differences
after whitening with the same covariance, not only in raw strain units.

Deliverable: input-difference report and fixed-parameter likelihood comparisons.
Gate: both parts must pass for an end-to-end replication claim. Reusing released
processed inputs is valid software verification, not independent raw recovery.
If exact reconstruction is impossible, state why and bound its effect; do not
silently substitute the published series or a different PSD.

### 3. Make The Validated Calculation Fast Enough

Profile loading, compilation, covariance factorization, likelihood/gradient
evaluation and sampling separately. Evaluate supported analytic marginalization,
cached factorizations and independent-chain scheduling while preserving the
chosen likelihood and priors. Changing to an easier prior is a different model,
not a speed improvement. Validate any approximation against full calculations.

Benchmark feasible 4/8/16/32-CPU layouts, holding total active CPU use within 32.
Rank layouts by effective samples per CPU-hour as well as wall time and memory.
Record chain progress and enforce runtime limits; do not repeat the silent,
unmatched long-window run at larger scale.

Deliverable: timing breakdown, numerical-equivalence tests and batch cost forecast.
Gate: agreement on fixed-parameter likelihood ratios before production chains,
then two independent seeds meeting Rhat <= 1.01, bulk/tail ESS >= 400 and zero
divergences. Passing these checks is necessary, not sufficient, for replication.

### 4. Finish Mercury Only To The Precision The Question Requires

Resolve adaptor-ring/trajectory center mapping and its uncertainty, apply
antenna offsets using spacecraft-clock switch times, and test precision
convergence. Use established orbit-determination machinery for a short-arc GR
baseline with relevant forces and nuisance terms. Preserve flagged samples and
record the independent rationale for any quality exclusion.

Calculate sensitivities and degeneracies with initial state, station geometry,
solar mass/oblateness and propagation corrections. First ask whether an allowed
new interaction could be distinguished at all; do not infer planetary precession
from a short spacecraft arc or treat a fitted SPK as independent observations.

Deliverable: calibrated short-arc fit, uncertainty budget and parameter-reach report.
Gate: useful sensitivity after nuisance fitting. If absent, retain Mercury as
a verification benchmark and move discovery effort to the more informative test.

### 5. Obtain More Than One Black-Hole Constraint

After baseline recovery, compare the fundamental-mode fit with justified
additional-mode models and/or a separately fitted pre-merger segment. Evaluate
ordinary GR overtones, nonlinear contributions where a validated waveform is
available, noise structure and start-time dependence before alternative gravity.
Keep mode covariance, shared sky/timing choices and segment correlations explicit.

Assess the newly released orthonormal-mode implementation as a cross-check, not
as an automatic increase in evidence. A basis change must carry the same prior
measure and Jacobian for a like-for-like comparison. Extra parameters that the
data cannot identify do not supply independent constraints.

Deliverable: measured joint mode uncertainty and a list of identifiable parameters.
Gate: additional information demonstrably breaks a mass/spin/model degeneracy.
Never use the full-signal GR posterior as independent proof of its own prediction.

### 6. Specify At Most Two Testable Theory Families

Review one gravitational effective-field-theory correction with usable tensor
ringdown predictions and one explicitly specified scalar/dilaton model. Select
zero, one or two only after checking their relevance; string-inspired does not
mean uniquely predicted by string theory. Do not substitute test-scalar or
electromagnetic modes for gravitational-wave modes.

For each write the action, matter couplings, equations, dimensions, GR limit,
validity scale and consistency conditions. Derive the observable corrections,
including any extra degrees of freedom required by the theory, and estimate
truncation errors. Use symbolic checks and an independent numerical calculation.
Distinguish genuinely quantum contributions from classical higher-curvature or
new-field effects. Ask whether inequivalent underlying theories predict the
same accessible signal; if so, record that observational ambiguity.

Deliverable: reviewed equation-to-observable maps and an explicit falsifier per family.
Gate: a valid, nondegenerate prediction in the regime our data measure. An
arbitrary frequency shift remains a diagnostic, not a fundamental theory.

### 7. Eliminate Excluded Or Unmeasurable Proposals Early

Map each surviving model to applicable planetary, pulsar, equivalence-principle,
clock, cosmological and particle constraints. CERN data matter only for a
specified predicted interaction; laboratory plasma informs ordinary emission
models where dimensionless physical regimes are comparable.

Prefer published likelihoods, covariances and validated parameter mappings to
bulk raw-data acquisition. Track shared observations and prior assumptions.
Compare the remaining allowed effect with our measured sensitivity and theory
error. An effect too small here is not a falsified theory; a truly excluded
parameter region is not a promising search target.

Deliverable: applicability/constraint/reach matrix and a continue-or-redirect decision.
Gate: an allowed, theoretically valid region that this experiment can test.
If none exists, propose a better measurement rather than further fitting noise.

### 8. Measure Detection Power And False Alarms

Freeze a finite set of analysis choices and numerical acceptance tolerances in
a new, separately versioned amendment before calibration/evaluation. Begin with
a 32-realization throughput/recovery pilot only after cost is known. Scale the
null and injection ensembles to the desired precision of coverage, false-alarm
and detection-power estimates, not an arbitrary headline sample count.

Include nuisance refitting, selection, admissible start times, detector changes,
ordinary GR signals and plausible instrument/plasma alternatives as applicable.
Use disjoint calibration and evaluation realizations; disclose analyst-known
injections. Do not call them blind without independent custody of the answers.

Deliverable: empirical recovery/coverage curves, minimum detectable effect and
search-wide error estimates. Gate: a frozen, calibrated decision rule with
supported uncertainty. Neither a posterior amplitude interval nor 1,000 null
draws automatically establishes a five-sigma discovery.

### 9. Test Predictions On Reserved Observations

Freeze candidate parameters, shared population parameters and permissible
nuisance refitting before examining validation residuals. Retain the existing
protocol's metadata-only selection rules: two eligible post-2015-02-04 Mercury
arcs and/or two locally uninspected confident BBH events ranked by published
network SNR, excluding GW250114. Follow each rule exactly and log exclusions.
Only acquire the branch justified by sensitivity and the remaining budget.

Predict another event/arc without assigning a new fundamental coupling to every
object. Combine evidence only through a justified model of its dependencies.
If population breadth in mass/spin would require different selection, propose
a prospective protocol amendment; do not swap holdouts after seeing results.

Deliverable: predictive survival/rejection report and independent implementation check.
Gate: gains survive held-out observations, nuisance/systematic checks and the
declared search-wide error control. Seek external expert scrutiny before any
public discovery claim, with separate authorization for outreach.

### 10. Decide What The Result Says About The Final Goal

Archive the complete path from raw measurement to conclusion: hashes, versions,
commands, equations, priors, seeds, rejected ideas, timing failures and dependence
maps. Report separately: replication, measurement improvement, sensitivity or
exclusion limit, unresolved anomaly, and independently supported deviation.

For a proposed quantum-gravity connection, add a specific test: what prediction
requires the quantum structure rather than a classical alternative? If existing
astronomical data cannot answer, recommend a focused review of suitable
quantum-matter/gravity experiments or another genuinely discriminating observable.
Do not claim that a classical black-hole consistency test has measured quantum
spacetime. No new laboratory programme is silently added to this approval.

Deliverable: verified local checkpoint and one ranked next-measurement recommendation.
Gate: the conclusion is reproducible and its theoretical reach is not overstated.

## Parallel Order And Limits

Begin step 1, then run GW steps 2-3, Mercury step 4 and analytical/theory work
for steps 6-7 concurrently. Step 5 depends on the GW baseline; expensive
alternative fitting and step 8 require the relevant measurement/theory gates.
Step 9 requires the calibrated decision rule. Keep archival notes current
throughout rather than postponing them to step 10.

| Ready numerical work | Initial CPU ceiling |
| --- | ---: |
| GW likelihood, chains and recovery | 16 |
| Mercury reduction and sensitivities | 8 |
| Theory prediction and reach calculations | 4 |
| Independent verification | 4 |

Elastic total: 32 active logical CPUs. An isolated ready batch may use the full
pool. Inner numerical threads default to one; any measured exception must stay
within the same total. No claim that reading papers or serial work uses 32 CPUs.

Proposed engineering timeboxes: two focused four-hour blocks for each unresolved
input/calibration issue, then a documented continue/redirect decision. Initial
profiling jobs get a 15-minute cap and save progress; production pilots get a
declared cap derived from measured throughput before launch. These are cost
controls, not promises of completion or grounds to declare scientific success.
Resume useful checkpointed work only with a concrete diagnostic reason, rather
than endlessly repeating the same failing setup.

Retain current limits: four HTTP transfers total, two per host, at least 100 GiB
free, no automatic deletion, no paid services or outreach. The 10 GiB acquisition
allowance is cumulative for the already approved cycle: 2,108,172,893 bulk bytes
are already spent, plus subset/metadata overhead. Reconcile the ledger before
new downloads; approximately 8 GiB remains, not a fresh 10 GiB. Last recorded
free capacity was about 136 GiB, not a new capacity check for this plan.

JWST periodicity searches stay deferred until an informative time series is
specified. Retain all current raw inputs. Do not add unrelated data streams
merely to occupy disk or CPU capacity.

## Immediate Approval Milestone

The first report should contain a benchmark input/likelihood comparison, a
profile of the chosen GW calculation, a Mercury geometry/reach decision, and
initial theory applicability cards. Those are bounded outputs, not a promise
to finish all ten steps in one run. No new observations were downloaded and no
inference jobs were launched while writing this proposed revision.

## Current Work To Learn From

Primary-source checks below were made on 2026-09-14, at abstract/release-summary
level. Equations, priors and code still require full review before implementation.
These are external results, not local reproductions.

- **Orthonormal modes, v2 dated 2026-08-28:** addresses correlations between
  nonorthogonal modes and supplies analysis code. It reports no significant
  Kerr deviation. Use as a candidate methodological cross-check, not a reason
  to inherit its significance under different priors.
  [Suzuki et al.](https://arxiv.org/abs/2605.03576v2).
- **Extended ParSpec, v2 dated 2026-07-16:** finds a prior-dominated scaling
  index even with its additional-event analysis. Our planning inference is to
  test identifiability and population reach before adding flexible coefficients.
  [Chen et al.](https://arxiv.org/abs/2606.22580v2).
- **Beyond-Teukolsky, submitted 2026-07-29:** connects perturbation-equation
  changes to spectra through a simplified inference. Its use of full-signal
  mass/spin information is a dependence to track, not independent evidence.
  [Volkel and Franchini](https://arxiv.org/abs/2607.26561v1).
- **Quantum gravity as an EFT:** separates calculable low-energy quantum
  effects from unknown high-energy contributions. It motivates a controlled
  bridge, not an assertion that our data can detect those effects or uniquely
  identify the high-energy theory.
  [Donoghue](https://arxiv.org/abs/gr-qc/9405057).
- **Specified dilaton example:** derives planetary motion and light-time
  predictions with explicit couplings and ephemeris constraints. It supplies
  a concrete weak-field starting point, not automatically a black-hole or
  uniquely string-theoretic prediction.
  [Bernus et al.](https://arxiv.org/abs/2301.01186).

The LLM contribution should be rapid source comparison, explicit competing
derivations, dimensional/symmetry checks, automated tests and persistent negative
results. Fluency or a large candidate count is not an independent verifier.
