# Prospective complex Mellin budget evaluation

2026-10-24. Freeze before evaluating the new bounds or selecting a
production lattice. No new F1 integration is authorized by this protocol.
Use the companion argument and a separate model review; retain failures.

1. Implement the explicit phase, pole, mesh and lattice-window bounds
   with mpmath, evaluated at 60 and 90 digits. Save decimal strings and
   ordinary floats; do not claim outward intervals. Reject invalid
   contours, phase gaps, term counts and mesh/window inputs.
2. Independently integrate the tilted one-dimensional Gamma moments at
   a=.2,.25,.3 and k=0,+.5,-2 with mpmath. Check j=0,2 and both precision
   settings where useful. Relative difference must be below 1e-35 at
   60 digits. A recurrence implementation alone is not this check.
3. Check the Euler-rotation envelope over these a,k with x=0,+-.1,+-1,
   +-10,+-50 and check the algebraic phase split for nontrivial p,q.
   Match the existing positive-real K at eta=2pi within 1e-40.
4. Replay all 18 saved complex pilot arrays and hashes, without
   recomputing F1. Compute their own pointwise budgets and contrast the
   saved base/refined differences with the sum of covered bounds.
   Passing is only a consistency check: roundoff and special-function
   evaluation remain unbounded, and no sampled grid is full-domain proof.
5. Evaluate full-support frequency constants at the independently
   checked T=1,alpha=pi/4 phase margin. Report per-unit spatial-factor
   errors, and apply explicit uniform source/spatial/modular constants
   only after their derivation/review is present. Never identify the
   unit-spatial calculation with an integrated entropy error.
6. Consider only these prospective grid options: N=512,1024,2048,4096;
   h=.04,.03,.02; cutoff=10,12,20,40,60,80,120,160,240; c=.25.
   Select r from .6,.72,.8,.88,.92,.96 times min(c,.5-c), minimizing
   the proven mesh bound (not fitting F1). Selection is formula-only.
   Report lattice entries, one complex128 matrix bytes, and naive pole
   work N*entries. Do not allocate these lattices. A candidate qualifies
   only for a stated partial bound/target, not full wavepacket production.
7. Preserve frozen prior outputs and scripts. New outputs go to
   data/derived/holographic-mixed-mellin-budget-v1. Record input SHA256,
   failures, elapsed time, worker count, exclusions and model review.
   No final scientific value is to be inferred from bound-only work.

Parallelize independent moment checks when useful, with all six BLAS/
OpenMP thread variables set to1. Formula-only cheap evaluations need
not consume32 workers. Numerical accuracy checks are required because
these constants will govern whether a much larger calculation is valid.
