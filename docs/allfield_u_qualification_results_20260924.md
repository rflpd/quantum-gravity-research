# Internal-order qualification and held-out probes

Date:2026-09-24. Both bounded batches completed successfully. These are
numerical checks of the retained curvature-sector benchmark, not new physics.
The original11,200-entry matrix remains unchanged; full fine-matrix u32
refinement is NOT yet complete.

## Configurable evaluator

Frozen runner/contract: scripts/allfield_u_pilot.py and
docs/allfield_u_pilot_contract_20260924.md. Dataset:
data/derived/allfield-u-pilot-v1/ (234,264bytes).
24 jobs/24 workers,58.607069719s; session50293 terminal0. Native threads1.
Six predeclared pair classes, both angles, all20 fine proper times, u20/u32:
480 evaluated entries. The240 u20 values match the old matrix EXACTLY at
55 stored digits.200 references are resolved and40 are zero/unresolved.
The largest resolved u20/u32 relative difference is8.03642598100472e-24;
maximum absolute difference1.35155165804892e-31. Equivalence and selected
refinement gates both pass. All input/source hashes remained unchanged.

The u32 outputs include12 complete pair/angle groups of20 values,240 in
total. A future versioned full-refinement runner may import them with their
original provenance, then compute the remaining326 groups/6,520 entries.
Do not recompute them merely to conceal their distinct source lineage.

## Direct unreduced checks

Frozen runner/contract: scripts/allfield_u_probes.py and
docs/allfield_u_probes_contract_20260924.md. Dataset:
data/derived/allfield-u-probes-v1/ (235,326bytes).
24 jobs/24 workers,71.596206273s; session24581 terminal0. Native threads1.
Directions k0..5, two angles,20 fine times at u20/u32:480 node values.
Directions k3..5 were held out from the prior matrix's three probe checks.
The original52 profiles are perturbed directly; no quotient lift or matrix
contraction is used to generate these new values. Kernel code is shared.

All240 u20 node comparisons with the saved matrix pass, including120
held-out comparisons. Every reference is resolved; largest relative error
7.61150223480082e-54. All six integrated u20 matrix comparisons pass,
maximum relative discrepancy8.94570811041412e-56.

| Direction | Normalized u32 integral, rounded |
| --- | ---: |
| k0 | -1.424377916123148e-6 |
| k1 | -2.563334983235196e-6 |
| k2 | -1.628098203513962e-6 |
| k3 | -2.805210810004536e-6 |
| k4 | -2.455167882790787e-6 |
| k5 | -9.015182937967395e-6 |

These are raw normalized Euclidean loop-action contractions, not fluxes,
absorption rates, black-hole detections or observable shifts. Full55-digit
numeric pairs and source hashes are in the receipts.

Maximum node-level u20/u32 relative change1.74051686227739e-19 occurs for
k4,node57 (angular1,t40.83305705672857...), where the Laguerre weight is
approximately1.155e-17. Maximum integrated relative change3.34738724029227e-36.
Do not infer a physical uncertainty or a full-matrix bound from these six
contractions. Their direction choices and common kernel can hide other
errors; proper-time/tail/radial/physical gates remain necessary.

In particular, node differences legitimately exceed1e-25 when u changes.
The future u32 matrix must reproduce the NEW u32 direct probes to the
same-order1e-25 threshold. Applying that equality threshold against old
u20 node probes would conflate implementation checking with quadrature
convergence. Keep both gate types explicit.

## Verification and next execution

49 focused tests pass in24.280s, session34384 terminal0, with no skips.
They cover order forwarding, exact task coverage, projection counts,
unreduced derivative routing, changed/missing/duplicate/nonfinite values,
separate equivalence/refinement negative controls, source hashes and saved
decision replay, plus the existing42 tests. No full project suite or
independent physical-kernel implementation rerun. Final process query
found no running allfield jobs. Approximately119GiB free; no raw source
downloads or deletions. New retained derived output totals469,590bytes.

NEXT: create a separately versioned, resumable full fine u32 matrix runner.
Use the frozen configurable evaluator and import the12 verified u32 groups.
Retain all350 pair/angle groups,20 times each (7,000 entries), no pruning.
Integrate historical-digest validation into every resume, not only an
optional external audit. First verify real bounded resume, then use32
single-native-thread workers with explicit group/time budgets. Preserve
failed results and imported/native provenance separately.

At completion compare u32 against u20 globally, by metric/mixed/EM block
and entrywise absolute difference; replay240 same-order direct node probes
and six integrated contractions using the new reference batch. Retain
the existing1e-6 refinement thresholds and1e-25 same-order checks. Do not
claim a rigorous bound. Continue the tail/panel-change/background/constraint/
continuation/flux/EFT/observational gates in the next scientific-gates plan.
Physical prediction remains NO-GO; ultimate research goal remains active.
