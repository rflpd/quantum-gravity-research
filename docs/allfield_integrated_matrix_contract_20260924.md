# Resumable integrated curvature matrix contract

Full target:33x33 normalized quotient Hessian at r2,eta.5,mu1000,chi_h1,e.3,
real Euclidean zero perturbation, retained curvature sector only. Laguerre
orders12/20,two angular nodes,175 structurally allowed upper pairs per node:
11,200 evaluations at60digits and internal u20. All other upper pairs are
zeros by the frozen structural rules, not empirical pruning.

Store each unweighted entry of K''/(sin(theta)*t^3). Integrate with positive
Laguerre weights (exp(-t) already included) and angular weights2*pi*(8/9,10/9).
Reconstruct symmetric matrices; no incomplete matrix may be called a full
integral. Node-complete matrices must reproduce all three saved unreduced
directional probes at that node to1e-25 relative; require resolved references
>1e-50. Final same-order integrated contractions also agree to1e-25.
Require matrix Frobenius order difference and maximum-entry difference
normalized by fine Frobenius norm<1e-6; imaginary Frobenius fraction<1e-30.
Store per-entry absolute differences as well. These are numerical gates,
not a rigorous error bound or matrix-wide u-refinement certificate.

Initial bounded execution:32 tasks followed by318 tasks to verify real resume
and complete the first two175-entry node matrices. Use at most32 independent
single-native-thread workers. Every invocation has explicit max-tasks and
max-seconds (default600): stop submitting batches of32 after time budget,
finish in-flight work and preserve it. No claim of a hard deadline mid-task.
No unbounded job launched. Full grid runtime is not inferred from three probes.

Manifest pins node design, task digest and source hashes. Resume requires
exact manifest equality and validated records; malformed/truncated/duplicate/
wrong-spec/nonfinite/checksum-invalid checkpoint data causes failure, never
silent discard. An exclusive advisory lock prevents concurrent writers.
Flush and fsync completed records, preserve prior byte prefix on resume,
append a batch receipt and never overwrite final results. Complete-only
assembly checks exact task coverage. Check sources again at batch end.

32MiB total output cap,100GiB free reserve. Tests must include interrupted
synthetic completion versus one-shot equality, rejection controls, incomplete
assembly refusal, exact integration and real checkpoint/prefix validation.
Preserve all failures. No downloads, physical flux or discovery claim.
