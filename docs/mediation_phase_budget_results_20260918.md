# Nanodiamond Phase Budget: Results And Decision

Date: 2026-09-18. **All four approved audit tasks complete.**
Outcome: **NO MATCHED EMPIRICAL CALIBRATION REGION IDENTIFIED; NO NEW PHYSICS**.
No observational false-positive limit can be reported from this reading set.
Do not substitute a design forecast for a measured constraint.

Read the [frozen contract](mediation_phase_budget_contract_20260918.md) and
[machine-readable calibration/data ledger](../data/index/mediation_phase_calibration_v1.json).
This is a bounded audit of one apparatus family, not a literature-wide claim
that no applicable data exists. The prior transfer-bound branch remains closed.

## 1. Fixed Apparatus And Observable

Selected: the table-top, magnetically controlled two-nanodiamond design with
path/spin readout in [Di Pietra et al., 2410.19601v1](https://arxiv.org/abs/2410.19601v1).
Pages 4-6 specify the geometry and proposed observable
`S = <X_A Z_B + Z_A X_B>`; Eq. (5) gives its ideal maximally entangled target.
The stated masses, distances, temperature and pressure are design values,
not calibration samples. There is **no measured S** to analyze in this source.
Its path-to-spin readout alternatives require their own axis/error calibration.

[Vicentini et al., 2405.21029v3](https://arxiv.org/abs/2405.21029v3), revised
3 September 2026, is tracked as a later apparatus revision. Its pp. 8-10,
Eq. (19) and Fig. 8 discuss backgrounds and model-dependent reach. Do not
combine its parameters with the earlier readout paper as one measured setup.
The centre-of-mass ladder operators are not inter-diamond particle-transfer
operators. Neither the earlier Bell-fidelity ceiling nor a PPT-minimum value
is numerically interchangeable with this fixed S.

With ideal Pauli measurements, separable states satisfy `|S|<=1`; the quantum
maximum is 2. For a product state, the expression is `a_x b_z+a_z b_x`, bounded
by the lengths of the two Bloch-vector projections, each at most one. Convexity
extends the bound to separable mixtures. Entanglement exceeding that threshold
would not, by itself, identify its mediator.

## 2. Published Budgets And Their Limits

The sources below are pinned and locally retained. Locators refer to those
versions; findings are an assumption audit, not independent replication.

| Source | Equations/sections inspected | What can and cannot be used |
| --- | --- | --- |
| [van de Kamp et al., 2006.06931v2](https://arxiv.org/abs/2006.06931v2) | Effective phase and CP potential, Eqs. (3)-(5), pp. 2-3; conducting-plate assumptions, Sec. III; plate-noise discussion | Screening and plate-induced effects are established prior work. A perfectly conducting/reflecting plate is a model assumption, not measured attenuation. |
| [Schut et al., 2307.07536v2](https://arxiv.org/abs/2307.07536v2) | Eqs. (3)-(6), (8)-(16); Sec. IV uncertainty/imbalance budget, pp. 8-10; p. 6 footnote 7 | Time-integrated phase, image-dipole force and release/orientation errors already modeled. Parallel screened geometry differs from the selected collinear hold. Chosen tolerances and trial counts are requirements, not calibration data. |
| [Marshman et al., 2304.14638v1](https://arxiv.org/abs/2304.14638v1) | Eqs. (6)-(9), pp. 3-4 | Explicit CP/magnetic-dipole entangling phases and witness forecasts. This is prior art for electromagnetic entanglement, not evidence that the selected apparatus reaches those forecasts. |
| [Bose et al., 2509.01586v1](https://arxiv.org/abs/2509.01586v1) | Readiness C1-C5; Secs. 5.1-5.2, printed pp. 5-6 (PDF pp. 7-8), Eq. (1) | Neutrality leaves higher multipoles. Dipole estimates extrapolated from silica are not measured nanodiamond intervals. Nanodiamond characterization and screen tests are explicitly future work; no joint calibration region is supplied. |
| [Jin et al., 2309.05821v2](https://arxiv.org/abs/2309.05821v2) | Secs. II-III, PDF pp. 2-8; supplementary trap/charge characterization | Actual levitated-particle spin/rotation measurements, but a charged particle with an NV ensemble in an ion trap. This is not two neutral, single-NV probes or a four-path force calibration. |

Schut's paper supplies [author code](https://github.com/MartineSchut/QGEMShielding).
The repository landing page/README and file listing were checked, not the
implementation: `parallel_plate_configuration.py` is a reproduction lead,
not an empirical dataset. No clone or execution occurred, and no particular
repository commit has been approved for execution.

The earlier cached [Rizaldy et al., 2609.10697v1](https://arxiv.org/abs/2609.10697v1)
remains the current differential-decoherence reference: Appendix B (B8)-(B10)
establishes local-unitary invariance of the PPT spectrum. A fixed witness
can change under local phase rotations even though entanglement does not.
Do not turn invariance of an optimized entanglement criterion into immunity
of this experiment's fixed readout axes to phase error.

### Three Different Backgrounds

1. **Coherent two-probe coupling:** residual electrostatic multipoles,
   dispersion forces or magnetic couplings can create real entanglement.
   This is a competing mediator, not necessarily a statistical false alarm.
2. **Local phase and classical noise:** deterministic local phases rotate
   measurement axes; even correlated mixtures of local unitaries cannot
   entangle an initial product. They can nevertheless obscure a signal.
3. **Shared quantum environment or invalid measurement model:** a dynamical
   shield can be an additional channel; state preparation, readout cross-talk,
   loss and selection can spoil use of the ideal separability threshold.
   Neither effect is certified by a scalar dephasing rate alone.

A static ideal plate's local force must not automatically be counted as a
direct entangler. Conversely, switching the splitting gradient off does not
measure permanent electric multipoles or eliminate dispersion interactions.
No universal background is bounded merely by zero net charge or zero transfer.

## 3. What The Missing Calibration Prevents

For a diagonal, coherent interaction along known branches, define

```text
phi_ij = -(1/hbar) integral V_ij(t) dt
chi = phi_00 + phi_11 - phi_01 - phi_10
chi_ng = -(1/hbar) integral [V_ng,00 + V_ng,11 - V_ng,01 - V_ng,10] dt.
```

The combination chi removes additive local phases. Our sign convention can
differ from a source's, so compare complete states/observables, not unsigned
phase labels. Non-diagonal interactions and open dynamics need a broader model.

If no independent restriction on chi_ng is available, the nuisance class can
include the elementary controlled-phase state

```text
|psi(chi_ng)> = (|00> + |01> + |10> + exp(i chi_ng)|11>)/2
S = 1 - cos(chi_ng).
```

At chi_ng=pi it gives S=2 with no gravity and no inter-probe transfer, exactly
the ideal graph-state form of the readout paper's target after the stated
path/spin identification. This is a standard identifiability counterexample,
**not a calculation that the actual apparatus reaches pi**. Without measured
nuisance restrictions our general ideal-observable worst case remains 2,
so it supplies no nontrivial gravitational attribution. There is no observed
signal here to which even that comparison could be applied.

### Potential Ratios Are Not Phase Ratios

An additional analytic warning follows from the published power-law potentials.
For an ideal *unshielded*, collinear, equal-splitting hold with separations
`d,d,d-delta,d+delta`, constant time t and `delta<<d`:

```text
chi[V] = -(t/hbar) [2 V(d) - V(d-delta) - V(d+delta)]
       = (t delta^2/hbar) V''(d) + O(delta^4).

V_n(d) = -A_n d^(-n)
|chi_n/chi_gravity| -> [n(n+1)/2] |V_n/V_gravity|.
```

Thus the retarded sphere-sphere `d^-7` model has factor **28**, not one.
A 10% potential ratio at the central distance would approach a 2.8 phase
ratio in this specified small-splitting limit. This is elementary algebra,
not a novel discovery, a measured correction or an allegation that a paper's
full forecast is wrong. A closest-approach criterion is not the same as a
central-distance ratio. Finite splitting, parallel geometry, material response,
shielding and changing trajectories require the actual four-branch integral.
Do not transplant this factor into a shielded or different-geometry forecast.

### Required Record

The machine-readable ledger leaves unmeasured values **null**, not zero:

- Four trajectories, timings and their joint uncertainties, including splitting
  and recombination rather than only the hold.
- Same-particle charge/multipoles, orientation and stability; residual magnetic
  fields and material response appropriate to those particles and temperatures.
- If a shield is used, measured residual coupling, patch fields, mechanical
  response and noise under the same configuration.
- Phase-noise/cross-noise statistics, preparation and readout/selection
  calibration, and counts for both witness settings.

No joint coverage level, confidence interval or calibrated S bound has been
invented. A future inference must maximize the nuisance witness over an
independently established simultaneous calibration region, including readout
uncertainty, and compare it to an independently estimated signal interval.
Published nominal values or unrelated component error bars cannot replace
that region. Increasing Monte Carlo count cannot supply the missing evidence.

## Public Data Lead

The [Jin journal article](https://www.nature.com/articles/s41467-024-49175-3)
reports source data with the paper. Its public primary
[Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11176172/fullTextXML)
was read with an XML parser: title, DOI and supplementary entry MOESM4 agree;
the filename is `41467_2024_49175_MOESM4_ESM.zip`, labelled Source Data.
**Archive not downloaded, contents/schema/integrity not verified.** It is a
credible acquisition lead for that spin experiment, not verified usable data
for this phase bound. Journal browser requests timed out/redirected and PMC
returned a browser check; the official public XML provided the metadata check.

In particular, the pinned preprint reports intentionally charged particles
and an NV ensemble (main p. 3 and supplement). A neutral, single-NV two-probe
calibration cannot be inferred from it without additional measurements and a
validated transfer model. This applicability rejection is not a failure of
the component experiment. No data was digitized from figures or fitted.

## 4. Decision

**STOP apparatus-specific numerical inference for now.** All four audit tasks
are complete, but no nontrivial empirical bound or substantive new method was
established. Shielding, dipole suppression and phase/noise modeling are already
active published work. No new simulation was justified or launched.

Retain the data and author-code leads. Reopen this question only with matching
calibrations, or a separately defined question answerable by an available
measurement. Do not automatically download the spin archive, rerun shielding
simulations, or open another proposal-reading batch simply to keep busy.

For a subsequent empirical selection, the roadmap's refs. [120]-[121] identify
actual dipole-related experiments (Afek et al., PRA 104, 053512; Rider et al.,
PRL 117, 101101). These are **bibliographic leads only, not audited datasets**.
Before any acquisition, verify public data, uncertainty models and a specific
unanswered question. Silica measurements must not be passed off as nanodiamond
calibrations. No follow-up experiment or acquisition is approved by this report.

The long-term GR/quantum goal remains open. The concrete progress here is a
documented reason why this route cannot currently distinguish the cause of
entanglement, plus the exact missing measurements and public component lead.
It is not evidence that unification is nearer by a quantifiable amount.

## Reproducibility

Five new PDFs/receipts: `data/raw/physics-bridge-references/mediation-phase-budget-v1/`.
Acquisition ledger: `data/derived/mediation-phase-budget-v1/sources_20260918T083530982804Z.json`.
Offline recheck: `data/derived/mediation-phase-budget-v1/sources_20260918T083817838719Z.json`.
All five verified; three earlier apparatus PDFs were verified as dependencies.

Payloads **8,249,064 bytes**, receipts **1,878**, total **8,250,942 / 13,000,000**.
Cumulative counted acquisition **2,152,924,549 bytes**; this is not total disk
usage. Acquisition/verification took **8.854948 s**, serial. No failed PDF
transfer, partial resume or budget amendment. Web access limits are recorded
above. Metadata-only repository/XML reads were not retained as raw payloads.

Frozen manifest SHA256:
`6c84cda4ab5f58699a45d632d45b060964cb4770979b86282ea4d7e5112278f7`.
Frozen contract SHA256:
`2a8c271bd4a0b3ea48cb3aa688855d31a1328bd5a4f72da3776856c51fcf8d80`.
The ledger records PDF hashes, resolved URLs, timestamps and driver hash.
Existing parent protocol/register, source helpers and frozen calibration inputs
remain unchanged. Local hashes establish byte identity, not scientific truth.

Four new acquisition guard tests passed; **all 160 main tests pass** in 0.897 s.
Full main-suite results are recorded
in `data/verification/discovery_phase_budget_full_tests_20260918.log`.
No separate ringdown/native suite was rerun. No MCMC, holdout, observational
fit, paid work, outreach, deletion or numerical science scan occurred.

```bash
.venv/bin/python scripts/audit_mediation_phase_budget.py
.venv/bin/python -m unittest discover -s tests -v
```

The first command is offline verification. Add `--fetch-sources` only to
recover missing pinned PDFs within the frozen budget; mismatched cached
payloads are rejected. Checkpoint scope includes this branch and the small
calibration ledger. The latest `data/verification/research_checkpoint_*.tar.gz`
has a SHA256 sidecar and is only a local snapshot, not off-machine backup.
