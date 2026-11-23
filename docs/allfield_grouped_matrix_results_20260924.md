# Integrated curvature matrix completed

Date:2026-09-24. Numerical milestone, NOT a discovery or physical prediction.
All11,200 planned entries are now available: original3,500 scalar entries
plus7,700 grouped entries. The33x33 matrix is integrated over proper time
and angle for the retained curvature sector at the single benchmark r2,
eta.5,mu1000,chi_h1,e.3 in real Euclidean normalized quotient coordinates.
It is not the full radial, constrained, Lorentzian black-hole operator.

## Execution and provenance

Frozen runner/contract: scripts/allfield_grouped_matrix.py and
docs/allfield_grouped_matrix_contract_20260924.md. Dataset:
data/derived/allfield-grouped-matrix-v1/ (1,850,845bytes including final
checks.json, imported baseline, manifest,350 groups and three batch receipts).
Original scalar v1 dataset and all qualification sources remain unchanged.

Actual invocations, each terminal0:

| Groups before/after | New entries | Workers | Seconds |
| --- | ---: | ---: | ---: |
| 0/2 | 44 | 2 | 23.241576740 |
| 2/34 | 704 | 32 | 67.240234926 |
| 34/350 | 6952 | 32 | 723.815691616 |

Sessions60563,99325,26920 respectively. Native library threads set to1.
Actual32 spawn workers were observed running in the second invocation.
Frozen sources and committed group prefixes preserved across resumes.
Grouped evaluation used1,358 tensor projection calls versus29,876 for the
same entries evaluated separately (excluding seven additional scalar checks).
This exact call reduction is not a controlled full-grid wall-clock speedup
measurement. The table reports actual timings, not a projected runtime.

Seven prespecified largest-time scalar spot checks match exactly at stored
precision: three resolved nonzero references and four zero/unresolved
references. Do not present all seven as nonzero signal tests. Previous reuse
qualification supplies additional pair classes and six nonzero long-vector
scalar comparisons. The scalar and vector routes share kernel code.

## Original scientific gates

All64 complete node matrices pass three unreduced probe checks each:
192 checks, maximum relative discrepancy1.73696868985931e-54.
All six same-order integrated probe comparisons pass; maximum2.311e-50.
Coarse/fine orders12/20, internal u20,60-digit derivatives are unchanged.

| Diagnostic | Value |
| --- | ---: |
| Relative Frobenius difference | 3.115807610588594e-12 |
| Maximum entry difference / fine Frobenius norm | 2.679326799582532e-12 |
| Imaginary Frobenius fraction | 0 |

Frozen thresholds1e-6 for the first two,1e-30 imaginary,1e-25 probes pass.
These are finite-order diagnostics, not rigorous total error bounds.

## Smaller-block audit

Runner: scripts/allfield_matrix_blocks.py; receipt:
data/derived/allfield-matrix-blocks-v1/checks.json (43,123bytes).
Separate frozen contract applies block-relative and resolved-entry gates.

| Block | Relative Frobenius difference | Largest resolved-entry relative difference |
| --- | ---: | ---: |
| Metric | 4.022115828938717e-12 | 1.278156107497782e-10 |
| Mixed | 3.775737905615102e-12 | 1.620441943279492e-11 |
| Electromagnetic | 3.001370803545829e-12 | 4.972239051805371e-12 |

All pass1e-6 gates. Of175 structurally allowed unique entries,85 are
resolved under the predeclared1e-12-of-block-norm rule and90 unresolved.
All absolute differences are retained; maximum among unresolved entries
is2.269e-63. This does not prove their physical value is exactly zero and
does not justify empirical pruning. The386 forbidden unique pairs remain
zero solely under the existing structural argument's restricted scope.

## Integrity and tests

Read-only history runner: scripts/allfield_grouped_history.py; receipt:
data/derived/allfield-grouped-history-v1/checks.json (26,809bytes).
All three batch histories and350 committed group digests pass. No
unjournaled groups or leftover temporary files. The original scheduler has
a documented missing-file restart limitation; the separate history audit
must precede any future resume. See the next-gate plan for exact scope.
No missing committed file was observed or silently repaired.

42 focused tests pass in15.748s (session15828 terminal0), including all
original matrix/kernel-side audits, real final scientific decision replay,
synthetic resume/negative controls, small-block failure controls and lost
committed-file detection. Block audit session51414 terminal0. No project-wide
suite or independent full kernel implementation rerun. Final process query
found no running allfield jobs. No raw source data downloaded in this batch.

## Next decision

Proceed to the explicit sequence in
[next scientific gates](allfield_after_integration_plan_20260924.md):
qualify a versioned configurable-u evaluator and compute full fine-matrix
u20/32 refinement; then additional unreduced probes and matrix-level tail
checks. Test possible numerical panel-change derivative artifacts before
radial extension. Background correction, full action sectors, constraints,
retarded continuation, flux normalization, EFT uncertainty and an
observational discriminator remain open. Production physical prediction
remains NO-GO. Ultimate quantum-gravity research goal remains active.
