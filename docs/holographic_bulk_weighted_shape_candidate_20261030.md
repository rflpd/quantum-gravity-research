# Actual auxiliary mean: anchored classical shape response

2026-10-30. Parent candidate for independent challenge. This is a classical
area-shape entry in the same-order ledger, not the quantum-extremal surface
or a physical continued-leg result. Keep the original source and full heat
regulator. Use the actual n=2 Euclidean mean M=D_H K/2 already controlled
in the weighted-mean review. AdS radius is one.

## SH1. Force and anchored Jacobi inverse

Let ell be RT arclength, e its tangent, and n_A a parallel orthonormal
Euclidean normal frame. The inherited E14 equation is

 J chi_A=f_A, J=-D_ell^2+1,
 f_A=n_A^a(nabla_e M_ea-(1/2)nabla_a M_ee).

The sign is the POSITIVE normal connection variation delta Gamma_ee;
the mixed area variation has the opposite sign. Both normal components
are retained. Weighted first-jet traces already give w f in L2, for
w=cosh(d(o,RT(ell)))^delta, delta=1/4.

For fixed conformal anchors the decaying whole-line inverse is

 chi_A(ell)=(1/2) integral exp(-|ell-v|) f_A(v) dv.

Since |d log w|<=delta, its conjugated kernel is dominated by
(1/2)exp(-(1-delta)|ell-v|). Young's inequality gives
||w chi||_2<=||w f||_2/(1-delta), for delta<1.
Differentiating that kernel controls w chi' in L2 by the same type of
bound; chi''=chi-f then gives w chi in H2, with the weight derivatives
retained. Multiplication by w^-1 in L2 also gives chi and chi' in L1.
All these maps are continuous in the weighted force norm.

## SH2. The area coefficient and its order

Along g_epsilon=g+epsilon M and X_epsilon=X+epsilon chi, the part of
the epsilon^2 LENGTH coefficient that depends on chi is

 A2_shape[chi;M]=(1/2)<chi,J chi>-<f,chi>.

Here the first term is the geodesic index form in constant curvature -1.
For the mixed term, differentiation of (1/2)integral M_ee along the moved
curve gives integral[M_eA chi'_A+(1/2)chi_A nabla_A M_ee].
Integration by parts with the fixed anchors gives exactly -<f,chi>.
Thus at the classical stationary displacement,

 A2_shape[M]=-(1/2)<f,J^-1 f>.

The mixed metric Hessian contribution is -<f1,J^-1 f2>, not twice that
expression. The direct fixed-embedding metric term, any second-order
metric response, prescribed anchor/frame variations and matter entropy
are separate entries and have NOT been included in A2_shape.

For real Euclidean data this coefficient is nonpositive and finite:
|A2_shape|<=(1/2)||f||_2^2, since the L2 inverse norm is one.
For complex source polarizations use the bilinear continuation; no
positivity is asserted. In Lorentzian signature the normal pairing is
indefinite; the Euclidean sign is not a physical entropy sign.
Since M=O(lambda G), f and chi have that order. The area term divided
by4G therefore contributes at O(lambda^2 G). It cannot be discarded as
a higher-order displacement merely because its length is quadratic.

## SH3. Original heat convergence and fixed-anchor exhaustion

The weighted review proves the first-jet convergence needed for
w(f_t-f)->0 in L2 under the SAME whole-cover heat regulator. SH1 gives
w(chi_t-chi)->0 in H2, hence convergence of the area-shape bilinear.
For two forces, the difference follows from two-factor continuity of
<f1,J^-1 f2>; this is not an inference from weak trace convergence.

For the fixed-endpoint version of E14 on [-T,T], use its Dirichlet
inverse with zero normal anchor variation. Its positive quadratic form
gives the same uniform weighted coercivity for delta<1. The whole-line
chi has w chi in H2; in one dimension w chi and its first derivative
vanish at each infinite end. The difference from the interval solution
inside [-T,T] is the homogeneous interpolation of chi(-T),chi(T) with
sinh kernels. Its weighted H1 norm tends to zero, as do the exterior
tails. The zero extension of the interval solution therefore converges
in weighted H1. Do not claim global H2 for that extension: its normal
derivative can jump at the finite endpoints.

These uniform inverse bounds also allow simultaneous heat removal and
fixed-anchor exhaustion, with the same area-shape limit. For a different
prescribed nonzero anchor variation, first retain its explicit homogeneous
Jacobi solution and boundary terms; this result does not change that
prescription. Tangential relabeling has its original endpoint term.

## Inputs and limits

Weighted actual-mean review SHA256
98946550dfe9b207cb2be1ec276f6e520e540e10e45c96a703b8b957ee812b5e.
Fixed-face review AE7 and its warning about full moving-cut data SHA256
f6fbecbdfab1bb09b72b705a5c46dc22f1c1049e1c7074335dd0a1df7ee4a3f1.
Original edge phase-space review E14--E16 SHA256
512dece9e45230caecaf4a44de338c85b64dbc8561e6895fdfe02ff7abd5bdf8.
This does not supply the quantum matter shape force, complete moving-cut
current, actual physical mean, replica derivative or entropy correction.
