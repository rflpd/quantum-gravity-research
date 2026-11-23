# Published Results First: A Triangulation Plan

Date: 2026-09-15. Status: PROPOSED, NOT EXECUTED.

Companion: [the shapes on both sides of the bridge](physics_bridge_structural_map_20260915.md)
distinguishes spacetime, quantum-state and observational-constraint geometry.

## Intent

The user proposed reusing previous researchers' data, described creativity as
appearing in the neighbourhood of a solution, and suggested using known
shortcuts to triangulate a missing variable. Treat "quantum tunnelling of
ideas" as a metaphor for changing the problem formulation, not a physical
mechanism, quantum algorithm, or evidence of a discovery.

The proposed jump is from building every measurement ourselves to asking which
existing measurements can distinguish explicit competing explanations. We can
reuse verified work without treating its conclusions as independent evidence
for assumptions used to produce it. No single missing variable, guaranteed
shortcut, GR violation, or final theory has been established.

This note proposes the next decision before more sampler engineering. It does
not authorize new fits or acquisition, amend frozen configurations, reopen
failed gates, change holdout selection, or erase earlier results.

## What We Already Have

- Recent GW250114 fits already reuse published processed strain, time,
  autocovariance and antenna responses. Raw reduction is not their prerequisite.
- The official [LVK release](https://zenodo.org/records/17018009) supplies
  analysis results and data behind figures for the
  [spectroscopy paper](https://arxiv.org/abs/2509.08099).
- The local archive index lists a 1,467,652-byte agnostic result at the selected
  10M development start. Its posterior contents, diagnostics and suitability
  have NOT been audited in this planning turn. No redownload is needed to
  attempt this audit.
- Our local free-mode fits have not passed the required paired validation
  gates. Published results can support attributed, conditional exploration;
  they cannot be relabelled as our successful independent replication.

Archive: `data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz`.
Index: `data/index/gw250114_reference_subset_manifest.json`.
Indexed member:

```text
TGR_companion_S250114ax_results/gw250114_ringdown_results/results/agnostic/DS2/start0M_stop20M_step1M_T0.6s_ds4_PSDsrate4kHz_ell2n2_gorder/engine/1420878141.239302/result.nc
```

## Proposed Six Steps

1. **Audit one existing published result.** Fix scope to the indexed 10M
   development result before inspecting samples. Verify the archive against its
   recorded digest; extract only the selected regular member; record its hash,
   groups, dimensions, units, priors, mode labels, configuration and available
   convergence diagnostics. Missing diagnostics remain a limitation. Deliver a
   reuse decision, not a new physical claim.

2. **Reproduce one published summary.** Choose a figure or numerical summary
   matching that exact configuration, documenting the comparison and tolerance
   before calculating it. Preserve joint samples and correlations. A match
   verifies interpretation of a release, not independent raw-data reproduction.
   A mismatch stops downstream use until explained.

3. **Map what each measurement assumes and cannot resolve.** Make an assumption
   ledger for the agnostic result, Kerr-linked result, and candidate external
   constraints. Separate data, likelihood, posterior and conclusion. Identify
   whether mass, spin, mode assignment, noise or calibration can imitate each
   proposed physical effect. A GR-constrained result cannot independently test
   the GR relationships built into it.

4. **Translate hypotheses into distinguishable predictions.** Stay within the
   frozen two-family ceiling. For each family, specify its valid regime,
   measurable signature, nuisance parameters and theory uncertainty. Look for
   a relation among observables that cancels nuisance parameters, or another
   measurement that breaks a demonstrated degeneracy. Common notation is not
   enough to equate weak-field and strong-field couplings: require a derivation.

5. **Choose complementary evidence before more computation.** Rank candidate
   published measurements by their ability to separate those predictions, not
   file size or apparent anomaly. Keep shared data and systematics explicit;
   two analyses of GW250114 are not two independent events. Mercury and other
   constraints join a quantitative fit only with a justified common model and
   usable uncertainty information. Mercury's historical discrepancy is already
   explained by GR, not an unexplained target residual.

6. **Run a bounded feasibility test, then decide.** After separate scope approval,
   compare predicted separations with joint measurement and theory uncertainty,
   using null controls and synthetic signals to test identifiability. A result
   may be insufficient reach, an excluded parameter region, or a candidate
   requiring independent validation. Only the last outcome motivates targeted
   raw-data checks and new observations under the existing holdout rules.

## What Triangulation Means Mathematically

For an explicit candidate model, write observations as
`y_j = F_j(theta, eta_j) + noise_j`, where `theta` is the proposed shared physics
and `eta_j` contains experiment-specific nuisance parameters. Useful additional
measurements constrain directions in `theta` that remain ambiguous after
accounting for `eta_j`. Independent constraints with different degeneracies may
identify parameters; parallel degeneracies may leave them unresolved regardless
of sample count. Local sensitivity/rank calculations are screening tools, not
proof of global identifiability or model correctness.

Posterior samples are not a likelihood. Reweighting requires known priors,
compatible measures, adequate support and overlap diagnostics. Do not naively
reweight continuous free-mode samples onto an exact lower-dimensional theory
surface. Use a released likelihood, a validated generative likelihood, or
explicitly limited posterior-predictive comparisons as appropriate. Do not
multiply posteriors or treat shared observations as independent evidence.

## Success And Stop Rules

The immediate success criterion is a documented answer to: "Can this released
result answer a useful question without another custom fit?" A negative answer
must specify the missing product or diagnostic, not trigger automatic expansion.
An attractive hypothesis must survive physical consistency, identifiability,
noise/systematic controls and independent validation before a discovery claim.

The LLM contribution is rapid cross-paper assumption mapping, proposing
testable connections, and generating counterexamples and verification code.
Plausible analogies are hypotheses, not evidence. Searching many ideas also
creates selection bias; record rejected ideas and reserve validation evidence.

No new extraction, download, sampler run, theory fit or heldout inspection was
performed to write this plan. Existing resource limits and failure records stay
in force. Use parallelism only for independent, bounded work after scope is
fixed; 32 busy threads are not themselves scientific progress.

## Theory-First Companion Track

Added 2026-09-15 after the user asked about theoretical predictions of
antimatter, dark matter and other new physics. This remains a proposal and
literature note, not a newly approved model family or executed calculation.

### Three Different Predictive Situations

- **Antimatter:** Dirac's 1928 relativistic electron equation led to the
  prediction of an anti-electron with the same mass and opposite charge;
  Anderson discovered the positron in 1932. This combined quantum mechanics
  with SPECIAL relativity, not a completed quantum theory of gravity.
  [CERN account](https://home.cern/science/physics/antimatter/).
- **Dark matter:** the empirical problem is primarily inferred through gravity;
  specific particle identities are competing hypotheses, not uniquely fixed
  by those observations. Do not conflate dark matter with antimatter.
  [CERN overview](https://home.web.cern.ch/science/physics/dark-matter/).
  As a current-status check, the September 1, 2026 LZ announcement describes
  one intriguing candidate event, explicitly not a discovery. This is not a
  confirmed identity for dark matter and was not fitted here.
  [Experiment-host laboratory announcement](https://newscenter.lbl.gov/2026/09/01/lz-sees-surprising-result-in-search-for-dark-matter/).
- **Axions:** the QCD axion follows from a proposed solution to the strong CP
  problem and can also be a dark-matter candidate. That problem concerns an
  unexplained small symmetry-violating parameter, not a demonstrated logical
  contradiction in QCD. Generic axion-like particles need not solve it or
  supply the cosmological dark-matter abundance.
  [Research authors' CERN account](https://ep-news-wp.web.cern.ch/hunting-axion-particles-neutrino-detectors/).

### A Concrete Connection To Black Holes

Some light bosonic fields can grow around rotating black holes through
superradiance while extracting their angular momentum. Consequently, reliable
black-hole mass and spin measurements can constrain particular boson mass
ranges, subject to growth times, interactions and astrophysical environment.
This is established research, not an original project prediction.
[Chadha-Day, Axion superradiance, v2 March 13, 2026](https://arxiv.org/abs/2601.05055v2).

This connection motivates a feasibility review, not assuming our short
ringdown segments can detect such a field. Do not equate an arbitrary ALP
with the QCD axion, or transfer laboratory limits across different masses and
couplings without a specified model. Even detecting a new boson would not
alone establish its cosmic abundance or quantization of gravity.

### Proposed Working Method

1. State one precise unresolved problem and distinguish observational tension,
   unexplained parameter choice, and mathematical inconsistency.
2. Write the assumptions and equations of a minimal candidate, including its
   symmetries, degrees of freedom and domain of validity. Use known candidate
   theories as controls before claiming a novel derivation.
3. Check dimensions, conserved quantities, stability and recovery of tested
   limits. These checks are necessary screens, not proof that nature chose it.
4. Derive a quantitative observable before inspecting the evidence chosen to
   test it. Specify parameter dependence and uncertainty, not only a plausible
   narrative or a flexible correction to a fitted curve.
5. Derive a second consequence using the SAME parameters wherever the model
   permits it. Assess whether existing published measurements can distinguish
   the candidate from ordinary physics and systematic errors.
6. Record contradictions and exclusions as results. Only proceed to a bounded
   data test after identifiability, source-product and scope checks pass.

The theory and data tracks meet at explicit predictions. Theory can prioritize
measurements; measurement uncertainty determines which theoretical differences
are accessible. Neither mathematical elegance nor a model that fits one
dataset guarantees a final theory. The existing two-family fitting ceiling,
validation requirements and holdout rules remain unchanged by this discussion.

### Mass And Charge Clarification

The user's follow-up asks whether its "weight and charge" are known. Distinguish
mass from weight, which depends on the gravitational environment, and identify
which particle is meant. The proposed axion has zero electric charge, but its
mass has not been measured and its existence is not confirmed. Axion searches
scan masses and interaction strengths, not a single established particle mass.
[Neutrality: CERN OSQAR](https://home.web.cern.ch/science/experiments/osqar/);
[mass searches: CERN CAST-CAPP](https://home.cern/cast-capp-inches-closer-axion-dark-matter/).
OSQAR's illustrative mass should not be presented as a measurement or universal
axion prediction. Dark matter's gravitational effects do not establish the mass
or charge of an individual constituent. For the established positron, the mass
matches the electron and the electric charge is opposite, as described in the
CERN antimatter source above. Antimatter is a category, not one particle with
one mass and charge.
