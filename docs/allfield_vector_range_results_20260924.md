# Long-vector qualification results

Receipt: data/derived/allfield-vector-range-v1/checks.json (26,979bytes).
Frozen runner: scripts/allfield_vector_range.py; contract:
docs/allfield_vector_range_contract_20260924.md. Completed in99.693416034s.
Original3,500-entry scalar checkpoint, journal and all pinned sources stayed
unchanged. No scientific source download; free disk approximately120GiB.

Two groups cover electric p0,r diagonal at angular0 and metric h0/value--
p0,r mixed at angular1. Each includes22 remaining proper-time nodes:
two coarse and twenty fine. All44 vector entries are retained and finite.
Six selected entries were freshly recalculated with the frozen scalar
evaluator: first remaining coarse, first fine and largest fine time for
each group. All six nonzero references match EXACTLY at55 stored digits.
Only these six, not all44, have fresh scalar equivalence comparisons.

Vector group times16.404906072s and29.963645731s, with3 and4 projection
calls respectively. Separate evaluation at all22 times would require66
and88 projection calls. Six scalar reference tasks sum53.316439892s.
These timings do not establish full-grid parallel speedup. The kernel,
quadrature, precision and derivative scheme are shared, so this is a reuse
qualification, not an independent physics implementation or error bound.

Verification:32 focused tests pass in6.678s across integrated matrix,
Laguerre, proper-time pilot, structural sparsity, angular Hessian,
rank-changing interchange, Wick phases, action units and both reuse pilots.
New tests check remaining-node coverage, malformed baseline rejection,
source hashes, finite values, exact reference selection and decision replay.
No full project suite or full matrix recalculation. Session82765 exited0;
test session25260 exited0. No research job launched afterward.

## Next bounded batch

1. Preserve all frozen v1 files. Create a separately versioned production
   runner/contract with the SAME12/20 orders, u20,60digits,175 pairs and
   64 nodes. Import the verified3,500 entries with their original lineage.
2. Group the7,700 remaining entries into350 pair/angle groups of22 times.
   Use up to32 process workers with native library threads1. Store group
   timings as group timings, not fictitious independent per-entry latency.
3. Validate writer lock, source hashes, atomic group/checkpoint persistence,
   exact task IDs, duplicate/truncation rejection and actual resume before
   increasing the batch. Do not silently repair damaged checkpoints.
4. Retain all original complete-node probes and final matrix norms/probes;
   qualify representative additional pair classes during production.
5. After completion, evaluate matrix-wide u convergence and tail uncertainty
   before physical operator assembly. Background correction, gravitational
   constraints, Lorentzian/retarded continuation, flux normalization, EFT
   remainder and an observational discriminator remain open.

No new physics, observable, or theory discovery established. Goal active.
