# Full fine-matrix internal-order refinement

Freeze before execution. Same benchmark,175 allowed upper pairs, two angles,
20 fine proper times,60-digit differentiation,55-digit stored values. Use
the qualified configurable evaluator at u32 only:7,000 entries,350 groups.
Import12 verified pilot groups (240 entries) with original source path,
digest and group timing; compute326 remaining groups, without pruning.
Never modify any prior dataset or confuse group latency with entry latency.

Use immutable, atomically published group files, a pinned manifest and an
exclusive writer lock. Before importing or selecting pending work, validate
every group and all previously closed batch digests. Reject missing/changed
historically committed files, malformed records, duplicate IDs, nonfinite
values, wrong coverage/order/origin and changed sources. Existing valid
unjournaled files survive an interrupted batch; retain .pending files as
uncommitted evidence. An unrecorded file lost before any batch journal exists
cannot be inferred from the remaining state; do not claim otherwise.

Defaults64 new groups/600seconds, up to32 spawn workers, native threads1.
Check time budget between chunks of at most32, finish in-flight work. Store
imported/computed IDs separately in each batch, and validate all source
hashes again at end. Output cap32MiB; free reserve100GiB. Preserve failures.
First demonstrate actual two-invocation resume before scaling up.

For each completed fine node matrix, compare all six contractions to the
NEW u32 unreduced probes:relative1e-25 if reference magnitude>1e-50,
otherwise absolute1e-50. Require all240 checks at completion. Integrate
ONLY the40 fine nodes with original positive Laguerre/angular weights.
No complete integral for incomplete coverage; require exact7,000 IDs.

Compare integrated u32 against prior fine u20: Frobenius and maximum-entry
differences normalized by u32 Frobenius norm<1e-6; imaginary fraction<1e-30.
Use frozen block diagnostics: each metric/mixed/EM relative block difference
and resolved-entry relative difference<1e-6. Retain all175 absolute entry
differences and unresolved classifications. Require all six integrated
contractions to match same-order u32 direct integrals to1e-25. Preserve the
fine matrix and all diagnostics even on failure; do not tighten or relax
thresholds after seeing results. Finite-order diagnostics, not rigorous
error bounds or physical predictions. All tail/radial/physical gates remain.
