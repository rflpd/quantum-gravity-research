# Mixed null-force verification protocol

Frozen before the numerical pilot, 2026-10-24. No fitted coefficients.
Model and formulas: holographic_mixed_null_force_argument_20261024.md.
The default new output directory is data/derived/holographic-mixed-null-force-v1;
refuse overwrite and record input hashes before and after. Retain failed
checks and all saved arrays. No existing production checkpoints are changed.

1. Compute actual finite-source canonical and improved horizon flux for
   T=1,2,3,4 at Y=0,.5,1,2,4,6. Joint grids (source time, angle, horizon)
   are (16,24,32), (24,32,48), (32,48,64). Additional T1 source time/angle
   refinement (48,64,64); independent horizon refinement (32,48,96).
   These are 84 local cases. Run independent cases in a pool of up to
   32 workers with numerical-library threads fixed to one.
2. Compare the boundary-source wavefunction and first affine derivative
   at lambda=0,.5,2,10 against independent normalized radial mode sums,
   n=0..24 and time quadrature96. Compare mode cutoffs16 and24. Compare
   the past horizon via the global-mode map. Retain source normalization,
   source weights, lambda nodes, wavefunction jets and flux summands.
3. Integrate improved stress directly from v,v',v'', then restore the
   cut term 2pi xi F'(0). The equality to canonical flux must hold to
   relative 1e-9 at the finest grid. Omitting the cut must change at least
   one force by relative 1e-3. Canonical stress is nonnegative to rounding.
4. Evaluate the analytic primary at the same six Y values using separate
   horizon quadrature64. Require relative1e-11 agreement with its closed
   force. Check primary K_bulk and its alpha derivative with independent
   spatial quadrature96. Require relative1e-10; the derivative from flux
   must also agree. Save the direct spatial values and quadrature arrays.
5. For each finite T compute the actual spatial K_bulk and d_alpha K_bulk
   from mode stress at quadrature64 and96, cutoff24. Independently integrate
   the finest boundary-source flux over the full transverse line with
   Y=atanh(sin(theta)), theta in(-pi/2,pi/2), orders32 and48. Use source
   (48,64) for T1, (32,48) otherwise, horizon64. Require integrated route
   agreement and spatial/transverse refinement relative2e-5. A central
   alpha finite difference at steps1e-3 and5e-4 independently checks the
   spatial derivative to relative2e-5 at the smaller step.
6. Finest local source/mode and derivative agreement, source refinement,
   and horizon refinement must be relative2e-5 or better. Mode16/24 and
   reflected-horizon stress agreement must be relative1e-10. Explicit
   normalization Zbar from the prior wavepacket report must agree within
   relative1e-8. Evaluate the larger-wedge containment and angular-gap
   inequalities; numerical positivity checks accompany, not replace,
   the analytic bound. No numerical entropy calculation proves convexity.
7. After the run, independently replay flux sums from saved arrays using
   scalar math.fsum and verify all input/output hashes. Also reconstruct
   selected complex source sums with scalar Python arithmetic. Document
   convergence evidence as empirical numerical agreement, not certified
   error enclosures. The model reviewer has a disjoint analytic remit.

Do not broaden this run for more digits after the prescribed checks pass.
If a check fails, retain the original output and diagnose before changing
the method or launching any new version. Output success is not full
order-G, QES displacement, novelty, or empirical evidence for quantum gravity.
