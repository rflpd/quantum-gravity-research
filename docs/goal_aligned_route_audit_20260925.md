# Goal-Aligned Route Audit

## Decision

No inspected route currently qualifies for an empirical quantum-gravity
discovery campaign. This is a bounded assessment of our records, not a claim
that no suitable experiment or dataset exists anywhere. No discovery probability
is assigned and no successful outcome is guaranteed by more computing.

The heavy-field prerequisite was already investigated; its scope and closure
remain authoritative. The latest DDO154 campaign is closed. Do not interpret
this audit as permission to restart either.

| Route | Observable / inference | Missing discriminator or qualification | Action |
|---|---|---|---|
| Heavy-field curvature / coupled BH absorption | Corrected physical flux, not just action coefficients | Physical remainder/current/background qualification; hypothetical benchmark not observed source | Retain controls, no production grid |
| GW alpha-zero dispersion | Released phase-departure densities | Existing83-event comparison allows GR; a departure would still need theory attribution | Completed null screen; no exponent shopping |
| PTA spectra | Common-process spectral/spatial structure | Spatial nuisance dependence and corrected production-reference mismatch | No discovery promotion or repeated endpoint search |
| Quantum-WEP phase | Composition-dependent acceleration | Unqualified common-offset calibration and release-version linkage; quantum matter is not quantized gravity | Existing constant-eta fit route closed |
| Clock/cavity comparisons | Frequency/time-series responses | Noise/transfer/calibration qualification; no uniquely quantum-gravity signature established | Preserve training/holdout boundaries; no opportunistic scan |
| Shielded gravity entanglement | Two-probe quantum correlations | Matching independent nuisance-channel calibrations absent in inspected records | Experiment-design context only |
| Relational decoherence | Angular/energy-dependent damping | Stated scalar-model bound extremely small in tested regime; bath/clock mapping missing | No spinor substitution or data sweep |
| Entropic Dirac consistency | Covariance and conservative-limit compatibility | Local mathematical consistency result, not measured gravity violation | Keep narrow claim, no automatic repair |
| SPARC/DDO154 | Halo rotation-curve fits | Formula discrepancy separable from unqualified impact fits; no quantum parameter identified | Current refinement campaign closed |

Authoritative local anchors: `allfield_physical_scale_results_20260924.md`,
`bh_absorption_gate_results_20260924.md`, `gw_mdr_o4_comparison_results_20260924.md`,
`pta_spatial_sensitivity_results_20260925.md`,
`quantum_wep_publication_audit_20260925.md`, `cavity_noise_gate_20260925.md`,
`clock_training_noise_results_20260925.md`, `shield_calibration_gate_20260924.md`,
`relational_reservoir_gate_20260925.md`, `dirac_limit_compatibility_20260925.md`,
and `sparc_ddo154_ridge_results_20260925.md`.

## One New Verification Lead

[Plavala, PRD113085004](https://journals.aps.org/prd/abstract/10.1103/87dc-qt73)
studies indirect entanglement inference from single-system gravitational
evolution, conditional on additional assumptions. SectionIV separates a
symmetry/delocalization argument from a mass-product transfer assumption.
The quantitative argument uses coherence constraints and a semidefinite
optimization; its sensitivity example is not an acquired experimental likelihood.
The publisher records publication2April2026 and a typographical correction
11September2026. [arXiv2508.03052v4](https://arxiv.org/abs/2508.03052v4) is dated
19August2026; the two PDF byte streams are separately pinned, not assumed equal.

This is a reproducible-method lead, not our discovery or empirical proof of
quantized spacetime. The broader interpretation remains assumption-dependent;
[Di Biagio's accepted analysis](https://journals.aps.org/prd/accepted/10.1103/r8ry-sp35)
emphasizes the distinction between subsystem locality and spacetime locality.
Its v5 was already inspected in our earlier `unification_claim_results_20260921.md`;
the new journal listing must not be counted as a new independent calculation.

## Source Access And Static Findings

Successfully retained2116850bytes across eight payloads: commit metadata,
README, GPL-3.0license, two notebooks, a numeric state array, published PDF and
versioned preprint. Public URLs, UTC acquisition times, sizes and SHA256 values
are in `data/raw/gme-channel-sources-v1/receipts.json`. No access bypass/retries,
installation or author-code execution. Maximum acquisition allowance12MiB.

[Author repository](https://github.com/mplavala/GME-from-Schroedinger), pinned
commit `c2ef26de71e28838f26387174a57330fb90795a6`, dated16March2026:

- Both notebooks use PICOS and request MOSEK; Python metadata3.13.5 is not a
  dependency lock or proof of local solver availability.
- The inspected single-arm constraints are exact. No noisy coherence parameter
  appears in those constraint cells. Do not claim reproduction of the paper's
  quantitative noise curve by merely running these notebooks.
- The positive-map notebook generates fresh random states and saves them; it
  does not load the supplied state array. Unmodified execution would not guarantee
  use of the published random-state fixture and could overwrite it.
- The retained array loads with allow_pickle=False: shape(1000,4,4),complex128.
  Trace, Hermiticity, idempotence and positivity hold to about4.5e-16roundoff.
  These are generated quantum-state fixtures, not laboratory measurements.

Static notebook ASTs were parsed, not executed. Machine-readable inventory:
`data/derived/gme-channel-inventory-v1/inventory.json`. All eight acquisition
hashes reverified. Inventory script/source receipt hashes retained. No experimental
sensitivity, solver certificate or numerical theorem replication is claimed yet.

## Bounded Next Step

Verify the exact completely-positive baseline before installing or running a
solver: explicitly construct the unitary channel's Choi matrix, check the pinned
notebook's input/output index convention and all stated constraints, and compare
the final state's partial-transpose spectrum with independent two-qubit algebra.
Use only its fixed example. This is a reproduction control, not a new theorem.

Then identify exactly which coherence/phase inputs and assumptions must become
uncertainty intervals for an experimentally applicable certificate. Stop before
any empirical claim if matching calibrated measurements are unavailable. A future
extension must change a stated physical/measurement assumption with a falsifiable
consequence, not just repeat the known SDP or equate solver success with discovery.

All processes finished. No previous source/result was deleted or rewritten.
The overall research goal remains active and unresolved.
