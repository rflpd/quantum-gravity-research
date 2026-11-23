# Nested first-gradient integration results

Date: 2026-09-24. Previous batch: progress on selected Q/Z proper-time
responses. This batch integrates the selected PD.deltaD response over both
worldline separation u and proper time t, controlling the two orders separately.

## Implementation and contract

Contract: `docs/allfield_nested_contract_20260924.md`.
Runner: `scripts/allfield_nested.py`.
Receipt: `data/derived/allfield-nested-v1/responses.json`.

The optimized scalar route projects D.deltaD+deltaD.D onto the existing
field-block basis once per task, retaining both gradient slots. It cancels
the exact t^3 prefactor analytically against the proper-time weight before
performing numerical integration. The projected response agrees with the
full-matrix P contraction at both pilot fields, t=.7, within1e-40 relative.
The preproduction pilot passed in11.391seconds.

Eight process workers, one native thread each,50-digit arithmetic. Actual
worker processes were observed using approximately one CPU each during the
run. t panels[0,.01,.1,1,5,20,60]; existing frequency-dependent u panels.
Compare(t,u) orders(16,24),(24,16),(24,24), separately for fields at scales
1e-6 and1. Tail60..90 uses(24,24). No recalibration of encoded tolerances.
The receipt retains panel contributions, source/contract hashes and checks.
The runner refuses overwrite. No source acquisition or large disk operation.

Both routes share Green functions and field decomposition, so the pilot is
a contraction/optimization check, not an independent derivation of the action.
The final integral includes exp(-t)/t^3 but not the common loop prefactor,
spacetime volume density or dimensionful conversion. The scalar perturbation
directions are unchanged from the extraction test, not observed physical modes.

## Results

All3 encoded decisions pass. Production wall time44.564seconds. Selected
integrals, with physical prefactors excluded:

| Field scale | Integrated PD.deltaD |
| --- | --- |
| 1e-6 | 0.6666666667027711111107443394 |
| 1 | 6.220589398489312011563643478 |

Largest relative t-order change8.774609837986045e-15; largest u-order
change9.911724948936823e-19; largest60..90 tail fraction8.756511644751286e-27.
The weak-field relative difference from2/3 is5.415666666611651e-11.
Imaginary fractions are below2.5e-54, consistent with numerical arithmetic
residuals and NOT evidence of absorption or particle creation. The finite-field
change belongs to the retained known action; it is not a new-physics anomaly.
The pilot rerun, nested receipt hash/decision replay, and previous Q/Z receipt
replay all passed together (3 methods,11.373seconds). No full-suite rerun.
No jobs remain.

## Reproduction and limits

Run (refuses overwrite):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_nested`.
Pilot and offline receipt test:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_nested -v`.
Receipt replay is not independent numerical reintegration. Finite-tail and
order comparisons are empirical diagnostics, not rigorous error or EFT bounds.

This completes only a selected P response, not every coefficient tensor or
the full covariant current. Next C_F/field derivatives and the covariant
derivatives of P,Q,Z must be obtained in the same raw operator basis. The
corrected background, complete mode Hessian, constraints, order reduction,
physical normalization and EFT/observable gates remain open. Production
remains NO-GO. No new-physics result. Source ledger4,375,978,153bytes unchanged.
