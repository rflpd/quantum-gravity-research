# Original-Region Finite Double-Fold Protocol

October 4, 2026. Previous goal turn: PROGRESS. The boundary package was
completed with 536 tests, 18 gates and replay, and the user-approved
discovery strategy was recorded. The active full objective is unchanged.

## Decisive Question

Does the complete TT kernel, contracted at BOTH vertices with the actual
prepared-source descendant and a regulated scalar commutator descendant,
obey the double-boundary identity (15) of the frozen
[global review](holographic_bulk_global_review_20261004.md), in finite
AdS-Rindler cap and Lorentzian regions? The double-volume result must be
computed independently, not defined as the boundary sum.

This is a necessary original-coordinate, finite-regulator step toward the
selected placement. It does not replace the full cap, spatial exhaustions,
infinite modular range, source integrations or physical surface term.

Use metric diag(-(r^2-1),1/(r^2-1),r^2), volume density r. The cap is
tau in [.35,2pi-.35], r in [1.4,2.2], Y in [-.5,.5]; the Lorentzian
region is t in [0,.4], r in [1.3,1.9], Y in [-.4,.45]. These are finite
cutoff subsets of the original charts, not full future Poincare regions.
The scalar boundary point is the frozen Ward source (s,Ys)=(.8,.2),
with regulator epsilon_f=.3. The cap kernel uses actual complex cap time
t_cap=-i tau, not a second arbitrary time shift. No sharp causal products
are formed. The cap source is the frozen actual smooth cylinder source,
evaluated at those complex times with both reflected components retained.

Compute the normalized double contraction with no 32piG, source-variation
minus, diagram symmetry factor or external source amplitude. Those factors
remain outside this Ward-identity control. Do not call the output entropy.

## Independent Routes and Negative Controls

Route V integrates the two descendant Hessians against the complete raw
TT tensor over both volumes. Route B integrates all 36 ordered pairs of
faces against the two scalar gradients. Source indices are raised with
the Lorentzian metric; the cap's tau face has the additional factor i
from partial_t=i partial_tau. Each lower face has negative Stokes sign.

Use all five raw tensor structures even when the volume Hessian traces
vanish; the face tensors are not traceless. Verify the collapsed two-tensor
contraction against the explicit six-component construction at nonsymmetric
complex points before promotion. Retain errors from omitting either set
of time faces and from omitting the cap time Wick factor.

Initial Gauss orders (spatial/time-Lorentz, cap-panel-time) are
(4,6),(6,10),(8,14), with cap panels
[.35,.6,1,pi/2,pi,3pi/2,2pi-1,2pi-.6,2pi-.35]. Require both relative
volume-to-boundary agreement and independent refinement at 1e-4, using
max(norm,1e-12) denominator. Failed coarse runs remain recorded. Refine
only as needed to settle these gates; do not lower the target. Keep each
face-pair contribution, not just its sum. Use at most32 independent workers,
with single-threaded nested BLAS. No result is accepted before replay.

The compact weak-boundary proof's adversarial audit proceeds separately.
This finite-regulator identity cannot certify that proof or justify the
regulator, cap, horizon, boundary or infinite-modular limits. The identity
retains the full covariant inverse, not a homogeneous Einstein mode sum.
Its symplectic rewrite must retain Q=L A and all edge improvements.

## Recorded Failures and Refinement

The (4,6) and (6,10) rules fail volume/boundary agreement at 8.08e-4 and
8.40e-4. The (8,14) rule passes that comparison at 2.17e-5 but its volume
change from (6,10) fails the refinement gate. Retain all three. Add (10,18),
then independently hold spatial order 10 with cap order14 and cap order18
with spatial order8. No tolerance is relaxed. Initial exploratory (6,10)
and (8,14) processes briefly overlapped; both are terminal. Report creation
and replay run each configuration sequentially with at most32 workers.

The first reflection unit test incorrectly multiplied an extra time-index
reflection into the already analytically continued cap gradient. Its
mixed components failed by a relative factor2. Since the same Lorentz
coordinate components obey F(t*)=F(t)*, the cap face tensors obey
T_upper=-conj(T_lower), with the minus from the explicit i, and opposite
directed face weights. Correct this test expectation, not the production
tensor. Keep the wrong-extra-reflection expression as a negative test.

Independently integrate the analytically transverse-reduced scalar kernel
in the [challenge](holographic_bulk_boundary_challenge_20261004.md) for
eta/z=.5,1,2. Compare to its exact contact factor at1e-12 absolute error.
This tests the explicit diagonal-regulator counterexample, not the full
contour's endpoint restoration or compact weak theorem. No parameter is fit.
