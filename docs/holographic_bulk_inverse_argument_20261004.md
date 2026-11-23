# Boundary Sensitive Euclidean Inverse for the Compact Source

October 4, 2026. This argument targets the actual inverse, not merely its
local Einstein equation. Its conclusion is a Euclidean bulk convolution
in a declared minimal source scheme. It is not yet the causal folded
diagram, its surface charge, or the interacting entropy reconstruction.
Read the [protocol](holographic_bulk_inverse_protocol_20261004.md), including
the retained literal-formula failure, and the
[independent challenge](holographic_bulk_inverse_projector_review_20261004.md).

## Specified Inverse and Normalization

Use regular Euclidean global AdS3 with fixed vacuum filling and leading
boundary metric, radius one. Select the fastest-falloff scalar/vector
inverses in the Landau construction of
[D'Hoker et al., hep-th/9902042v1](https://arxiv.org/html/hep-th/9902042).
That construction uses a TT projector on the right-hand side of the
tensor Green equation, rather than an unrestricted tensor delta function.
The source-dependent extension is derived below; it is not obtained by
identifying pointwise TT tensors with the inverse's Hilbert-space domain.

In our canonical convention,

    L=-Box-2, E=L/2, L G2=P2,
    G_E=32pi G G2, E G_E=16pi G P2,
    h_Q^mix=(1/2) integral sqrt(g) G_E K_Q,
    K_Q=3H/(16pi), H[F]=(nabla nabla-g)F.

No normalization is fitted. The Euclidean covariance and half-vertex are
those of the preceding canonical action audit. Unit T2=Q/sqrt(2) and
exp(-lambda integral J T2) then fix the division and source minus sign.
The leading renormalized primary scheme declares no additional finite
metric-source boundary vertex. This declaration does not derive every
interacting composite counterterm needed for the final entropy problem.

## Why the Naive Zero Fails

The exact Fourier transform of the scalar kernel is

    Fhat(z,k)=pi k^2 z K_2(kz)/4,
    Fhat=pi/(2z)-pi k^2 z/8
          +pi k^4 z^3/32 [3/4-EulerGamma-log(kz/2)]+O(z^5 log z).

Its H tensor is TT but not L2. For a Fourier mode per unit boundary area,

    integral_epsilon sqrt(g) |H|^2
       = (pi^2 k^4/8) log(1/epsilon)+finite+o(1).

The coefficient follows independently from the leading traceless Hessian.
The code compares the actual radial integral with its boundary identity,
not just its asymptotic coefficient. For a TT test tensor t,

    integral sqrt(g) t^ab H_ab[F]
       = integral_boundary sqrt(gamma) n_a t^ab partial_b F.

At the lower Poincare boundary this is -z[t_zz F_z+t_zi F_i]. Since
F~pi J/(2z), a normalizable tail t_zz=z c(x)+o(z), t_zi=o(1) gives the
finite pairing (pi/2) integral J c. The independent review constructs an
explicit smooth off-shell TT test with this tail, finite tensor norm and
finite first-derivative norm. Thus normalizability does not imply zero
pairing. Conversely compact interior TT tests alone do not determine this
extension, since H is not an L2 functional on their closure.

## Projector Tail from Its Inverses

For positive scalar inverses Gm=(-Box+m^2)^(-1), the n=3 scalar part of P2
is (1/2) D_X D_Y(G3-G0), where D=nabla nabla-g Box/3. Resolvent algebra
fixes the relative sign. The scalar kernel with m^2=3 is

    G3(r)=exp(-2r)/(4pi sinh r),
    G3(X;z,b)=z^3 u(X|b)^3/(2pi)+O(z^5).

It contributes (2/pi) z H_X[u^3] to P2_ab,zz. The auxiliary vector kernel
also has a projector source: assuming only its homogeneous Proca falloff
would be wrong. The independent review derives its actual O(z) radial
tail. Its derivative contributes a constant term that cancels the G0
scalar-projector term, with no linear-z remainder. Thus the displayed
linear-z coefficient survives in the complete projector.

## Complete Tensor Kernel and Retained Failure

The independent full-kernel test uses all five invariant tensor structures,
not just the projector's scalar term. At n=3 the scalar function is

    g(x)=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
          -3/(10pi) 2F1(2,4;7/2;1-x), x=cosh^2(r/2).

The literal printed G2 coefficient fails its stated trace constraint. The
report retains that branch. Algebraically imposing G2=4G5-3G4 replaces
5x g'/6 by 2x g'/3 in the n=3 bracket. This is forced by the other
components and their trace relation, not by a desired boundary value.
Both transversality equations, the scalar ODE, remaining trace relation
and defining g relation are separately checked. The independent reviewer
verified the PDF discrepancy and the required general coefficient 2x/n.
This local formula inconsistency is not a claim that the paper's physical
conclusions are false or that the discrepancy is previously unknown.

The corrected full kernel approaches

    lim_(z->0) G2_ab,zz(X;z,b)/z=(2/pi) H_ab[u(X|b)^3].

At the three frozen observation points the relative errors at z=2^-18
are approximately 7.81e-5, 8.32e-5 and 5.20e-5, decreasing at every
cutoff. Precision reruns agree to about 50 digits. Omitting the
mass-three projector particular term changes the limiting coefficient
by essentially 100 percent. The finite-cutoff errors are not rounding
errors; no fitted extrapolation is used.

## Global Boundary and Coincidence Control

Here is an analytic route beyond checking finitely many points. Move the
fixed interior observation point to the center of the hyperbolic ball by
an AdS isometry. The source becomes a smooth weight-one section on the
entire compact boundary sphere. Its original plane extension was zero
near the point at infinity, so it is smooth in this compactification.
There is no separate Poincare upper or tangential endpoint in this domain.

Put z=2exp(-r). The mass-three contribution to g satisfies exactly

    g_part1=-(3/4)(d_r^2-1)^2 G3(r),
    g_part1=-(3/pi)z^3+O(z^5).

The remaining radial equation has even branches exp(-2r), exp(-4r),
and a possible resonant r exp(-4r) term. The prescribed fastest solution
cancels exp(-2r), giving g_remainder=O(z^4 log z). The identity above
is independently tested by differentiation; this auxiliary scalar is a
projector contribution, not an extra physical propagating field.

Let n be the observation-point geodesic unit vector and tau a transported
tangential unit vector. Direct contraction of the five tensor structures
and trace identities gives, in source orthonormal directions,

    G_ab,n'n'=(g/3)g_ab-g n_a n_b,
    G_ab,n' t'=f(n_a tau_b+tau_a n_b), f=G5-G3,
    f=(g_r'+3coth(r)g)/(6csch(r)).

Coordinate radial and tangential legs each add a factor O(z^-1).
The first relation gives the required radial coefficient and an
O(z^2 log z) remainder. In the second, the leading z^3 term cancels
between g_r' and 3g, yielding f_scalar=O(z^4); the remaining f is
O(z^3 log z). The tangential-tangential components contain only G1,G3,G4;
their explicit derivative expressions bound them by O(z^2 log z) in
orthonormal source directions. Therefore the sufficient coordinate bounds
are, uniformly on the sphere,

    G2_ab,zz=(2/pi)z H_ab[K3]+O(z^2 log z),
    G2_ab,zi=O(z log z), G2_ab,ij=O(log z).

At the center K3=1/8 and H[K3]=(3/2)(n n-g/3), fixing the first coefficient
directly; covariance gives the boundary Poisson kernel in any chart.
Isotropy supplies uniformity in direction, not just pointwise convergence.

The short-distance normalization also has an independent check. The
complete g has g~-3/(16pi r), so G_nn,nn=-2g/3~1/(8pi r). In the flat
three-dimensional TT inverse, P_zz,zz/k^2=(1/2)(1-k_z^2/k^2)^2/k^2.
Its position-space radial-axis value is 1/(8pi r): the derivative terms
use inverse Fourier kernels -r/(8pi) and r^3/(96pi), whose second and
fourth longitudinal derivatives vanish on that axis away from zero.
This is a normalization check, not an additional fit of a Green function.

The source has Hzz=O(z log z), Hzi=O(1), Hij=O(1/z). The volume
contraction has radial density O(log z), which is integrable. Integrating
by parts uses the distributional transversality of the complete kernel.
Near interior coincidence the regular full Green kernel is O(1/r), while
F is smooth; an excision sphere contributes O(r^2/r)=O(r), hence zero.
The original volume singularity is locally integrable. There is no additional
ball-center boundary after the observation-point coincidence is excised.
The isolated scalar branch is MORE singular there: its derivative
singularities cancel only in the full kernel. The branch separation used
for boundary asymptotics must not be treated as separately convergent bulk
integrals or used to drop distributional contacts.

The finite lower-boundary pairing is now

    -z [G2_ab,zz partial_z FJ + G2_ab,zi partial_i FJ]
         -> J(b) H_ab[K3(X|b)].

The remainder and mixed term vanish as O(z log z). Dominated convergence
on the compact sphere and interior regularity give the exact result

    integral sqrt(g_Y) G2_ab,cd(X,Y) H^cd[FJ](Y)=H_ab[FJ](X).

The preceding two-derivative Green boundary bilinear instead vanishes
as O(z log z). It is a DIFFERENT boundary expression from the finite
single-derivative pairing used here. Identifying them would falsely
remove the very projector contribution that restores the inverse.

## Consequence and Limits

With the stated inverse and bulk-only source scheme,

    h_Q^mix=(1/2)*(32pi G)*(3/(16pi))*H=3G H,
    h1_unit=-3G H[FJ]/sqrt(2).

This reconstructs the canonical Euclidean convolution without fitting the
old metric or entropy coefficient. Its strongest ingredients are the
complete kernel, boundary pairing and endpoint argument, not the earlier
local equation alone. If a different renormalized source prescription
adds boundary vertices, their contribution is not covered by this equality.

A further homogeneous addition cannot be dismissed using the absence of
local gravitons. For a finite-action TT DIFFERENCE with vanishing boundary
forms, the curvature commutator yields integral |nabla h|^2>=3 integral
|h|^2, hence integral h Lh>=integral |h|^2. No such homogeneous difference
exists. This statement applies after matching source asymptotics and
domain, not directly to the logarithmically non-L2 H itself. The chosen
Euclidean vacuum inverse does not license dropping Lorentzian boundary
gravitons or constraints from the subsequent causal calculation.

Still required: explicit SK joining/fold composition, the actual HW charge
and selected modular diagram, a full common-regulator interacting ledger,
and a feasibility decision before transferring coefficients to the affine
replica state. No full order-G entropy, empirical result or unification
claim follows from this Euclidean qualification.
