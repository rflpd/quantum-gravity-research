# Direct Mean-Stress Volume Versus Boundary Action

## Numerical result

The actual conditional mean-cross stress has now been integrated directly
through the compact cap, rather than defining its response by a pulled-back
boundary kernel. The target is the previously frozen scalar boundary action
pairing with its independently derived outward-normal sign.

Target: +1.0792329271963675e-7.
Bulk order24 result: +1.0792329369289093e-7.
Relative discrepancy:9.01802e-9.
The z,x,y derivative contributions are respectively

    -1.7826853235612254e-8,
    +8.7945046506074810e-8,
    +3.7805100422428380e-8.

Orders12/18/24 give relative discrepancies4.116e-9,5.323e-8,9.019e-9.
They are not monotonically decreasing; no convergence-order or certified
total error claim is made. The18->24 relative change is below1e-5.
Removing only the minimal mass term gives9.9480595372247e-8, a7.82287%
relative mismatch. All three preregistered gates pass. Two focused tests
check the time switch and independently difference the effective-leg gradient.

Report: `data/derived/holographic-bulk-cap-volume-ward-v1/report.json`.
SHA256: 028b98f53e1686626a19605767d1041855972bb9a5167700b9c675b5d56394e9.
Eight inputs are recorded in its provenance. Source48/heat72/boundary128
and all numerical values match on full replay, exit0. These source settings
are held fixed while the bulk integration order changes. The inherited
boundary windows and source truncations are not a total error certificate.

## Interpretation and review

The computation uses physical scalar W and u, minimal mass m^2=-3/4,
delta T=-2sqrt(2)B(W,u), and the direct action integrand
-z^-1(delta T_zx h v_z+delta T_xx h v_x+delta T_yx v h').
It correctly retains the AdS measure and uses the upper ket normal
n=z partial_y. The chosen vector is C3 in space and C2 in time and
vanishes near all boundaries except the time join. Each smeared leg is
formed before products. No extra ket/bra factor is inserted.

Internal reviewer Dewey inspected the implementation and confirmed the
mass sign, tensor indices, measure, source weights, support and orientation.
The reviewer independently ran the two tests; production numerical values
were computed by the parent. This is internal AI review, not external review.

This verifies the conditional MEAN-CROSS sector of the minimal scalar action.
The separately conserved fluctuation sector has zero integrated compact-probe
response by its zero mixed join flux, but was not integrated here.
No metric inverse, physical state selection, QES or full matter entropy has
been computed by this check. The earlier profile effect-size gate remains
failed and preserved; this result does not relabel it.

## Feasibility decision

This closes the present compact scalar Ward-control sequence. Do not extend
it with more diffeomorphism examples as a substitute for a gravitational
response. The independent challenge identified an already accepted tool:
the complete, trace-reconstructed, regular fastest Euclidean TT kernel
qualified in `holographic_bulk_inverse_projector_review_20261004.md`.
Its acceptance on the leading-primary H[F_J] source remains valid within
its stated bulk-only source scheme. Reconstructing an arbitrary conditional
gravitational wavefunctional is not a prerequisite for every bounded
leading Euclidean one-point calculation.

The actual finite-heat preparation is different: its full sewn canonical
stress has a trace and source-boundary terms. Reuse the established scalar
trace reduction exactly once, then apply the complete TT inverse to the
conserved traceless remainder subject to its boundary domain. The auxiliary
scalar branch inside the TT kernel is not a physical trace solution.
Changing the particular trace solution requires changing the remainder
and their combined boundary data, not adding a second trace response.

The missing datum is the regulated preparation's METRIC BOUNDARY FORCING:
the coefficient of the boundary metric variation and any normal displacement
in the source/heat-kernel/reference/counterterm action. The older declaration
of no extra finite primary metric-source vertex does not establish these
coefficients for finite heat. Conditional scalar response at one fixed
profile is not the full sewn source. Homogeneous additions must follow
from the boundary problem, not be fitted to an entropy coefficient.

NEXT derive that forcing at ell=.16 and a declared finite radial regulator;
combine trace and TT response with the required boundary correction, then
test a non-gauge geometric response in the actual sewn state. Reflection
can force time momentum to vanish on the symmetric join, so a zero momentum
pairing alone is not an adequate discriminator. Keep the full state,
renormalization, selected modular surface and missing matter gates open.

### Non-gauge output after the inverse

The reviewer initially suggested a join momentum pairing, then accepted
the parent's objection: a real reflection-invariant classical saddle has
K_ij=0 on the reflection join, so that observable can vanish identically.
Use instead a compact intrinsic-curvature pairing on that fixed surface,

    C_f=integral_Sigma sqrt(gamma_0) f delta R_Sigma.

Compute delta R from the metric produced by the boundary-forced inverse,
NOT by defining it from the constraint. The independent Hamiltonian check is

    delta R_Sigma=-16piG delta T_nn

at leading O(G lambda), about K=0 and R_Sigma=-2. The source stress is
evaluated on background AdS at this order; normal/metric feedback must be
retained at higher order. Constant background intrinsic curvature makes
its first variation invariant under tangential coordinate changes. The
reflection-fixed embedding is part of this statement; it is not general
surface-deformation invariance. Curvature-invisible homogeneous metric
data still require the global preparation and boundary forcing. Dewey
independently confirmed the sign, order counting, and this remaining limit.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_volume_ward.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_volume_ward.py'
