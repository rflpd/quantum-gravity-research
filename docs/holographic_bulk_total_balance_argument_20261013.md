# Sourced balance for the total metric map on a finite wedge

This calculation uses the regulator-removed, actual-source representatives
h=h_part and H=h_comp. Its lower cutoff w EXCISES a finite spatial region;
it is not a redefinition of the preparation wall zeta or a computation
of the finite-heat source/reference functional. The distinction matters.
The fixed completion cutoff is1 over the finite wedge, with its transition
outside z>2R. No transition term lies in this particular test domain.

## Sources fixed by the Einstein operator

On unit AdS3,

    E1[f g]=-Hess(f)/2+g Box(f)/2-fg.

For Box F=3F and h=-C(Hess-g)F, C=3/sqrt2, Hess F is a Lie derivative,
so E1[h]=E1[C Fg]=h/2. With G=1,

    T_h=h/(16pi), T_H=T_h.

Since K is Killing, E1 commutes with Lie_K. Set A=Lie_K h,
B=Lie_K H, zeta=[K,gamma]. Then B=A+Lie_zeta g and

    T_B=A/(16pi), NOT B/(16pi).

The charge k_gamma(B) does use B as its metric tangent. The source
contraction uses A instead; otherwise the pure gauge part is incorrectly
treated as physical matter stress.

## Independent potential and boundary routes

For the repository convention omega_P(A,B)=delta_B theta(A)-delta_A theta(B),
variation of the full metric-dependent potential holds the OTHER covariant
tangent and its COORDINATE derivatives fixed. The determinant, inverse
metrics and connection all vary. TT conditions are not reimposed on the
varied metric. Centered finite differences implement this definition;
the surface route instead uses the independently calibrated deltaQ form.

At a general interior point K need not vanish. Second jets of both metric
perturbations and gamma are retained, derived from scalar derivatives
through order4. Setting K=0 before taking derivatives would incorrectly
reuse the earlier RT-only formulas away from RT. The new code tests
reduction to those earlier fields exactly on RT as a separate control.

Write M_v[h]=v_b T_h^ab epsilon_a. Bilinearity and the fixed-vector
sourced identity give

    omega_P(H,B)-omega_P(h,A)
      =-d k_zeta(h)+d k_gamma(B)-M_zeta[h]+M_gamma[B].

In coordinates with epsilon_tzx=-z^-3,
M_v[h]_zx=-z^-3 v_b T_h^tb. No additional normal sign is introduced.
The local test differentiates the charge combination spatially and
compares it to the independent potential variation plus source terms.

## Domain and all boundary signs

Let D={z>=w,x^2+z^2<=R^2}, a=sqrt(R^2-w^2), Yw=acosh(R/w),
with physical slice orientation -dz wedge dx. For positive coordinate
area measure, the full identity is

    -integral_D [omega_P(H,B)-omega_P(h,A)]_zx dz dx
       =integral_-Yw^Yw [k_zeta(h)-k_gamma(B)]_Y dY
        +integral_-a^a [-k_zeta(h)+k_gamma(B)]_x dx atz=w
        +integral_D [M_zeta[h]-M_gamma[B]]_zx dz dx.

RT runs in decreasing Y under the induced outward orientation; the bottom
runs in increasing x. Both faces are evaluated, not inferred from the
desired volume answer. There is no extra corner contribution to Stokes
for this smooth one-form on the finite piecewise-smooth domain. That does
not settle additional physical action/entropy corner prescriptions.

## Review and unchanged scientific ceiling

Internal analytic reviewer Planck,01a13584-b22d-7a53-a2e4-9adbbe0ff7b3,
independently confirmed source factors, first-versus-second source order,
all finite-domain signs and the fixed-covariant-tangent variation rule.
Read-only analytic review; no reviewer numerical execution or external
validation.

Agreement is a nontrivial implementation test of the bare-EH sourced gauge
identity. It does not select the physical mixed inverse merely because
the two representatives have equal sources. Boundary/source contacts,
homogeneous response, preparation conditions and inverse prescription
remain separate requirements. Nor does this finite-domain check prove
endpoint exhaustion, a full modular vertical contour, the matter-state
contribution or the complete order-G entropy reconstruction.
