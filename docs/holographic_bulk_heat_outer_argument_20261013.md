# Regulated outer metric: coordinate tail and infrared behavior

This addresses boundary/global selection rather than repeating a local
Einstein residual. It uses the declared finite-wall heat-smoothed source,
not the asymptotic unsmoothed h_part. G=1 below; restore G by multiplying
all metric coefficients. This is not yet a proof of global gauge
admissibility or a physical state/entropy identification.

## Canonical source and fixed-wall initial data

Use Fourier convention fhat(P)=integral exp(-iP.x)f(x)d2x. Orient P=(p,0),
k=u+P/2,l=u-P/2, r=|k|,s=|l|,Q=r+s,d=k.l and
E=exp[-ell^2*(u^2+p^2/4)]. Suppress the measure d2u/(2pi)^2, source
Jhat(P) and loop integral while displaying a single integrand. The
positive-action source tangent gives the canonical minimal stress

    T_ij(z)=-2pi*z/sqrt(2) * E*exp[-Q(z-zeta)] *
       [k_i*l_j+k_j*l_i-delta_ij*(rs+d-Q/(2z)-1/(2z^2))].

This follows from the smoothed leg sqrt(2pi*z)*exp[-r(z-zeta)] and its
normal derivative (1/(2z)-r) times that leg. It is the same scalar and
heat prescription as the saved finite-wall stress, not conformal improvement.

For compact metric q_ij with q(zeta)=0 and Pi=q'(zeta), impose BOTH
wall constraints: tr Pi=-16pi*zeta*Tzz and div Pi-grad tr Pi=16pi*Tzi.
For nonzero real P these determine the symmetric tensor uniquely. A
global decaying class rules out the previously discussed polynomial
zero-mode additions. This is boundary-constraint selection only.

Let C=16pi^2/sqrt(2), D=rs-d=p^2*(1/2-2u_L^2/Q^2),
F=(r*l_L-s*k_L)/p=2u_L^2/Q-Q/2. Before the loop integral,

    Pi_LL/(2*C*E)=1/2-zeta*Q/2+zeta^2*D-zeta*F,
    Pi_TT/(2*C*E)=1/2+zeta*F.

The transverse off-diagonal integral vanishes by reflection. It must be
retained before angular averaging if checking individual unsymmetrized
tensor components. These finite smoothed constraints, not the singular
source-separated I4 formula, are used throughout.

## Outer radial coefficients

With S=16pi*(I tr T-T), radial evolution gives

    q(z)=z^2*C2+C0+R(z),
    C2=Pi/(2*zeta)+(1/2)integral_zeta^infinity S(t)/t dt,
    C0=-zeta*Pi/2-(1/2)integral_zeta^infinity t*S(t) dt.

The apparently nonpolynomial primitive cancels exactly:

    integral_zeta^infinity exp[-Q(t-zeta)]*(Q/(2t)+1/(2t^2))dt
       =1/(2*zeta).

Write B_ij=delta_ij*(d-rs)-(k_i*l_j+k_j*l_i). The exact remainder integrand is

    R_ij(z)=-C*E*exp[-Q(z-zeta)] *
                [B_ij*(2z/Q^2+2/Q^3)+delta_ij/Q].

The initial constraint and radial integral independently give

    C2_TT=C2_LT=0, C0_TT=-2*sigma, C2_LL=p^2*sigma,
    sigma=C*integral d2u/(2pi)^2 E *
                [zeta*(1/2-2u_L^2/Q^2)-2u_L^2/Q^3].

These identities can be verified before loop integration. At fixed p>0,
Q>=p gives exponential remainder decay with polynomial prefactors. This
is NOT uniform as p approaches zero. Tests compare the radial primitives
against direct radial quadrature, not just rearranged saved coefficients.

For the actual compact preparation, multiply each mode by Jhat(P), with
both reflected supports and their original weights. The production report
checks four actual-source Fourier weights and their quadrature refinement.
It does not replace the localized preparation by a single plane wave.
It also does not yet perform the complete inverse transform.

## The growing piece is a vacuum Lie derivative

On the background, the radial-gauge vector

    xi^z=z*sigma(x), xi^i=epsilon_i(x)-z^2*partial_i sigma(x)/2

has compact tangential Lie derivative

    z^2 (Lie_xi g)_ij=-2sigma*delta_ij
                      +partial_i epsilon_j+partial_j epsilon_i
                      -z^2 partial_i partial_j sigma.

For each nonzero Fourier mode choose

    epsilon_L=(C0_LL+2sigma)/(2ip), epsilon_T=C0_LT/(ip).

This reproduces z^2*C2+C0 exactly. An independent symbolic Lie derivative
checks the radial and tangential components. Thus coordinate growth alone
does not establish a physical curvature singularity. Conversely, this
identity does NOT authorize discarding the term as a globally proper gauge
transformation. Its behavior at all ends, boundary charges, and admissible
smoothness class must be checked. Interpolating the vector to vanish at
the wall proves neither of those global properties.

## Small-momentum coefficient, not a uniform horizon theorem

At fixed zeta,ell>0, Gaussian domination and local integrability of 1/|u|
give the exact continuous scalar limit

    sigma(0)=pi/sqrt(2)*(zeta/ell^2-sqrt(pi)/(2ell)).

The leading nonanalytic terms, independently predicted before the infrared
production run, are

    sigma(p)-sigma(0) = 3pi^2*|p|/(16sqrt(2))+o(|p|),
    C0_LL-C0_TT = 9pi^2*|p|/(16sqrt(2))+o(|p|).

To derive them, isolate u of order p and use elliptic coordinates
u_L=(p/2)cosh(mu)cos(nu), u_T=(p/2)sinh(mu)sin(nu), Q=p*cosh(mu).
The Jacobian is p^2*(sinh(mu)^2+sin(nu)^2)/4. The leading sigma integrand
is -2u_L^2/Q^3. After nu integration it is

    -pi*p/8 * [cosh(mu)-(3/4)sech(mu)].

Subtract the corresponding zero-momentum linear large-radius term.
The remaining integral is 3pi^2*p/64 before loop-measure normalization.
For Delta=C0_LL-C0_TT, the leading integrand is
2*(-2u^2*cos(2theta)+p^2/2)/Q^3. Its angular integral is

    3pi*p/16 * cosh(2mu)/cosh(mu)^3.

Using integral sech(mu)=pi/2 and integral sech(mu)^3=pi/4 gives
9pi^2*p/64. Multiplication by C/(2pi)^2 gives the stated coefficients.
At fixed regulators the omitted wall-dependent terms are at most of
order p^2*log(1/p) locally; the smooth Gaussian corrections do not change
the linear terms. An elliptic cutoff and a circular cutoff have radius
differences O(p^2/R), so their leading linear subtraction has no O(p)
difference as R grows. This qualification is needed because an angular
zero-mean ultraviolet term is not absolutely integrable before subtraction.

For the leading singular pieces, subtracting their p=0 integrands first
leaves O(p^2/|u|^3) at |u| much larger than p. After u=p*v the difference
is absolutely integrable, so dominated convergence permits replacing the
Gaussian by1 for the linear coefficient. The heat prefactor changes it
only at O(p^2). Wall corrections are bounded by constants times
min(1,p^2/|u|^2), giving O(p^2[1+|log(p*ell)|]) at fixed regulators;
the remaining wall terms are O(p^2). These estimates justify o(p), not
a uniform theorem while ell or zeta also tend to zero.

The infrared script performs the zero-momentum and angular-zero-mean
subtractions inside the integral and retains the heat prefactor difference
with expm1. It compares against the frozen direct coefficients at moderate
p, then tests the predicted slopes at smaller p and changed regulators.
It does not fit either slope.

In particular epsilon_L tends to 9pi^2/(32i*sqrt(2)) as p goes to0 from
above for the unit mode. For a localized source its vector form includes
P_i/|P| and Jhat(P), so it is bounded but direction-dependent at P=0.
Boundedness is not analyticity or proof of a globally smooth gauge field.
The |P| approximately1/z modes remain relevant to the inverse transform.

## Remaining physical gate

Analyze the inverse transform, its low-momentum contribution and the
gauge vector in an atlas covering the asymptotic ends, with boundary
charges retained. Then establish whether the finite-wall heat metric has
an admissible globally regular representative in the physical state.
Use that selected family for the common-regulator weak boundary-layer
comparison, not merely the already solved radial constraint system.
The state dictionary, interacting normalization, published modular/QES
surface term and complete unfitted entropy correction remain unfinished.

Internal reviewer Hilbert independently confirmed both the outer
coefficient derivation and the two infrared coefficients, including the
subtraction-domain estimate and dominated-convergence argument. It did
not inspect the new implementation or rerun production. This is internal
AI analytic review, not external validation or a novelty claim.
