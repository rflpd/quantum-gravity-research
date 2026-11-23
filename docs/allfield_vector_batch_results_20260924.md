# Shared-projection pilot results

Receipt: data/derived/allfield-vector-batch-v1/checks.json (20,380bytes).
Runner and frozen contract: scripts/allfield_vector_batch.py and
docs/allfield_vector_batch_contract_20260924.md.

Eight serial groups cover four pair classes, two angles and three times.
All24 stored numeric values exactly match the original scalar results:
21 resolved entries and three zero/unresolved entries. Reference is the
closed2,450-record,533,490byte prefix, not a moving checkpoint suffix.
Projection calls fall from84 to28; elapsed174.566857685s.
Historical scalar entry-duration sum523.381375100s is NOT a controlled
wall-clock speed comparison: those entries ran in parallel on a loaded host.
No full-grid speedup is established.

The optimization reuses only t-independent tensor projections within each
finite-difference sample. Time-dependent Green functions and u panels are
still recalculated at each time; quadrature and precision are unchanged.
An earlier timing-only probe observed projection5.976s versus kernels0.372s
and0.687s on a loaded host. This diagnostic motivates reuse but is neither
a derivative check nor a representative performance benchmark.

Three pilot tests cover componentwise derivatives/call counts, negative
controls, reference prefix/hash integrity and receipt decision replay.
Do not replace the frozen production evaluator in place. Qualify22-node
vectors and high fine times first, then version production changes separately.
This is computational evidence, not new physics or a validated observable.
