# Crossed spatial production protocol

The full frozen geometry has2688 chunks and5376 field evaluations. Cases are
radial6/polar4,radial4/polar6,radial6/polar6, at aligned64 azimuth andD3.
Both observers, original source48/64 and Fourier24/32 remain mandatory.
Batch limits schedule work; they do not redefine completion or convergence.

Use explicit LP64 local BLAS with all six numerical thread variables=1 and
32 process workers. Do not modify frozen reference implementations. Each
worker records actual loaded binaries, verifies parent identities and rejects
changes before/after computation. Store original field arrays, source mass,
Q36 normalization and kernel-contracted terms. The first chunk of every
case/source/observer pair must retain two-point ATLAS reference results at
both Fourier orders, strict-shape comparisons and reference source-array checks.

The output uses a nonblocking OS lock and an immutable manifest. Checkpoints
are fsynced temporary files atomically linked to new names, never overwritten.
Resume requires explicit --resume, unchanged inputs/binaries/geometry, exact
payload identities and verification of previously published progress hashes.
Unexpected checkpoints and corrupt or partial JSON are errors, not silently
discarded work. A timeout does not authorize starting another process.

Default max-new-jobs32 is an execution batch. A zero-size resume verifies
checkpoints without computing fields. Each completed batch gets an immutable
progress receipt. Only complete2688-job coverage can produce the physical
aggregate report. Any failed convergence gates remain in that report.

Aggregate controls use source/momentum integrated and absolute-node changes;
radial, polar and joint differences from the accepted aligned64 baseline;
joint-vs-single-refinement changes; mixed source/spatial differences; and
joint-minus-radial-minus-polar-plus-baseline interaction. Threshold1e-3 is
strict. No pointwise geometry comparison is made between different radial or
polar rules. No gate certifies arbitrary angular aliasing or domain tails.

Following these controls, retain all domain/evaluator/collar, state dictionary,
metric/gauge, modular volume AND surface, matter feasibility, shape,
counterterm and full entropy obligations. Do not fit the frozen replica result.
