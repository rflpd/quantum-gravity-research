# Shared-projection vector differentiation pilot

Motivation: a timing-only electric diagonal sample at669-bit working
precision took0.095s to prepare a jet,5.976s to project its tensors and
0.372/0.687s for kernel evaluation at t=.115722.../66.5244... . These are
loaded-machine observations, not a validated derivative speedup.

Use the unchanged primitive, tensor-projection, Green functions and
renormalized kernel; compute projections once per finite-difference sample
and return a vector of proper-time values to mp.diff. Preserve60-digit
outer arithmetic,u20,theta/t rounded at outer precision and the original
scalar operation order, including sqrtg placement and t^-3.

Four preselected allowed pairs: h0-value diagonal,p0,r diagonal,
h0-value/p0,r mixed,h1-value/h1,tt mixed. Both angular nodes, first/fourth/
seventh coarse proper-time points (node indices0,6,12 or1,7,13). Eight
serial groups,24 entries; compare with a pinned prefix of the old checkpoint
covered by its latest CLOSED batch receipt, never its live growing suffix.
Verify prefix SHA, record checksums/specs and the original manifest first.

For nonzero reference entries require relative difference<1e-40; for
reference magnitude<=1e-50 require absolute difference<1e-50. Record both
errors and zero cases. Do not silently relax tolerances or infer full-grid
equivalence. Preserve failures. Cap600 seconds between groups,finish any
in-flight group; if incomplete emit failed/incomplete evidence, not success.
1MiB output,100GiB reserve. No edits/writes to the running grid or frozen
dependencies. Retain timing as diagnostics, not a hardware-independent
speedup claim. Later production reuse needs a separately versioned contract.
