# Discovery Batch 1: Decision And Experiment Contract

Date: 2026-09-17. **COMPLETE FOR APPROVED STEPS 1-3 ONLY.**
The [ten-step discovery plan](quantum_gravity_discovery_plan_20260917.md)
remains the parent programme. This batch selects a bounded question and freezes
a proposal; it does not execute steps 4-10 or establish a new physics result.

Later approved follow-up: [the filter pilot is complete](discovery_filter_results_20260917.md).
Its decision supersedes the next-action recommendations below, which record
the earlier selection batch. The original frozen proposal remains unchanged.

## Discovery Contract

Long-term objective: a consistent and independently testable account of
gravitational and quantum dynamics. Immediate objective: distinguish
information actually present in an observable from information imported by a
reconstruction procedure. A useful negative result must identify a specific
limitation, not merely report another failed optimizer or familiar theorem.

Allowed evidence this batch: twelve versioned primary PDFs, targeted
derivations and objections, existing local controls, and clearly labelled
algebra for designing the next test. No astronomical acquisitions, observational
fits, MCMC, new fitted theory family, laboratory inference or holdout access.

Success means two explicit problem cards, a source-level novelty comparison,
a reasoned priority decision and a test specification with failure controls.
Success does **not** mean new physics, complete literature coverage, proof
that a published paper is wrong, or a guaranteed path to unification.

Latest user direction: do not adopt the user's intuitions as theory premises.
Use creative questioning plus derivation and falsification. Entanglement
remains a necessary subject; literal strings and recycling universes do not
become requirements. [Discussion record](entanglement_hypotheses_20260917.md).

## Problem Card A: Information Versus Causal Filtering

**Status: PROPOSED; novelty UNRESOLVED. Selected for one minimal pilot.**

Original target: recover two metric functions by supplementing entropy with
another quantum observable and handle imperfect information. Broad novelty
claim **REJECTED_AS_ALREADY_COVERED**. The
[twelve-paper matrix](discovery_source_audit_20260917.md) records the precedents.

Narrow question: **For the simultaneous real/imaginary causal-averaging map
used in a recent holographic reconstruction proposal, what do repeated
iterations do to information inside a finite frequency window, and which
improvements depend on supplied out-of-window data?** The immediate experiment
tests that map, not the full inverse-scattering/metric solver.

Nearest specific source: [Fan and Yang, 2511.12886v2](https://arxiv.org/abs/2511.12886v2),
sec. 4. It describes averaging measured response components with their
Kramers-Kronig partners, repeated filtering, and high-frequency completion
using an assumed AdS asymptote. Those ingredients are prior work. We will not
claim to reproduce the authors' figures without their numerical conventions.

### Equation-Level Discriminator

Define the full-line Hilbert transform in the convention

```text
(H f)(w) = (1/pi) PV integral_R f(u)/(u-w) du.
x = (R,I),  R = H I,  I = -H R.
P x = ( (R+H I)/2, (I-H R)/2 ).
```

For real square-integrable functions with the requisite full-line dispersion
conditions, `H^2=-Id`. Growing response functions need appropriate subtractions
and contact-term bookkeeping first; analyticity alone does not authorize
an unsubtracted integral. The toy test uses decaying functions to avoid
assuming those missing UV data.

The following is our elementary algebra for the **proposal**, a consequence
of standard Hilbert-transform identities, not a novel theorem:

```text
P^2-P = -(1/4) diag(Id+H^2, Id+H^2) = 0.
P(x_signal + delta_x_causal) = x_signal + delta_x_causal.
```

Thus repeating this *exact same linear full-line map* cannot keep removing
noise after the first pass, and a causal contaminant survives. It can remove
an anti-causal component in the first pass. This is not a statement that
causality-based inference is useless or that all iterative KK methods fail.
Extra constraints, weights or nonlinear steps define different algorithms.

For a truncated transform `H_W`, generally `H_W^2 != -Id`. Iteration can then
change the result further. The test must distinguish information recovery
from suppression caused by truncation, discretization or repeated reimposition
of a tail prior. A smoother curve alone does not settle this distinction.

**Candidate new contribution, not established:** a method-specific validated
error/bias envelope showing exactly which reconstruction claims are supported
by the stated measurements and which require additional information. A pilot
that only verifies `P^2=P` is **KNOWN_REPRODUCTION**, not that contribution.

**Falsification/repair:** if the implemented published algorithm contains
additional constraints, the simple `P` model is not an exact replication.
If finite-window gains survive truthful error accounting across tail and
resolution controls, record the supported regime. If no consequential
method-specific limitation remains, stop this branch rather than enlarge
the scan. No accusation of a published error is justified at present.

**Entanglement connection:** the causal response is a possible independent
probe in an entropy-to-geometry reconstruction. It is not entanglement entropy
itself. Understanding its information content is necessary before claiming
that an entropy/response pair determines geometry, much less dynamics.
No AdS-to-Mercury or AdS-to-astronomical-black-hole dictionary is asserted.

## Problem Card B: Operational Gravity-Entanglement Witness

**Status: UNRESOLVED; retained as the contrasting alternative, not run.**

Question: under a specified finite-time, fixed-subsystem experimental model,
what measured isolation control bounds an entanglement witness's false
positive contribution from quantum-matter cross-talk and postselection?

Inputs must define subsystem algebras/modes, an initially separable state,
the full CPTP evolution, accessible local measurements, and any selected
outcome's success probability. Use, for example,

```text
rho_out = E(rho_A tensor rho_B)
rho_success = M_success(rho_out) / p_success
p_success = tr[M_success(rho_out)]
witness = tr(W rho_success),  tr(W sigma_separable) >= 0.
```

Nearest results: B1-B4 in the source matrix. Product-unitary controls,
diffusion-generated mode entanglement, the partition distinction, species
labels and barriers are **KNOWN**. Neither agreement with one title nor a
truncated perturbation series proves gravitational mediation.

Potential discriminator: compare an endpoint leakage measurement with an
actual channel-distance or interaction bound. A small population outside a
protected sector at the final time is not automatically a bound on quantum
communication throughout the evolution. The possibility of coherent
excursions returning to that sector must be addressed. This is a proposed
control problem, not a new counterexample established in this batch.

If `||E-E_sep||_diamond <= epsilon` is independently justified and
`||W||_infinity <= 1`, the unconditioned witness shift is at most `epsilon`
using the unhalved norm convention. This is a standard continuity bound;
postselection requires a success-probability-dependent bound and a separable
reference branch. Endpoint leakage cannot silently substitute for `epsilon`.

Potential novelty lies in a defensible **measurable** bound in a particular
apparatus/channel class, not the norm inequality. No apparatus or calibration
data is available in this project. A broad coherent-mediator example would
be another known control, not automatically gravity research.

## Selection Decision

| Criterion | Narrow A | Narrow B |
| --- | --- | --- |
| Exact first calculation | Explicit published linear map and full-line limit | Requires fixing subsystem, leakage and instrument models |
| Prior-art pressure | High; algebra and generic ill-posedness already known | High; the most obvious controls already published |
| Independent checking | Analytic identity plus separate quadrature/discrete formulations | Exact channel evolution possible, but operational mapping unresolved |
| Cost and limiting input | Small synthetic pilot; missing author discretization must be disclosed | Small toys possible, but useful calibration assumptions are the bottleneck |
| Link to final objective | Tests whether geometry reconstruction learns from data | More direct quantum-gravity witness, but no unique UV theory selection |

**Select A for one capped pilot, retain B, reject both broad novelty claims.**
This is a tractability/information-gain decision, not a numerical probability
of finding a final theory. A is selected because it has a sharp discriminator
and a clear stopping point, not because string/recycling intuition favors it.

The strategy has changed: do not implement another generic two-probe inversion
or a new lattice-diffusion example. Resolve the identified information-control
question first. After the next pilot, require a written continue/pivot/stop
decision; two batches without a consequential new result cannot trigger an
automatic expansion.

## Frozen Next-Pilot Proposal

[Configuration](../config/discovery_causal_filter_pilot_v1.json): **PROPOSAL_ONLY,
NOT_EXECUTED**. No pilot implementation or numerical results are claimed.

One baseline, one changed assumption: replace ideal complete spectral access
with a finite measured window. Noise controls stay fixed. Compare zero tail
completion with an explicitly labelled exact-tail **oracle**, which is a
diagnostic unavailable to an actual experiment, not evidence of performance
from measured data alone.

Use dimensionless stable rational response functions with poles strictly in
the lower half-plane, and independent even-real/odd-imaginary measurement
noise. Include causal and anti-causal contaminant controls. Never identify
these rational functions with a CFT scalar correlator without a dictionary.

Quantities: weighted in-window error to the known truth, noise-free bias,
change after iterations 1/2/10/50, causal-contaminant retention, full-line
idempotence and the finite-window projection defect. Report both central and
edge windows; do not improve scores by discarding inconvenient endpoints.
Use grid refinement and independent quadrature checks. Periodic FFT controls
require removal/explicit treatment of the zero mode and are not silently
equivalent to the full-line transform.

Cost: zero new source/observation bytes; one worker, one inner numerical
thread, at most 300 seconds of science execution and 1 GiB working memory,
20 MB output ceiling, free-space reserve unchanged. Representative small
matrix jobs do not benefit from forcing all 32 threads into use. No MCMC,
metric/action fit, new theory family or author outreach. Code inspection and
implementation time must be reported separately from numerical wall time.

Acceptance distinguishes correct software from evidence: the analytic controls
must pass; residuals must refine; any filtered-error gain must be evaluated
against zero-noise bias and tail dependence. An algorithm failing controls
is not evidence against physics. A successful pilot does not by itself
qualify as `CANDIDATE_NEW_RESULT`.

## Execution Record

Twelve sources acquired and offline-rechecked, with 18,038,023 retained bytes
including receipts. Cumulative counted acquisition: 2,133,035,838 bytes.
Serial HTTP; no science experiment executed. Source acquisition's v1 size
guard and bounded v2 reservation amendment are documented in the source ledger.

The acquisition wrapper reuses the existing PDF/receipt/budget helper. Its
focused tests cover scope, dependency hashes, paths/versions, count, budgets,
receipts and unexpected cache members.

Parent protocol and validation register remain unchanged. Prior geometry,
Mercury, ringdown and JWST outputs are preserved. The next action is the
specified filter pilot, not an automatic sampler or observation restart.

## Verification And Restart

All **124 main-environment tests pass**, including six new acquisition tests;
test-run time 0.881 seconds. These are software/regression controls, not a new
science experiment. Separate ringdown/native suites were not rerun.

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/audit_discovery_sources.py
.venv/bin/python scripts/checkpoint_research.py
```

Logs: `data/verification/discovery_tests_20260917.log` and
`data/verification/discovery_sources_20260917.log`. Parent protocol SHA256:
`ad3b5b3b23b043369e072920ee943b2cc84a2bda12965df975f77fadac0dfc8e`.
Validation-register SHA256:
`cee397ec29c77138b0ae8bc1dcb6709e64fac9bc362fcc217d367dad7c669655`.
Frozen pilot-proposal SHA256:
`b9da7c69c9a54bcff010ddb3ffbf854dd3b15f0d174139e697dfc7de749b566c`.
Manifest-v2 SHA256:
`c9e7fe5a9ed5f5102804bde541b1bc4ac27126dca4df1548a69a4b3081746e65`.

Before checkpoint creation, `df` reported 143,110,860,800 available bytes,
above the 107,374,182,400-byte reserve. The checkpoint scope now includes
the twelve-paper cache, receipts, manifests, proposal, tests, logs and notes.
The timestamped archive and SHA256 sidecar live in `data/verification/`;
the checkpoint script verifies every included member. This is a local
snapshot only, not publication or an off-machine backup.
