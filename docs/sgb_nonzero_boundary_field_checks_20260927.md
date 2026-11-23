# Nonzero Boundary And Field Checks

## Completed Batch

The prior fit/recovery batch was concrete progress but had not evaluated the
fields or horizon functionals. This batch completes the frozen48 field locations
and six boundary angles per resolution, retaining all12 fits and both numerical
precisions. The old diagnostic evaluator is reused only with explicitly routed
new recovered parameters and the new analytic target callback. Older results
and scripts remain unchanged.

Evaluation details were frozen in
`docs/sgb_nonzero_boundary_evaluation_protocol.json` before either diagnostic.

## Verification

- Field:144 level/location records, each containing four fits, agree at40
  digits between100/120-digit evaluations; all geometry gates pass.
- Boundary:18 level/angle records retain80-digit signed values/errors at both
  precisions. Cross-precision differences satisfy the preselected normalized
  1e-70 gate. Near-zero residuals are retained, not replaced with zeros.
- For each corrected field, the null functional and preservation of its OWN
  raw u=0 kappa/omega reference satisfy1e-70 at both precisions. This tests the
  correction structure, not agreement with prescribed target constants.
- All repeated field and boundary records match exactly.
- Boundary build70153/replay83054 and field build19557/replay43504 exit0.
- Descriptive comparison build/replay and dataset-routing checks pass.

The near-zero boundary gate handles numerical cancellation without demanding
matching significant digits of a value that should vanish. It is a precision
control, NOT a physical-accuracy threshold. The exact same rule was frozen
before either raw or corrected boundary result was inspected.

## Corrected Error Maxima

Each row represents both identical repetitions; all raw results also remain
in the artifacts. These are coordinate-dependent manufactured errors, not
observational quantities or invariant norms.

| Diagnostic | Low | Baseline | High |
| --- | ---: | ---: | ---: |
| Original18 field value |1.28744e-12|1.66817e-11|5.61696e-12|
| Original18 any jet |5.67587e-9|2.34855e-8|2.19121e-8|
| Original18 mixed-equation |7.49083e-10|2.44877e-9|1.09263e-9|
| Off-grid18 field value |1.28877e-12|1.66986e-11|5.62264e-12|
| Off-grid18 mixed-equation |4.59221e-10|1.54670e-9|5.20090e-10|
| Off-grid18 ingoing tensor |1.98157e-9|5.90238e-9|1.54926e-8|
| Horizon eps1e-11 mixed-equation |1.72667e-10|2.79571e-10|2.53068e-10|
| Horizon eps1e-11 ingoing tensor |2.03600e-9|6.08867e-9|1.59897e-8|

Correction reduces mixed-equation error at48/48 points in EACH resolution,
in both repetitions. However, corrected equation-error pointwise trends with
increasing resolution are mixed:

| Group | Low to baseline improved/equal/worse | Baseline to high |
| --- | --- | --- |
| Original18 |4/0/14|14/0/4|
| Off-grid18 |2/0/16|15/0/3|
| Horizon12 |0/0/12|8/0/4|

In particular the near-horizon ingoing maximum worsens across all three levels.
No best level or metric was selected. The target is low-degree in the unfitted
field layout, so increasing degree is not by itself a useful accuracy fix.

## Nonzero Constants Recovered

The intended native kappa functional is0.1 and omega is
-0.1725139706869459885985316708159247318268. They were NOT imposed on fitted
fields. Corrected maximum absolute errors over the six angles are:

| Functional | Low | Baseline | High |
| --- | ---: | ---: | ---: |
| kappa |4.03123e-14|8.17580e-13|3.13700e-13|
| omega |5.50988e-13|5.92844e-12|1.98677e-12|

At120-digit evaluation, corrected null maxima are approximately1.33e-121,
1.85e-121,7.23e-122. These reflect an algebraic cancellation enforced by the
correction, not120-digit physical accuracy. Kappa/omega angular ranges are zero
at the stored80-digit precision, not independent evidence of exact global
constancy. The actual offsets from their target values above remain nonzero.

c errors from the prior recovery remain -1.289e-12,-1.670e-11,+5.623e-12 for
the corrected fits. c is an implementation asymptotic parameter, not an
established electric or ADM charge. This target ties omega to c and does not
independently span every boundary degree of freedom.

## Interpretation And Next Decision

The existing correction handles this particular nonzero-constant test without
silently forcing its constants to zero. It substantially improves field
equation accuracy over the raw basis, while degree growth does not uniformly
help. This is useful limited numerical-method evidence, not general convergence,
complete boundary qualification or a physical-source prediction.

Close this manufactured-target batch. Before adding more synthetic targets or
degree sweeps, inspect the existing physical-source and constraint/Bianchi
checks and the recorded heavy-field branch closure. Identify one concrete
missing physical-use-case gate for the next bounded batch; do not replay a
closed approach without new evidence. Manufactured sources constructed from
known fields do not, by themselves, validate the physical source equations.

No new physics, observational discovery or GR/quantum bridge is established.
Reserved24 remain unused.

## Artifacts

`scripts/sgb_nonzero_boundary_diagnostics.py` writes
`data/derived/sgb-nonzero-boundary-diagnostics-v1/{field,boundary}/`.
`scripts/sgb_nonzero_boundary_comparison.py` routes the retained exact-decimal
comparison engine into `data/derived/sgb-nonzero-boundary-comparison-v1/`.
All signed point records, raw/corrected arms, precision records, regression
counts, provenance and routing receipts are retained. Comparison is a
post-result descriptive extraction, not a new acceptance rule.

Field/boundary/comparison report SHA256:

```text
1bbff6e497986d11ee26ce8683c8f91bd55c10111706de6b7830eeff364ef9a7
53d5bb476221f3b8964cde1b25294ba4b21bb2033d26b69ebdff80d1dc5c6f88
217efc83675f7704e90b7e5dbe1586ecb3f2a1ce85732641b45097a3347edf81
```

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_diagnostics.py --stage field --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_diagnostics.py --stage boundary --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_comparison.py --verify
```
