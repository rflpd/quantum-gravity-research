# Configurable internal-order qualification

Freeze before calculation. Original grouped u20 matrix remains immutable.
New evaluator differs from frozen vector_task only in an explicit positive
integer u_order parameter, strict input validation and returned order field.
Preserve60-digit derivative precision,55-digit saved values, projection
reuse, fixed benchmark/normalization, proper-time arguments parsed before
mp.diff, and existing kernel. No monkeypatching frozen scientific routines.

Preselect six pair classes at both angular nodes: h0/value diagonal,
p0/r diagonal, h0/value--p0/r mixed, h1/value--h1/tt high-low mixed,
h1/t diagonal and p0/rr diagonal. Use all20 fine Laguerre times per group.
Evaluate each of12 groups at u20 and u32:24 independent jobs,480 entries,
up to24 spawn workers, native threads1. This bounded batch completes all
in-flight jobs; it is not a hard wall-clock deadline. Save each result
atomically under an exclusive writer lock. Refuse reuse of an existing
manifest/output; preserve partial results after failures for investigation.

Qualify u20 against all240 saved entries at relative1e-40 for references
above1e-50, absolute1e-50 otherwise. Validate exact task coverage, finite
values and three/four projection calls for diagonal/mixed derivatives.
Separately diagnose u20/u32 differences on the same240 entries at relative
1e-6 for u32 values above1e-50, absolute1e-50 otherwise. Save both decisions;
an order-refinement failure does not imply an implementation equivalence
failure. This pilot does NOT certify all7,000 fine-matrix entries.

Verify completed baseline matrix, block and history receipts and their
hashes before work; replay final matrix decisions and history. Pin all
dependencies and original data files, then recheck after work. Output cap
8MiB; reserve100GiB. Keep failed results and strict provenance. Tests cover
order forwarding, derivative/projection counts, malformed inputs, altered
and missing values, all-fine design and saved decision replay. No new physics
or physical prediction inferred from passing numerical checks.
