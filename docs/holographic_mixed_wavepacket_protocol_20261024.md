# Prospective finite-wavepacket entropy pilot

2026-10-24. Freeze this protocol, the wavepacket argument and script before
the first production pilot. Reuse old results by hash; do not alter them.
All tolerances below are numerical implementation/convergence criteria,
not certified floating-point integration enclosures or order-G claims.

- Fixed alpha=pi/4, Delta1.5; source T=1,2,3,4. For each T run source
  (time Gauss, uniform angular) grids(16,24),(24,32),(32,48), with positive
  y in(0,1) Gauss order64. Add order96 on the(32,48) grid for each T.
  For T1 add source(32,64) and(48,64) at y96. Total18 rows.
- Use the exact conformal source weights and both complex Wick contractions
  in the argument. Retain source-coordinate/weight arrays and per-node
  contractions. The norm must agree with the separately implemented
  global-mode sum with endpoint64 on the same time grid within1e-8 on
  the finest T1 row and the(32,48) rows for T2,3,4.
- Source convergence: T1 separate angular(48->64) and temporal(32->48)
  changes at y96 each<2e-5 relative. T2,3,4 final joint source refinement
  (24,32)->(32,48) at y64 each<2e-5. Modular y64->96 on(32,48) each<2e-5.
  Preserve failures and diagnose; do not silently relax tolerances.
- At source(16,24), all T, evaluate s=0,+.7,-.7. Require same-side
  imaginary part and reflected-flow conjugacy errors<1e-11 scaled.
  The wrong non-conjugated opposite-pair square must change Q by>1e-3
  relative in at least one case. Record both values without fitting.
- At alpha=pi/4 reuse the frozen October1 project/free_connected functions
  and compare the algebraic closed form within1e-12. This is a reuse check,
  not an independent new physical result.
- Evaluate M0,delta0,B0 and the analytic uniform real-s tail bound at L12.
  Require it<1e-18. Record the mathematical assumptions separately from
  floating-point evaluations of those bounds.
- Save exact input hashes and output arrays; no overwrite/resume of partial
  scientific output without a separate audit. Use32 worker processes over
  independent modular nodes, with six BLAS/OpenMP thread variables set1.
  Source rows are sequential to bound memory. Shared pair arrays are
  inherited through fork; individual temporary arrays remain worker-local.
- Replay all18 stored Q sums using scalar math.fsum within1e-12 relative.
  Independently replay both complex two-leg contractions by scalar loops
  at s0 and s+.7 on the coarsest source grid for each T, within1e-11. Verify all
  input/array hashes. This does not independently rerun every source node.
- Obtain separate model review of the new weighted kernel and uniform-limit
  proof. Preserve any correction as an explicit supplement to frozen input.
  No novelty or full-goal completion follows from passing these controls.
