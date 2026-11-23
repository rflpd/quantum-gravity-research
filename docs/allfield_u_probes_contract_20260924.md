# Refined and held-out unreduced probes

Freeze before computation. Use k0..5 from the original coupled.probe recipe,
with k3..5 held out from the previous integrated matrix's three probes.
These are additional directions, not independent physical implementations.
Use the original52-coordinate profiles directly, NOT quotient.lift or the
assembled matrix, and take the amplitude second derivative. Project the
kernel tensors once per derivative sample, then evaluate all20 fine times
at one angle. Preserve60-digit derivatives and55-digit stored values.

Evaluate k0..5, two angular nodes, u20/u32:24 jobs,480 scalar node values,
at most24 spawn workers with native threads1. Bounded fixed job count;
finish in-flight work, save each job atomically under exclusive writer lock.
Do not overwrite previous outputs or repair a partial run automatically.
Require successful configurable-u evaluator qualification and verify its
manifest/job hashes and decisions before use. Pin all dependencies/data and
recheck after execution. Cap8MiB and reserve100GiB.

At u20 compare every direct node probe with the completed matrix contraction
at that node to relative1e-25 when reference magnitude>1e-50 (otherwise
absolute1e-50). Require all240 comparisons, including120 held-out values.
Integrate with the original fine Laguerre weights (already exp(-t)) and
angular factors2*pi*(8/9,10/9), then compare each of six u20 integrals with
the saved fine matrix contraction at relative1e-25.

Compare all240 u20/u32 node values and six integrated probe pairs to1e-6
relative for resolved references, otherwise1e-50 absolute. Save u32 values
as future SAME-ORDER reference for the full refined matrix; do not require
that refined u32 values match u20 to1e-25. Keep equality/assembly and order
refinement decisions separate, and retain failures. No full-matrix u
certificate, rigorous error bound or new physics claim from this batch.
