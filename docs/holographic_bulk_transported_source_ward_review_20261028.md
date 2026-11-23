# Transported conserved source: finite-family Ward identity and tangent

2026-10-28. Independent sidecar; only this new file owned; no agents.
Started20:14:32UTC, allowance60%; own45s watcher68152 confirmed live.
Partial checkpoint20:21, physics stop20:26. Current421 checkpoint/results,
source-vertex equations5--9 and the original interior Ward derivation read.

## SW1. One common chart and the actual source

Use ONLY the normalized target Poincare chart Y=(U,X,Y), U>0, with
g_1=U^-2 delta and m^2=-3/4. Hatted quantities below live in this chart.
The original fixed-label FG source is F=tau(z)f_c(x,y), C=sqrt(2pi), and
the reviewed embedding Psi_n has target radial component U and flat J_n.

    Fhat_n=[F sqrt(U/z)/J_n] composed with Psi_n^-1,
    Ohat_n=C int d3Y Fhat_n(Y) phi(Y)/sqrt(U),
    Lhat_n=<phi Ohat_n>=C sqrt(U) G_D Fhat_n,
    jhat_n=(Box_g1-m^2)Lhat_n=-C U^(5/2) Fhat_n.       (SW1)

The last sign uses -Delta_flat G_D=Id and the exact identity
(Box_g1+3/4)(sqrt(U)p)=U^(5/2)Delta_flat p.
The target metric, volume, covariant derivative and field realization are
fixed while n varies. Fhat_n has the actual nonzero bottom source trace;
normalizable Lhat_n has the inherited Dirichlet behavior. The original
radial source, same-center pair, reflected bank and fixed C0 are unchanged.

SW1 describes the source AT the background. For a local metric variation
k_AB, its geodesic operator still varies: Fhat_n is not held artificially
fixed as a metric-independent external smear. The transformed boundary
representative/anchors are fixed at that n under boundary-trivial tests.

## SW2. Define the preparation tensor by the genuine metric row

Let C_n^{ab}(p) be the finite-FG scalar-closed coordinate density from MM8,
with the single mixed coefficient split equally into ab and ba slots.
For a FIXED target covariant test k, h_n=Psi_n^*k. Define

    Dhat_n(Y)=[J_n^-1 DPsi_n C_n DPsi_n^T]_(p=Psi_n^-1 Y),
    Ahat_n[k]=int d3Y Dhat_n^{AB}k_AB
            =-(1/2)int dV_g1 Phat_n^{AB}k_AB,
    Phat_n^{AB}=-2 U^3 Dhat_n^{AB},
    Phat_n,AB=-2 U^-1 Dhat_n^{AB} (flat matrix index identification). (SW2)

This is the transported ACTUAL metric dependence of the original operator.
It is not the old U,V,W preparation formula evaluated with Fhat_n substituted.
The latter would redefine the radial anchors in the target chart. At n=1,
SW2 reduces to the old -<P_cc,k>/2, including both rows/sqrt(2) and mixed slots.

At1, Psi_1=Id and W=dot Psi_1. In fixed target coordinates,

    dot Dhat=dot C-partial_A(W^A C)+(DW)C+C(DW)^T,
    dot Phat_AB=-2 U^-1 dot Dhat^{AB}.                 (SW3)

Dot C is the fixed-original-coordinate coefficient derivative already
proved, including scalar-leg and gamma-inverse terms. The other terms
transport the metric argument, both indices and the density Jacobian.
Equivalently dot Ahat[k]=dot A_FG[k]+A_1[Lie_W k]. Thus fixed target k
induces dot h=Lie_W k in the FG chart. For a genuinely moving target k_n,
add A_1[dot k]. Omitting this distinction changes the desired tangent.

## SW3. Exact finite-family preparation Ward identity

Let v be a smooth compactly supported target vector field, or an admissible
boundary-trivial field with all inherited face terms controlled. At each n
the FG defining-coordinate variation pushes forward to v for k=Lie_v g_1;
the inverse embedding moves by -v in the target. Equivalently,
geodesic-operator covariance implies

    delta_g Ohat_n[Lie_v g_1]+delta_phi Ohat_n[Lie_v phi]=0.

Write mu_n=C Fhat_n/sqrt(U) as a FLAT coordinate density. Since
mu_n/sqrt(g_1)=-jhat_n, closing the original two scalar slots gives

    Ahat_n[Lie_v g_1]
      =-sqrt(2) int d3Y mu_n v^a partial_a Lhat_n
      =+sqrt(2) int dV jhat_n v^a partial_a Lhat_n.

But SW2 and symmetry also give
Ahat_n[Lie_v g_1]=-int dV Phat_n^{ab}nabla_a v_b
                 =int dV (nabla_a Phat_n^{ab})v_b.
Therefore, as an interior distributional identity,

    nabla^a Phat_n,ab=sqrt(2) jhat_n partial_b Lhat_n.  (SW4)

The metric row sign, two-row factor and inhomogeneous source sign are all
fixed here; no conservation ansatz or adjustable improvement was used.
Fixed C0 contributes zero direct variation. No separate conditional
scalar normalization or centering subtraction is inserted into SW4.

## SW4. Full source and its fixed-background tangent

For S_ab(F,G)=partial_(a F partial_b)G
-g_ab[(grad F).(grad G)+m^2 F G]/2, direct differentiation gives

    nabla^a S_ab(F,G)
      =[(Box-m^2)F partial_b G+(Box-m^2)G partial_b F]/2.

Hence the ACTUAL full action-source tensor and its tangent are

    That_n=-sqrt(2) S(Lhat_n,Lhat_n)+Phat_n,
    nabla^a That_n,ab=0,
    dot Lhat=C sqrt(U)G_D dot Fhat, dot jhat=-C U^(5/2)dot Fhat,
    dot That=-2sqrt(2)S(Lhat,dot Lhat)+dot Phat,
    nabla^a dot Phat_ab=sqrt(2)[dot jhat partial_b Lhat
                                        +jhat partial_b dot Lhat],
    nabla^a dot That_ab=0.                            (SW5)

There is no connection/metric derivative in SW5 because g_1 is fixed.
Such terms WOULD be required if differentiating components in varying FG g_n.
The minimal scalar action is unchanged; using the flat Dirichlet potential
does not replace its stress by a conformally improved stress.

## SW5. Explicit conversion from the421 common-cut density

The421 tensor is expressed in the common relative-cut chart. Let I_n map
common-cut Poincare coordinates to the normalized target, so
Psi_hat,n=I_n Psi_old,n, I_n=D_(1/n) R_delta^a,
delta=pi(1-1/n). Its target Killing velocity at1 is

    K_iso=-Dilation+pi K_mod,E, kappa=K_iso^U/U=-1+pi Y/a,
    K_mod,E=(XY/a)partial_X+(a^2+Y^2-X^2-U^2)/(2a)partial_Y
                                      +(UY/a)partial_U.

Once the421 optical/frame density is converted back to its physical
covariant tensor in COMMON-cut Poincare coordinates, the exact dictionary is

    P_com,n=I_n^* Phat_n, T_com,n=I_n^* That_n,
    L_com,n=I_n^* Lhat_n, j_com,n=I_n^* jhat_n,
    dot Phat=dot P_com-Lie_Kiso P_0,
    dot That=dot T_com-Lie_Kiso T_0,
    dot Lhat=dot L_com-K_iso.partial L_0.              (SW6)

All tensors here are covariant; applying the formula to an unconverted
coordinate density would omit its weight/frame factors. Alternatively SW2--3
compute the normalized-chart derivative directly and require no optical
conversion. These are equivalent routes, not extra terms to add together.

For scalar source coefficients the corresponding density factor is

    F_com,n(X)=lambda_I(X)^(5/2) Fhat_n(I_n X),
    lambda_I=U(I_n X)/U(X), det DI_n=lambda_I^3,
    dot F_com=dot Fhat+K_iso.partial F+(5/2)kappa F.   (SW7)

This follows directly from d3Y and phi/sqrt(U), and makes j_com=I_n^*jhat
exactly. Since div_flat K_iso=3kappa, the added term is minus the source
transport generator A_Kiso F. It converts the normalized velocity to the
old unwrapped velocity once, without a second period/source correction.
Both source banks share this ONE isometry. The target interval a/n and
Euclidean cut delta remain explicit; they are not silently fixed at a,0.
An isometry commutes with divergence, so both chart versions of SW4--5
are equivalent only when this dictionary is applied to ALL terms.

## SW6. Contacts, continuum limits and the exact remaining domain

The Ward argument is an operator-functional identity before the scalar
expectation. The scalar action variation gives
delta_g<Q>=(1/2)<sqrt(2)S(L,L),k>+A[k]=-(1/2)<T,k>.
Thus T is the FULL action-source vertex; its connected one-metric insertion
has the opposite source-response sign. No inverse on P or the bare stress
alone is licensed. Minimal-action and two direct geodesic terms occur once.

The normal-normal covariance's radial delta contact is already present in
the original tau/Dirichlet representation, equivalently in the original
w-weighted normal derivatives. It must be transported with the same field
and source. C0 contains its original fixed value and has zero derivative;
this does not delete the contact in the changing ACTUAL covariance.
The scalar expectation here is not the Frechet-centered modular row.
Replacing fixed C0 by the actual metric-dependent covariance would change Q
and remove this source. The modular trace-centering term belongs to that
separate functional and is not a counterterm in the local Ward tensor.

An arbitrary fixed angular/spectral projection need not preserve continuum
diffeomorphism Ward identities. For an exact cutoff statement use the common
covariant/transported regulator including its action, source and face/contact
variations. If its regulated Green operator has a projected delta, one cannot
replace that delta by the continuum source while retaining the projected leg.
Any resulting defect must be kept until a compatible limit is established.

For the ACTUAL smeared continuum family, no such replacement is necessary:
the accepted normalized-source horizontal weighted secant controls G_D F_n
and its first derivatives locally by the integrable first kernel gradient.
Thus Lhat_n and their n secants converge in C1 on interior compact sets;
jhat_n and secants converge locally continuously. The original coefficient
secant plus SW2's smooth normalized map gives Phat_n's secant in C0 locally.
Products in S(L,dot L) therefore converge locally, and differentiating SW4
against a compact v is justified by uniform convergence in its weak pairing.
SW5 is an ACTUAL interior distributional Ward tangent, not just formal algebra.

At R and the cap joins the actual matching/flatness of the original source
and tail densities is retained under pushforward. At the bottom the source
is not zero-extended, and no artificial wall/contact is added. For compact
interior v all boundary fluxes vanish by support. A compact horizontal test
reaching U=0 can also use the standard boundary-trivial conditions
v^U=o(U), v^i=o(1): the normalized map and coefficient powers give
Phat_UU=O(1), Phat_Ui=O(U), Phat_ij=O(U^2), with Gaussian horizontal
envelopes. Its lower-face flux is proportional to U^-1 Phat_Ub v^b and
then vanishes. Larger classes of vector fields require their actual flux
estimates; a finite box never authorizes dropping its face terms.

## SW7. Original component check and scope of the conserved tangent

At n=1 use B0=Czz/z, Bi=Czi/z^2 and Pzz=-2B0, Pzi=-z Bi, Pij=0.
For ANY symmetric covariant tensor in g_1 the divergence is

    nabla^a P_ab=z^2 partial_a P_ab-z P_zb
                                      +z delta_bz tr_flat(P).

The exact tails have B0_z=-(z/2)(Ar+partial_i Bi), Bi_z=-Ai. Substitution
therefore gives (div P)_z=z^3 Ar, (div P)_i=z^3 Ai. With
Ar=-sqrt(2)C tau f(q_z+q/(2z)), Ai=-sqrt(2)C tau f q_i,
L=sqrt(z)q and j=-C z^(5/2)tau f, these are exactly sqrt(2)j dL.
This independent component calculation fixes the original sign and mixed
factor without relying solely on the covariance argument.

In-memory symbolic checks with two ARBITRARY scalar functions verify all
three components of the polarized S divergence and the conformal radial
field-factor identity in SW1: all four residuals vanish identically.
No auxiliary script, data report or new source profile was written.

ACCEPT the candidate full conserved-source tangent in the NORMALIZED target
chart, with P defined by SW2 and its derivative by SW3 or equivalently SW6.
Reject substituting Fhat_n into the old radial P formula, mixing the421
common-cut dot P with normalized dot L, or omitting a moving test's tensor
transport. Those operations are not the finite family audited here.

This proves a scalar-closed EUCLIDEAN source/action Ward identity and its
local distributional derivative. It does not qualify a gravitational inverse
on T_n or dot T in a new global norm, interchange its derivative with an
inverse, differentiate the prepared b-cap, or supply the physical ordered
E/L kernel. Stress extends outside the preparation collar; the Gaussian
preparation tangent alone is not a theorem about the full stress tail.
In the common-cut chart the moving Mobius map also changes infinity, so
old uniform Gaussian source domains cannot be inferred just from its tangent.
Keep the scalar minimal-action, source, state/normalization, window/word and
surface/constraint contacts distinct until their actual ordered attachment.

## Read receipt and closeout

Exact frozen reads: source-vertex review, including equations5--9,
`dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691`;
original interior-normal results/Ward,
`89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a`;
current421 transported-row results,
`39f7bed0e6e9beca69775691e23ad31c65414d79895028b285855a0fed6b4eb8`.
The finite normalized-source formula and map were also read in FN1--5.
The common/normalized chart dictionary was independently checked against
the parent's supplied convention; no unseen parent Ward draft is approved.

Core SW1--4 saved20:17:15; chart/contact/weak-tangent argument saved20:19:54,
before the20:21 checkpoint. Physics stopped20:23:34, before20:26.
Direct guards20:14:32,20:16:13,20:18:11,20:19:54,20:20:38,20:21:37,
20:23:06 all stayed below120seconds apart. Last direct allowance59%.
Own45s watcher68152 was confirmed and inspected through20:23:00, then
stopped20:23:34, exit130. No agents or calculation sessions remain.
Only this new review file was written; frozen files remain unchanged.
