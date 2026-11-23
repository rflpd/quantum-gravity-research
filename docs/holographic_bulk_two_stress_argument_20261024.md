# Two-stress source response for the fixed real scalar

2026-10-24. Prospective analytic calculation under the full reconstruction
goal. This supplies a separated Euclidean matter integrand and its topology
ledger. It does not select a gravitational inverse, continue the original
modular contour, renormalize its coincidence limits or evaluate entropy.
The preceding goal turn completed source-sampling documentation; this turn
returns to a missing physical input rather than refining that boundary value.

## Fixed fields and source derivatives

Keep canonical minimal mass m^2=-3/4, standard quantization D=3/2,
AdS radius one, and O=sqrt(2*pi) lim r^D phi. Use the original compact
cylinder source j(s)=exp[-s-1/s-1/(2-s)], 0<s<2, with angular measure
dphi/(2*pi), ket time tau=-(s+1/2), reflected bra tau=+(s+1/2).
The source operator at leading order is Q=:O^2:/sqrt(2).

First take two distinct boundary points b,c on opposite caps. Define the
normalized free expectation with weight exp[-a Q(b)-bpar Q(c)]. We use
bpar for the second amplitude to distinguish it from the boundary point.
The bulk stress is vacuum-normal-ordered in the same free reference.
All following identities are initially at separated bulk points X,Y,
away from source insertions. A common regulator is required before an
integrated gravitational contraction or source-supported Ward limit.

Let C(X,Y)=<phi(X)phi(Y)>_0, B_b(X)=<phi(X)O(b)>_0 and d_bc=<O(b)O(c)>_0.
Gaussian inverse differentiation gives

```
C_a(X,Y) = -sqrt(2) B_b(X) B_b(Y),
C_bpar(X,Y) = -sqrt(2) B_c(X) B_c(Y),
C_abpar(X,Y) = 2 d_bc [B_b(X)B_c(Y)+B_c(X)B_b(Y)].
```

The last quantity is the MIXED DERIVATIVE, with no extra Taylor factor.
The subtraction of vacuum Q only changes the normalization factor, so
it does not change this covariance response. These identities concern
the Gaussian scalar reference, not the unknown interacting bulk state.

## Explicit canonical-stress decomposition

At each point collect the jet vector v=(phi,partial_tau phi,partial_r phi,
partial_phi phi). Write :T_ab(X):=:v_X^T K_ab(X) v_X:, where K is symmetric
and comes from the canonical minimal stress, with no curvature improvement:

```
K_ab[0,0] = -g_ab m^2/2,
K_ab[i,j] = (delta_ai delta_bj+delta_aj delta_bi)/2
             -g_ab g^ij/2,        i,j in {tau,r,phi}.
```

Let u_b,u_c be the four jets of B_b,B_c at X, v_b,v_c their jets at Y,
and W=<v_X v_Y^T>_0. For chosen components set A=K_ab(X), B=K_cd(Y).
Then the normalized mixed source derivative is

```
M_ab,cd(X,Y;b,c)
 = partial_a partial_bpar < :T_ab(X): :T_cd(Y): > |0
 = M_mean + M_cross + M_line,

M_mean = 2[(u_b^T A u_b)(v_c^T B v_c)
             +(u_c^T A u_c)(v_b^T B v_b)],
M_cross = 8 (u_b^T A u_c)(v_b^T B v_c),
M_line = 8 d_bc [u_b^T A W B v_c+u_c^T A W B v_b].
```

Derivation: for a zero-mean real Gaussian field, the two-stress expectation
is the product of the two normal-ordered means plus
2 tr(A C_XY B C_YX). Differentiate the normalized covariance twice.
The product of first mean responses gives M_mean; C_a C_bpar gives
M_cross; C_0 C_abpar gives M_line. None is an additional adjustable term.

An independent Wick count uses eight labelled fields, two at each vertex
X,Y,b,c, and excludes all same-vertex contractions. There are 60 such
pairings. Four form <T_X T_Y><Q_b Q_c> and cancel through normalization.
The remaining 56 divide into 8 mean pairings, 16 crossed pairings and
32 line pairings. The Q_b Q_c normalization divides each by two.
For scalar quadratic probes A=B=1 this gives coefficients 2,2,8,8,8
on the five distinct covariance monomials. Canonical derivative vertices
follow by bilinearity; no Wick factorization of a connected interacting
four-point function is being made.

M_mean is captured by the product of source-induced mean stresses.
M_cross is a different scalar contraction and survives for ONE real scalar.
M_line contains a bulk scalar line W joining the stress vertices and a
direct boundary line d_bc. Once a graviton is contracted between X,Y,
it has the topology of a scalar self-energy correction. Fixing the physical
one-body dimension and two-point normalization does not permit deleting
this separated integrand: any cancellation requires the matched integrated
self-energy, seagull and counterterm prescription.

This topology partition does not assign the paper's Figure 4(a) by itself.
That figure also specifies Euclidean/Lorentzian vertex locations and the
original fold windows; the present calculation has Euclidean points only.

## Gravitational contraction and order ledger

For a covariant metric perturbation h_ab, variation of the Euclidean
minimal scalar action gives delta I_m=-1/2 integral sqrt(g) h_ab T^ab.
If a specified gauge/domain supplies the free metric covariance
<h_ab h_cd>=G D_abcd, Gaussian metric integration contributes formally

```
[G a bpar] log Z = (1/8) integral_X,Y D_abcd M^ab,cd
                  + seagull + counterterm + source/operator terms.
```

The plus sign is for log Z; W_eff=-log Z reverses it. D includes its full
kinetic normalization and may require gauge-fixed contour integration;
it is not assumed a positive Euclidean probability covariance. Indices,
volume factors and any tensor density convention must be matched before
using this expression. No substitution D=constant times the existing TT
inverse is licensed here. Disconnected vacuum normalization is already
subtracted in M, but gravitational tadpoles, quadratic metric vertices,
source metric dependence, interacting composite normalization and reference
renormalization are separate requirements.

The full pure-source lambda^2 expansion also has same-cap derivatives.
The cross-cap contribution alone is not that expansion, a replica derivative,
relative entropy or a complete missing-matter term. Its advantage is an
unambiguous free source gap: every boundary b,c separation is at least one
in Euclidean cylinder time. It can test the contraction ledger without
making an unproved source-coincidence subtraction.

## Actual kernels and local domain

For global Euclidean X=(tau,r,phi), metric diag(1+r^2,1/(1+r^2),r^2),

```
Z_XY=sqrt(1+r_X^2)sqrt(1+r_Y^2)cosh(tau_X-tau_Y)
        -r_X r_Y cos(phi_X-phi_Y),
d_XY=acosh Z_XY,
C(X,Y)=exp[-(D-1)d_XY]/[4*pi*sinh d_XY],
B_b(X)=[2(sqrt(1+r^2)cosh(tau-tau_b)-r cos(phi-phi_b))]^-D
          /sqrt(2*pi),
d_bc=[2(cosh(tau_b-tau_c)-cos(phi_b-phi_c))]^-D.
```

The normalization agrees with the project's canonical modes and boundary
extrapolate. At distinct points C solves the KG equation; the full Green
function has its coincidence delta, which must remain when deriving Ward
identities. The canonical bilinear stress made from two on-shell scalar
legs is conserved. Consequently all three displayed blocks are conserved
at X away from Y and sources; this is not a claim that their distributional
contact terms or boundary fluxes vanish.

At fixed separated bulk points within the preparation gap, both B and its
finite jets are smooth on the compact source supports. The gapped d_bc is
bounded. Thus the cross-cap source integrals exist by ordinary dominated
integration. This statement does not control X->Y, conformal boundary,
large modular boost, or the integrated metric kernel. Any useful next
calculation must retain those exclusions.

## Literature and existing-work position

The primary paper remains [2512.11754v2](https://arxiv.org/html/2512.11754v2),
revised 14 April 2026, checked 24 October 2026. Section 4.2 explicitly
retains other exchange diagrams for a single scalar and explains its
optional flavor suppression; the discussion after (4.73) leaves the matter
completion uncomputed. These statements motivate this ledger, not a claim
that our Gaussian identity is new. The local source/field normalization is
fixed by holographic_bulk_constraint_operator_review_20261004.md.
The present derivation must be independently challenged before any missing
matter production or claim about the selected diagram's physical value.
