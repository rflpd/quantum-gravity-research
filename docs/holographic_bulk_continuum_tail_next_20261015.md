# Nonperiodic Compact-Normal Exterior Source: Next Implementation

This is a derived implementation route, not a completed numerical result.
It addresses the periodic deep-bulk failure recorded in
holographic_bulk_periodic_scalar_ir_results_20261015.md. Do not discard
the discrete zero mode by hand or change the prescribed source.

For z>R, integrate the flat Dirichlet Green derivative against the actual
compact normalized weight. The nonperiodic cross-kernel is

    P(z,X-Y)=N/(4pi) integral_0^R w(s) [
       (z-s)/((z-s)^2+|X-Y|^2)^(3/2)
      +(z+s)/((z+s)^2+|X-Y|^2)^(3/2)] ds.

This follows by integration by parts from -N integral w'(s)G_D ds;
G_D vanishes at s=0 and w(R)=0. Its two-dimensional Fourier transform
is N integral w(s)[exp(-p(z-s))+exp(-p(z+s))]/2 ds, the same exterior
cross-kernel as the existing code. Unlike a finite FFT sum, the continuous
transform has no artificial discrete constant term.

The scalar leg is sqrt(z) times the convolution of this kernel with
f_b(Y)=chi(Y_y)H_ell(Y-b). In terms of the existing unsmoothed_jet in
holographic_bulk_heat_realspace.py, it is one half the w-weighted sum of
jets at wall=+s and wall=-s. The cap factor must be included INSIDE the
heat convolution at the source integration coordinate Y_y. Existing
uncapped wall routines cannot be substituted unchanged.

Implementation options for the exterior region:

- Use Gaussian-Hermite quadrature in the heat x coordinate.
- Integrate the heat y coordinate with intervals split at both cap joins,
  so the narrow smooth transition is explicitly resolved; retain Gaussian
  tails or bound any truncation, rather than silently clipping them.
- Integrate s with the actual normalized compact w, splitting at R/2.
- Differentiate the nonperiodic kernel in the observation coordinates
  before forming the minimal scalar stress, retaining m^2=-3/4.

Start at z>=2R where every image distance is bounded away from zero.
Verify Fourier/position normalization, heat/radial/source refinements,
reflection symmetry and the decay implied by the independent TT review.
Compare an overlapping finite-depth region with enlarging FFT boxes,
but do not use that comparison alone as proof of the whole-plane limit.
For the full metric convolution, match or directly compute the interior
region and control the exterior tail. This is not a solution of interior
coincidence singularities or a uniform regulator-removal argument.

The continuous source's analytic L2/TT-domain gate is accepted in
holographic_bulk_finite_regulator_tt_domain_review_20261015.md. The next
task is implementing that source consistently in the numerical inverse,
then assembling physical trace plus TT metric exactly once. The selected
modular surface, matter correction and frozen entropy comparison remain
required downstream; this route does not replace the full objective.
