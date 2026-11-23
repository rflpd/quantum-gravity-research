# Frozen remaining noise integration checks

Run20 cases: quadrupole1,2,3,5,8 each at native relative shifts -1,+1,-0.5,+0.5.
Reuse verified noise-capture-v1/evaluator; no source rebuild or step change.
At most20 independent native single-thread processes,180seconds per case,
100GiB disk and8GiB available memory reserves checked before launch,
128MiB batch output ceiling. Wait for all workers even on individual failure.

Require residuals AND native.tsv byte-identical to the corresponding frozen
nuisance-v1 case. Require all12474 pre-noise toes and BATs identical to the
prior captured zero. Also require identical spin header, pulse counts,
weights/errors; only selected quadrupole value may differ, and that value
must equal the native.tsv after-shift field. Capture shape and order fixed.
Any counterexample fails the batch; do not omit the case or adjust a step.

This checks integration independence at the existing samples, not a global
proof of parameter independence or a full nuisance qualification. It neither
fits observations nor replaces the original failed derivative screening.
