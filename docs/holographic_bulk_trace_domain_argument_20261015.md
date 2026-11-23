# Regular H3 Domain for the Extra Physical Trace

## Fixed problem, not a new filling

Retain radius-one Euclidean H3, fixed vacuum filling and leading boundary
metric from holographic_bulk_inverse_argument_20261004.md. Poincare
coordinates cover this geometry; periodic numerical grids do not define a
new quotient spacetime. Use the actual declared geodesic normal extension,
fixed positive heat width and compact radial regulator. No limit of either
width is taken here and no uniqueness of composite renormalization is claimed.

The missing physical trace source derived in the preceding calculation is

    F=C/2+z^2 Tprep_zz
    (Box-3)psi_extra=4pi G F.

This is a PHYSICAL trace correction, not the scalar auxiliary term in the
TT projector. Retain psi_metric=-pi G S+psi_extra. Add the TT response only
after removing this physical trace contribution from the full stress.

## Source-domain argument at fixed regulator

Each f_b=chi H delta_b and its spatial derivatives have Gaussian decay
away from the compact set of source centers. The cap is smooth with bounded
derivatives at fixed width. Every term of F contains such a factor f_b or
its derivative, multiplied by a smeared cross-propagator or derivative.
Those kernels have at most polynomial spatial tails; multiplication by
f_b makes F rapidly decaying in the boundary coordinates. Radial integrals
are over a finite interval and have finite coefficients for fixed epsilon.

Near z=0, P=O(z), its first radial derivative is finite. Thus C/2=O(z^4)
and Tprep_zz tends to a finite rapidly decaying B(X). Consequently

    F=z^2 B(X)+O(z^3),
    integral sqrt(g)|F|^2 ~ integral_0 dz z integral d^2X |B(X)|^2 < infinity.

At z=R the source vanishes with the compact cutoff; outside the collar F=0.
The smooth spatial decay removes the apparent Poincare point-at-infinity
endpoint. The C2 cutoff is sufficient for square integrability; claiming
unlimited differentiability there would be incorrect. These statements
apply to the continuous fixed-regulator prescription, not just a finite
Fourier bandlimit. They do not provide regulator-uniform estimates.

On the complete H3 geometry use the positive Friedrichs operator
A=-Box+3. Its quadratic form is

    <u,Au>=integral sqrt(g)(|grad u|^2+3|u|^2)>=3||u||_2^2.

The form bound gives a bounded inverse on L2, norm at most1/3. Hence the
extra scalar trace has a unique L2 weak solution in this specified domain.
A nonzero L2 homogeneous addition would contradict the same form bound.
This qualifies the scalar trace inverse for F; it is not a proof of the
complete TT tensor inverse, interacting state dictionary or entropy ledger.
No independent reviewer has challenged this new argument yet.

## Green representation and endpoint behavior

Use the regular mass-three kernel already normalized in the inverse audit:

    G3(d)=exp(-2d)/(4pi sinh d),   (-Box+3)G3=delta
    psi_extra(X)=-4pi G integral_H3 sqrt(g_Y) G3(X,Y) F(Y).

Kernel short-distance behavior1/(4pi d) is locally integrable in3D.
For fixed interior observation and source z=s->0, G3=O(s^3), so
the radial convolution density s^-3 G3 F=O(s^2), integrable. Spatial
infinity is controlled by F's rapid decay. These facts also give a direct
absolute-convergence route at interior observation points.

The source extends to the boundary: do NOT demand a pure z^3 solution
falloff everywhere simply because the kernel uses the fastest branch.
Its leading forced solution is psi_extra=-(4pi G/3)B(X)z^2. It is L2
and gives finite covariant h_conf=2psi_extra g while preserving the leading
boundary metric. A z^-1 homogeneous branch is excluded, not tuned.

## Actual-source numerical protocol

Evaluate psi_extra/G at (z,x,y)=(.6,0,0),(.6,.3,.4),(1,0,0). These are
outside the source collar R=.4, so the integral has no coincidence
singularity. Use the full nonperiodic H3 Green function, not a Fourier
zero mode with arbitrary integration constants or a periodic Green sum.
The source itself is approximated using the existing FFT construction;
its image effects must still be tested by enlarging the numerical box.

Baseline source8, grid129, box10, radial order8 on each of(0,.2),(.2,.4).
Separate refinements: radial12; spatial257; source12; box20/grid257.
Box refinement keeps spacing approximately, not exactly, fixed. Require
each scalar/preparation/total component at each observation to change by
less than1e-3; preserve failures instead of relaxing gates. Tail moments
use order24 with the already tested inner radial order36.

This is the extra physical trace contribution only. It does not compute
the complete metric, the interior coincidence treatment, scalar S term,
TT remainder, intrinsic curvature observable or entropy. After numerical
error control, extend the trace solve as required and use the conserved,
trace-subtracted source with the originally specified tensor inverse.
