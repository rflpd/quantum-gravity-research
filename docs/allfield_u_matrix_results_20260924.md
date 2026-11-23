# Full internal-order matrix refinement completed

Date:2026-09-24. All7,000 planned fine-matrix entries at u32 are complete.
This is a numerical validation milestone for the normalized Euclidean
retained-curvature benchmark at r2,eta.5,mu1000,chi_h1,e.3. It is NOT a
complete physical operator, observational prediction or discovery.

## Provenance and execution

Frozen runner/contract: scripts/allfield_u_matrix.py and
docs/allfield_u_matrix_contract_20260924.md. Dataset:
data/derived/allfield-u-matrix-v1/ (1,413,435bytes).350 immutable group files,
manifest, three batch records and final checks.json.12 pilot groups supply
240 entries with pinned original source path/hash/timing.326 new groups
supply6,520 entries. All original data and scientific dependencies unchanged.

| Groups before/after | Imported groups | Newly computed groups | Workers | Recorded seconds |
| --- | ---: | ---: | ---: | ---: |
| 0/14 | 12 | 2 | 2 | 29.230832541 |
| 14/46 | 0 | 32 | 32 | 84.800556844 |
| 46/350 | 0 | 304 | 32 | 923.710654804 |

Sessions55921,14885,7115 all terminal0. Native library threads1. Actual
32 spawn workers observed in the second invocation; some had finished
their tasks when sampled, so do not infer constant instantaneous occupancy.
Recorded times exclude the earlier source preflight/import stage and are
not controlled speed comparisons against separate scalar evaluation.
The final16 groups started at approximately863s, within the900s submission
budget, and were allowed to finish. The budget was not a hard kill deadline.

Before imports or scheduling, the runner checks prior closed-batch digests.
Tests confirm a lost committed file causes failure before a worker pool is
created; it is not silently reimported or recomputed. Valid unjournaled groups
from an interrupted batch are retained. Closed histories and all prefixes
replay correctly. No pending files or unjournaled groups at completion.

## Scientific gates

All40 fine node matrices pass all six SAME-u32 direct-probe checks:
240 comparisons, largest relative discrepancy6.38026602178081e-53.
All six integrated contractions agree with u32 direct integrals to within
1.95853391903358e-55 relative. These routes share kernel code but use
different original52-profile versus33-coordinate matrix constructions.

| u20/u32 integrated comparison | Value |
| --- | ---: |
| Relative Frobenius difference | 4.516694390621887e-36 |
| Maximum entry difference / u32 norm | 4.200059177562274e-36 |
| Imaginary Frobenius fraction | 0 |

| Block | Relative Frobenius difference | Maximum resolved-entry relative difference |
| --- | ---: | ---: |
| Metric | 3.785873062239323e-36 | 5.750839096024697e-35 |
| Mixed | 4.260318023540203e-36 | 3.167439628318024e-35 |
| Electromagnetic | 4.556754773006084e-36 | 7.794382628435842e-36 |

All frozen1e-6 refinement,1e-30 imaginary and1e-25 matching-order probe
thresholds pass.85 of175 allowed upper entries meet the predeclared
resolution criterion;90 remain unresolved. All absolute differences are
retained, including maximum1.096e-88 among unresolved entries. This is not
a proof that these entries are exactly zero. No empirical pruning occurred.

These differences compare two finite quadrature orders, not exact truth.
They do NOT bound infinite tails, omitted operators, higher loops, radial
extension or the physical response. Earlier12/20 proper-time convergence
at u20 and this u20/u32 refinement at fine order20 are separate diagnostics,
not a full quadrature error theorem.

## Verification

58 focused tests pass in37.272s, session41436 terminal0. They include all49
prior tests, five new full-refinement tests and four loop-hierarchy tests.
Coverage includes synthetic and actual resume, missing committed files,
import provenance, source changes, duplicates/nonfinite/truncated records,
exclusive locks, unjournaled recovery, incomplete assembly rejection,
negative scientific controls, final hashes and numerical decision replay.
No full project suite or independent complete physical-kernel rerun.
Final process query found no running allfield jobs. Approximately119GiB
free during execution. No new retained raw downloads or deletion.

## Next decision priority

The [loop hierarchy screen](allfield_loop_hierarchy_results_20260924.md)
adds a concrete reason to assess physical truncation and distinguishability
before another expensive numerical prerequisite grid. It is a known-physics
power-counting warning, not a calculated total-response error or a discovery.
Its source-version typo is preserved with an explicit metadata erratum;
the numbers are unchanged. Side output totals3,008bytes including erratum.

Next bounded task: distinguish a strict one-loop theoretical coefficient
from a measurable total-response target, and determine whether the fixed
model has a justified omitted-term budget and discriminating observable.
Account for higher-loop derivative-free contributions, unknown independent
UV coefficients and the hypothetical magnetic source. Do not silently alter
e,mu,charge or mass to obtain a favorable conclusion. If the control gate
cannot be established, retain the completed kernel benchmark and revisit
the documented candidate-selection gate without claiming new physics.

The earlier absorption production NO-GO remains. Tail/panel-change,
background shift, complete action sectors, constraints/order reduction,
retarded continuation, conserved flux and independent physical checks are
still unfinished; this decision gate does not declare them complete.
Ultimate quantum-gravity research goal remains active.
