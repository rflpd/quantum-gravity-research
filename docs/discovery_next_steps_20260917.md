# Next Five Steps: Test The Information Claim

Date: 2026-09-17. Status: **APPROVED AND COMPLETE FOR ALL FIVE BATCH STEPS**.
The user approved this plan. Read [the results and pivot decision](discovery_filter_results_20260917.md).
The capped pilot ran 198 histories with 48 passing controls; all 138 main
tests pass. No new physics or published-paper error was established. Stop
expanding the filter branch; the contrasting witness question is prepared,
not executed. The original ten-step discovery programme remains incomplete.
The plan below is preserved as the pre-execution contract.
The active forward proposal is now [Quantum-Mediation Calibration](quantum_mediation_calibration_plan_20260917.md),
not yet approved or executed.

## Objective

Keep the ultimate target: independently testable progress on gravitational
and quantum dynamics. The immediate question is narrower: **does repeated
causal filtering recover information from imperfect observations, or does
apparent improvement depend on missing-data assumptions?** This is a method
audit supporting future entropy/response-to-geometry inference, not a direct
test of quantum gravity or a search for a final theory in synthetic signals.

The [source audit](discovery_source_audit_20260917.md) already rules out generic
two-probe reconstruction, noise handling and Hilbert-transform projection
identities as novelty claims. We will spend one capped pilot resolving the
specific concern, then decide whether this line deserves further investment.

## Five Steps

### 1. Lock The Exact Algorithm And Assumptions

Recheck the cached source's update rule against our implementation contract.
List matched and unknown conventions: transform sign, simultaneous versus
sequential updates, frequency grid, integration, UV/contact-term subtractions,
out-of-window completion and any additional constraints. No claim to reproduce
the authors' figures follows from implementing only the documented map.

Preserve `config/discovery_causal_filter_pilot_v1.json` unchanged. Before
running, make a hash-linked execution specification resolving its open
implementation choices. Use cell-centred sampling inside each window with
an explicit piecewise-linear interpolant and endpoint extension. A truncated
principal-value integral can diverge at a nonzero endpoint: do not assign an
arbitrary finite endpoint value or silently drop an edge from scoring.
Record quadrature weights, zero-mode treatment and RNG conventions before
seeing results. Keep the scientific parameters, tolerances and budgets fixed.

Output: implementation contract and source-to-code mapping. Missing author
details remain limitations; they are not invented or filled in as facts.

### 2. Establish Independent Correctness Controls

Derive the full-line projection identity and test it using two different
formulations: analytic causal response pairs with principal-value quadrature,
and a separately constructed zero-mean periodic Fourier control. Explicitly
distinguish their boundary conditions. Check signs, parity and normalization.

Require a correct causal input to survive; an anti-causal control to be
removed in the ideal limit; and a causal contaminant to survive that same
projection. These are known mathematical controls, not candidate discoveries.
Tests using the same formula twice are not independent verification.

Output: focused tests plus derivation and residuals. If these fail, diagnose
software or assumptions before interpreting any finite-window result.

### 3. Run One Bounded Stress Test

Use the frozen rational-response baseline and prescribed controls: noiseless,
independent measurement noise, causal contamination and anti-causal
contamination. Compare the three frequency windows, three grid resolutions
and iterations 0, 1, 2, 10 and 50 already specified. Use the eight fixed seeds
for stochastic cases; do not repeat deterministic cases as independent data.

Compare zero completion with the exact-tail oracle. Label the latter clearly:
it supplies true information outside the measured band and is unavailable to
a real measurement. Do not pool the two into one performance score. Count
and save all planned cases, including failures and time-budget interruptions.

Output: reproducible configuration, per-case results, execution times and
small diagnostic plots. No new data acquisition or fitted physical model.

### 4. Challenge Every Apparent Improvement

Measure error against the known truth, not visual smoothness. Report central
and full-window errors, noise-free bias, iteration-1 versus iteration-50
changes, contaminant retention, grid refinement and tail sensitivity.
Use paired noise seeds when comparing algorithm variants, report all seeds,
and do not treat grid points or iterations as independent experiments.

Classify outcomes as supported noise reduction, tail-dependent improvement,
finite-window bias, numerical failure or unresolved. A smaller error with
oracle data does not prove recovery from measured data alone. A discrepancy
in our stated algorithm does not establish a mistake in an unreproduced
author implementation. Record conditions under which the method works as
carefully as conditions under which it fails.

Output: a compact error/bias report with equations, plots, limitations and
the strongest attempted counterargument to its conclusion.

### 5. Decide Whether To Continue, Pivot Or Stop

Repeat the targeted novelty comparison before promoting any result. Use the
local sources first; new retained source acquisition is outside this pilot's
zero-byte budget. If a needed paper is unavailable locally, list the specific
gap and propose a bounded follow-up instead of claiming exhaustive novelty.

- **Continue** only if a consequential, method-specific result survives the
  controls. Propose one downstream test of how it affects a reconstructed
  potential or a geometry discriminator; do not start that larger task here.
- **Pivot** if this yields only familiar projection facts or inconclusive
  implementation differences. Prepare the contrasting quantum-mediation
  question: what operational isolation measurement can bound false-positive
  entanglement? Do not replace it with another known diffusion demonstration.
- **Stop this branch** if neither a new limitation nor a useful supported
  regime beyond prior work is identified. Preserve the negative result.

Output: a written decision and one precise next question linked to the
gravity/quantum objective. Update `RESEARCH_STATE.md`, `AGENT_HANDOFF.md`, the
source/assumption ledger and a verified local checkpoint. Successful software
tests alone cannot justify continuing or claiming new physics.

## Cost And Approval Boundary

Proposed next execution batch: these five steps through the decision report,
not automatic execution of the continue/pivot branches. Budget inherited from
the existing pilot proposal: one worker, one numerical-library thread,
**300 seconds maximum aggregate numerical experiment time**, 1 GiB working
memory and 20 MB of generated output. Include numerical controls in that
experiment-time accounting. Report implementation and regression-test time
separately; five minutes is not a promise for total turnaround.

Keep the 100 GiB free-space reserve, no purchases, no outreach/publication,
no automatic deletion, no new downloads, no observations, no MCMC, no
metric/action fits and no holdout access. A future larger batch can benchmark
parallel layouts on the available 32 threads; this small pilot retains its
one-worker cap. Do not change budgets or tolerances after seeing outcomes.

At the time this plan was written, no configurations or science outputs were
changed. The later approved execution is recorded in the results linked above.
