# Matter-Transfer Calibration: Results And Decision

Date: 2026-09-17. Status: **APPROVED BOUNDED BATCH COMPLETE, STEPS 1-5**.
Scientific classification after follow-up: **KNOWN-METHOD COROLLARY**.
No experimental observation, quantum-gravity detection or new-theory claim.

**Post-audit update:** the [approved prior-art/apparatus audit](mediation_prior_art_results_20260917.md)
is complete. Van Velsen (2005), Eq. (27), gives the exact general concurrence
expression underlying this ceiling. The final inequality is a corollary, not
demonstrated novelty. The restricted derivation and numerical checks stand.
**Stop expanding this branch as a discovery search.** The original results
and pre-audit decision below are retained as history; their proposed follow-up
has now been completed. All 156 main tests pass after the audit additions.

Read the [approved plan](quantum_mediation_calibration_plan_20260917.md) and
the [pre-run derivation and four-paper source audit](quantum_mediation_calibration_derivation_20260917.md).
The latter is hash-frozen and retains its pre-execution status wording; this
report supplies the subsequent results rather than rewriting that record.

## Main Result

For the declared closed quadratic four-mode, two-identical-boson model with
the known product input, fixed readout and exactly one particle per subsystem
after postselection, single-particle transfer probabilities can bound the
conditional Bell-state overlap **without determining all coherent phases**:

```text
F <= 1/2 + sqrt(l r (1-l)(1-r)) / ((1-l)(1-r)+lr).
```

Here l is the probability for the prepared A input mode to end in B, r is the
reverse probability for the prepared B input mode, and F is overlap with the
fixed Phi+ Bell state. F is not confidence in a theory. Successful probability
must be nonzero. The closed-model unitarity constraint is essential.

The bound is attained by explicit disjoint two-mode rotations for exact l,r
with success probability `p=(1-l)(1-r)+lr`. It is sharp for that **coarse
calibration record**, provided the required lower success floor does not
exceed p. It is not claimed to be the tightest bound for every full population
table, every measured success interval or imperfect state/readout calibration.

For simultaneous upper bounds `l<=L, r<=R`, each at most one half, the same
expression evaluated at L,R is conservative. Equal transfer upper limits give:

| Transfer upper limit in each direction | Maximum Bell overlap F |
| --- | ---: |
| 0.1% | 0.50100100 |
| 1% | 0.51009998 |
| 5% | 0.55248619 |
| 10% | 0.60975610 |
| 25% | 0.80000000 |
| 50% | 1.00000000 |

Concrete interpretation: if valid same-setting calibration capped each
direction at 1%, a reliably measured F above 0.51009998 would be incompatible
with **this specified matter-only model**, after other relevant uncertainties
were accounted for. No such measurement was made. The result does not exclude
other non-gravitational channels, identify gravity or prove a quantum mediator.

## What The Checks Established

269 predeclared quadratic histories completed:

- 237 rotation/phase cases, four local cases, eight general piecewise cases,
  eight low-transfer cases, six same-path interference cases and six
  rare-success cases.
- 268 have a defined conditional state. One balanced same-path interference
  case has zero successful amplitude and is explicitly unscored, not assigned
  a fictitious zero fidelity.
- Full ten-dimensional Fock evolution agrees with the independently constructed
  induced single-particle state within **3.34e-16** maximum amplitude error.
  Both use SciPy matrix exponentials; this is independent formulation, not
  independent researchers or software libraries.
- The largest numerical bound excess is **7.78e-16**, within the frozen
  2e-9 tolerance. Maximum conditional-state discrepancy is **5.17e-13**;
  the predeclared normalization-aware tolerance was not changed.
- The rarest scored success probability is **2.00000008e-9**. It was not
  discarded. No claim that all low-transfer experiments have rare successes
  follows: that control has strongly asymmetric directional transfers.
- 81 matched phase groups preserve the entire single-particle population
  table and success probability. At l=r=1/2, two phases give F=1 and
  F approximately 1.61e-32, both with p=1/2. They have the same entanglement
  amount; the changed quantity is the fixed witness's overlap.
- All six interval-envelope checks pass. These use simultaneous upper
  bounds, not unqualified central probability estimates.

The proof and saturating construction, not this finite sample, support the
general restricted statement. No global numerical optimization was used.

## Strongest Limitation Control

An exact two-body controlled-phase interaction, between local preparation and
readout operations, produces F=1 and p approximately 1 with zero single-particle
cross transfer. This is a deliberately **out-of-domain** control: the quartic
number-number term is not quadratic dynamics. It shows why the transfer bound
cannot be promoted to a bound on every possible matter interaction.

Hidden modes, particle loss, many-particle aggregates, correlated environments,
imperfect preparation/readout, channel drift and apparatus-specific forces
are not calibrated by this calculation. Neither the large-N Aziz-Howl model
nor its perturbative field/boundary calculations were replicated. The result
does not decide that entire published dispute.

## Measurement Requirements

Before a real comparison, establish the same matter channel during calibration
and witness runs; measure transfers for the actual prepared modes; retain the
success/rejection record; quantify preparation and readout uncertainty; and
justify the closed quadratic four-mode description. Switching a putative
gravity effect off may also change propagation and invalidate that calibration.

For a hypothetical observed lower-bound fidelity of 0.60 after justified
uncertainty allowances, the symmetric transfer upper limit would need to be
below **0.09175171** to exclude this class using the derived bound alone.
This algebraic requirement is not an achieved experimental sensitivity or a
forecast of a gravitational signal. No apparatus or calibration data has been
identified and validated for this purpose.

Population-only data can therefore support a useful ceiling while failing to
predict a fixed witness exactly. In the explicit two-branch ambiguity,
measuring the relevant relative coherence resolves the witness ambiguity.
No general minimal-tomography theorem is claimed.

## Novelty And Decision

The four cached primary papers already establish the exchange/postselection
mechanism and the importance of subsystem choice. The determinant and Schmidt
relations used in our proof are standard. We did not find the exact calibrated
ceiling in the inspected equations, but that does **not** establish novelty
across passive linear optics or identical-particle entanglement research.
Specific missing literature leads are recorded in the pre-run audit.

Decision: **REVISE THE NEXT TASK TO A FOCUSED NOVELTY AND MODEL-VALIDITY AUDIT;
NO FURTHER PARAMETER SCAN.** Preserve this derivation as a reproducible
conditional result. Proposed follow-up, not approved or executed:

1. Compare the exact inequality and its attainability assumptions against
   older passive-boson/postselection and success-probability tradeoff results.
   Any new source acquisition needs its own frozen bounded allocation.
2. Determine whether an actual proposed apparatus has calibration records
   that justify this model, or name the single most consequential missing
   assumption. Do not assume a realistic setup is four closed modes.
3. Continue only for a precise uncovered result with a measurement consequence;
   otherwise classify the bound as known reproduction and stop this branch.

This completes the five approved batch deliverables, including an honest
novelty/reach decision. It does not complete the original ten-step discovery
programme or demonstrate progress to a final theory in any quantifiable sense.

## Reproducibility And Resources

Science bundle:
`data/derived/discovery-mediation-v1/run_20260917T122005711005Z/`.
Independent verification bundle:
`data/derived/discovery-mediation-v1/run_20260917T122020277885Z/`.

The science bundle contains all 269 rows, integrated segment generators,
complex single-particle propagators (hence their full population tables), both
full-state constructions, controls, source/configuration hashes and code/
derivation snapshots. Seven manifested science files were independently
hash-checked; all case identities and generators match the frozen design.
805 probability/fidelity/concurrence scores were recomputed using Fock states,
density-matrix Bell overlap and Schmidt singular values. Maximum absolute
score discrepancy: **7.02167e-15**. This verification is not a second experiment.

Configuration SHA256:
`8983271056c0dc76bb87fd93c8d79e7af0ce50a7313f6902bf3246ab4abb487b`.
Pre-run derivation SHA256:
`0b07c3f513d75f5b3770c50da53427b6b75b821155b3e6b9a96c0b49cd7fbd10`.
Executed implementation SHA256:
`16b0162792d9d4d34ccccc913557bf1117716ea97673a1138b8ffa1df7440833`.

Science/control time **0.241670 s**; artifact verification **0.625965 s**;
aggregate **0.867635 s / 300 s**. One worker and one numerical-library thread,
peak RSS **67,633,152 bytes**, enforced 1 GiB address-space limit, total pilot
output **348,278 bytes / 20,000,000**. Both jobs finished. No failed execution
or tolerance/configuration change occurred. Do not spend unused time on a scan.

All **152 main-environment tests pass**, including 14 new tests. The focused
suite took 0.064 s and the full suite 0.953 s, reported separately from science
time. Derivation, implementation and review wall time is not included in those
runtime figures. Separate ringdown/native suites were not rerun.

No acquisitions, observations, MCMC, holdouts, physical fits, added fitted
families, deletion or paid services. Counted acquisition remains
**2,133,035,838 bytes**. Parent protocol and validation register are unchanged.
The existing filter branch remains stopped. Local checkpoint scope includes
this entire new small-output branch; a checkpoint is not an off-machine backup.

```bash
.venv/bin/python scripts/discovery_mediation_calibration.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/discovery_mediation_calibration.py --verify-run data/derived/discovery-mediation-v1/run_20260917T122005711005Z
```

The first command verifies frozen inputs without starting science. Artifact
verification consumes remaining aggregate numerical allocation. `--run` would
create another separately charged history; do not restart it automatically.
Logs: `data/verification/discovery_mediation_*20260917.log`.
