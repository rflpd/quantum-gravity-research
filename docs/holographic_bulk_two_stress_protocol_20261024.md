# Prospective two-stress contraction and actual-source check

Freeze before any output from the new implementation. Use the argument in
holographic_bulk_two_stress_argument_20261024.md. This is a Euclidean
separated-integrand check and feasibility gate, not entropy production.

1. Enumerate all 105 perfect matchings of eight labelled fields. Exclude
   same-vertex contractions, retain 60, remove the four disconnected
   normalization matchings, and check the 8/16/32 partition. Independently
   evaluate every surviving matching with canonical stress jet coefficients
   and Q normalization. Compare all 36 symmetric-tensor component pairings
   with the three-block Gaussian inverse-derivative formula. Require a
   combined Frobenius relative discrepancy <1e-12.
2. Use two bulk pairs: X=(0,.7,.2),Y=(.1,1.1,1.3), and
   X=(0,.35,1.1),Y=(-.15,1.4,-.4). Point sources for the independent
   contraction check are b=(-1.2,.3),c=(1.6,2.1), in (tau,phi).
   Compute the bulk scalar jet covariance independently by mpmath
   differentiation at 50 digits. Check its separated KG residual in both
   arguments <1e-35 relative to max(1,abs(C)); compare closed boundary
   first-jet formulas with mpmath differentiation <1e-12 relative.
3. Integrate the actual ket/bra source over s in(0,2) and the full circle.
   Factor the mean/cross terms through single-cap jet moments. Evaluate
   C_abpar by a direct blocked double-source integral with d_bc, retaining
   both orders. Keep the bulk points fixed and separated. Settings
   (time,angle)=(24,64),(32,64),(48,64),(48,96); report all outputs.
   Require 32->48 time refinement <1e-6 on combined three-block norm,
   and 64->96 angular refinement at time48 <1e-8 on that norm.
   Coarse24 is a retained diagnostic, not a postselected baseline.
4. Report the norm of each omitted block and the change from keeping only
   mean stresses. These are descriptive finite-point diagnostics, not
   global bounds or entropy fractions. Do not tune thresholds, discard
   components, fit a gravitational kernel or change the source if a gate
   fails. A failure remains a saved result.
5. Preserve source files and hashes, all 36 components, geometry, individual
   refinement differences, independent contraction receipt and scope flags.
   Use a fresh exclusive data/derived/holographic-bulk-two-stress-v1 output.
   Use at most 8 independent workers and one BLAS thread each; there are
   only eight source-integral cases. No old dense checkpoint is resumed.
6. Obtain separate analytic model review of combinatorics, signs, diagrams,
   normalization subtraction, source gap, and unresolved physical kernel.
   Assess whether the result licenses an integrated physical calculation;
   numerical agreement alone cannot do so. Archive any correction separately
   rather than silently changing this protocol after observing results.
