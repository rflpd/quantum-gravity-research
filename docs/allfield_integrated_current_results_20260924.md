# Integrated coupled-current numerical audit

Date: 2026-09-24. Previous batch: progress on an integrated explicit raw
F-direction response, not the complete current. This batch integrates the
assembled coupled covariant current itself in the verified curved sector.

## Construction and inputs

Frozen contract: `docs/allfield_integrated_current_contract_20260924.md`.
Runner: `scripts/allfield_integrated_current.py`.
Final receipt: `data/derived/allfield-integrated-current-v1/checks.json`.
Per-node checkpoint: `data/derived/allfield-integrated-current-v1/nodes.jsonl`.

Same one-coordinate metric/A profiles, x=.4,field scale1, and independent
metric h00 and gauge delta A_y perturbations. At every proper-time node,
reevaluate the covariant metric and electromagnetic potentials on both
positive/negative shifted primitives, preserving frame, connection, field
coefficients, ordered derivatives and spacetime volume. Antisymmetrize and
integrate

    I_omega = integral_0^infinity exp(-t)/t^3
                [delta_a Theta_metric_density(h)-delta_h Theta_EM_density(a)] dt.

This is the normalized correction-kernel current density. The physical loop
prefactor, dimensionful conversion, classical Einstein-Maxwell contribution
and physical channel normalization are NOT included. The chosen perturbations
are off-shell algebraic profiles, not modes of a corrected black-hole solution.

Before starting, verify recorded source/input hashes of the passing curved
bulk-current receipt. Its fixed-t result is a prerequisite, not proof of
the relation at every integration node. Nodes/weights are retained explicitly.
The imported t-panel helper is additionally checked against its earlier frozen
proper-time receipt in the offline test, as it is not in this runner's direct
source-hash list.

## Resource and convergence controls

276 independent proper-time nodes,32 single-native-thread worker processes.
Each finished node is flushed to the checkpoint; incomplete nodes are not
fabricated and a checkpoint alone is not treated as a finished result.
50-digit arithmetic, t panels[0,.01,.1,1,5,20,60]. Four settings:

| t Order | u Order | Outer Field Step | Inner Coefficient Step |
| --- | --- | --- | --- |
| 8 | 12 | .001 | 5e-5 |
| 12 | 12 | .001 | 5e-5 |
| 12 | 20 | .001 | 5e-5 |
| 12 | 20 | .0005 | 2.5e-5 |

Separate t/u comparisons and a COMBINED field/coefficient step refinement.
The combined check does not bound each error individually; preceding fixed-t
tests did vary them separately. Tail60..90 uses the last setting. Fixed
thresholds are in the hashed contract, with an ordered-Hessian omission control.
100GiB disk reserve,1MiB derived ceiling, no downloads/installs/deletion.

## Results

All276 nodes completed; all encoded checks pass.32-worker wall time466.558s.
The selected integrated covariant current density is

    I_omega = -0.03824351243395838363250833537945458415881

with no imaginary component at working precision. Recorded differences:

    t quadrature change = 3.406860235206060e-9
    u quadrature change = 3.810201463015160e-18
    combined variation-step change = 1.876840747816232e-9
    finite tail response = 6.721781771972865e-31
    ordered-Hessian omission difference = 0.003610834625537054.

Normalization max(1,|fine integral|) equals1, so these are absolute numerical
differences for the diagnostic fixture, not fractional accuracy relative to
the smaller current. The current's sign is not a claim of physical emitted
energy or positivity. The omitted-H difference detects the importance of a
known term; it is not a novel signal.

The offline test passed in0.047seconds:276 exact node specifications, complete
checkpoint/final-row equality, recorded source hashes, panel-helper provenance,
and decision replay. Final receipt148,893bytes plus checkpoint99,197bytes,
248,090bytes total, below the1MiB contract. No full repository-suite run or
independent numerical re-integration. No jobs remain.

Run (refuses overwrite/restart):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_current`.
Offline full-node/hash/decision replay:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_current -v`.

## Remaining scope

This is empirical integration of a restricted Euclidean current, not a
rigorous improper-integral interchange theorem, independent integrated
scalar-action comparison, Lorentzian continuation, or physical flux prediction.
Finite-tail checks do not bound all t>90, all tensor components, or omitted
physical operators. A passing numerical integral would therefore not certify
the original charged-hole absorption contrast or justify production reopening.

Next compare the integrated coupled current against an independent integrated
action construction with controlled differentiation, or establish a sufficient
uniform bound for the needed interchange on the stated domain. Do not replace
this with another unrelated scalar response. Physical background/modes,
constraints, order reduction, EFT remainder and qualified observable still
remain. Production stays NO-GO; no discovery or new scientific acquisition.
Source ledger4,375,978,153bytes unchanged; full objective active.
