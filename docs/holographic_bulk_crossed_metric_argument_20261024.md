# Full crossed-source Einstein response in geodesic coordinates

2026-10-24. Prospective analytic construction before the new numerical
pilot. The preceding goal turn completed provenance and result records for
the scalar trace pilot; it did not complete a physical metric or entropy.
The subsequent separate trace review accepts its identities and identifies
a genuine regulator distinction: a full-space response paired over a cut
region is not a covariance with both vertices restricted to that region.
That distinction is retained throughout this calculation.

## Source and regular symmetric solution

Keep unit-radius Euclidean AdS3, canonical minimal mass squared -3/4,
Delta=D=3/2, and E[h]=8 pi G S. For distinct boundary points b,c, let
R=|b-c| and C=R^(-3)/(2 pi). Cylindrical coordinates about their joining
geodesic give

```
ds^2 = A d eta^2 + dr^2/A + r^2 d phi^2,  A=1+r^2,
B_b = sqrt(C) exp(-D eta) A^(-D/2),
B_c = sqrt(C) exp(+D eta) A^(-D/2),
F = B_b B_c = C A^(-3/2).
```

The canonical polarized stress S(u,v)=partial_(a u partial_b) v
-g_ab[(grad u).(grad v)+m^2 uv]/2 is diagonal and independent of eta,phi:

```
S_etaeta = -(3/4) A F,
S_rr = (3/2) F/A,
S_phiphi = r^2 F[-3/4+9/(4A)],
tr S = 9F/(4A).
```

This stress is half the Euclidean continuation of the normalized primary
one-particle stress, multiplied by R^(-3). This is a statement about a
polarized source, not an identification of the pure double-trace state
with the affine primary/vacuum mixture.

Use diagonal areal gauge, with phi period 2 pi, and write the first-order
response as ds^2=(A+a) exp(2 beta) d eta^2+dr^2/(A+a)+r^2 dphi^2.
Euclidean radial constraints are

```
a' = 16 pi G r S_etaeta/A,
beta' = 8 pi G r[S_rr-S_etaeta/A^2].
```

Regular axis a(0)=0 and the fixed boundary clock beta(infinity)=0 give

```
a = -12 pi G C[1-A^(-1/2)],
beta = -6 pi G C A^(-3/2),
h_etaeta = a+2A beta = -12 pi G C,
h_rr = -a/A^2 = 12 pi G C[1-A^(-1/2)]/A^2,
h_phiphi = 0.
```

The remaining angular Einstein equation must be checked, not assumed
from the two constraints. At r=0, h_rr=O(r^2), so there is no conical
defect at fixed phi period. A homogeneous mass constant would change
that condition; a lapse constant would change the fixed boundary clock.
These conditions give uniqueness within this diagonal symmetric ansatz.
They do not prove equality to the original regulated graviton covariance,
exclude all globally allowed gauge/edge data, or supply the modular state.

## Poincare expression and a boundary Ward check

For g=z^(-2)(dz^2+dx^2+dy^2), put D_b=z^2+|x-b|^2 and similarly D_c.
The invariant coordinate functions are

```
A = D_b D_c/(R^2 z^2) >= 1,
eta = (1/2) log(D_b/D_c),
h = -12 pi G C d eta^2
    + [3 pi G C/(A^(5/2)(sqrt(A)+1))] dA^2.
```

The radial coefficient is regular at A=1; the apparent r^(-2) from
dr=dA/(2r) has cancelled. This expression can be tested directly against
canonical stresses from the Poincare kernels, without importing the
radial constraints into the curvature operator.

Away from b,c on the conformal boundary define
v_i=partial_i log(|x-b|/|x-c|), k=12 pi G C. Then
h_zz -> k |v|^2, h_ij -> -k v_i v_j, and h_zi=O(z).
A leading radial gauge shift xi^z=-k |v|^2 z^3/4 gives the tangential
Fefferman--Graham coefficient

```
g_(2)ij = -k[v_i v_j-delta_ij |v|^2/2].
```

It is traceless and conserved away from the insertions because the
potential defining v is harmonic there. With the primary convention
T_holo,ij=g_(2)ij/(8 pi G) and holomorphic T(w)=-2 pi T_holo,ww,
the normalized two-external-leg response uses 2h/d_bc, d_bc=R^(-3).
It predicts

```
<T(w) O(b) O(c)>/<O(b) O(c)>
 = (D/2) (b-c)^2/[(w-b)^2(w-c)^2].
```

This supplies a normalization and boundary-condition check, not a proof
of a fully regulated generating functional. Distributional Ward contacts
at the insertions and the action's boundary/source terms remain separate.

## One-sided pairing and two independent integral representations

Define B_epsilon=integral_(z>=epsilon) S_bc:h_bc, where h_bc is the
full-H3 solution above. Do not replace this by a symmetric double-cutoff
exchange. Direct contraction gives

```
S:h/G = 9 pi C^2 A^(-5/2)[3-2 A^(-1/2)],
integral_0^infinity 2 pi r dr S:h = 9 pi^2 G C^2.
```

For b=(-R/2,0),c=(R/2,0), let delta=epsilon/R and K=1/(2delta).
A Poincare embedding is z=R/[2(sqrt(A)cosh(eta)+r cos(phi))].
At fixed r,phi the allowed eta length is

```
ell_eta = 2 arcosh[(K-r cos(phi))/sqrt(A)]
```

when its argument exceeds 1, and zero otherwise. Setting u=A^(-1/2),

```
R^6 B_epsilon/G = (9/(4 pi)) integral_0^1 du u^2(3-2u)
 integral_0^(2pi) dphi ell_eta,
ell_eta=2 arcosh[K u-sqrt(1-u^2)cos(phi)]_+.
```

An independent Poincare/Feynman representation uses
J_p=integral_(z>=epsilon) A^(-p) dvol:

```
J_p = pi Gamma(2p-1)/(2 Gamma(p)^2)
      integral_0^1 dt B_(w/(delta^2+w))(p,p-1)/w,
w=t(1-t),
R^6 B_epsilon/G = (9/(4 pi))[3 J_(5/2)-2 J_3].
```

Here B_x is the incomplete beta integral. At fixed u>0,
ell_eta=2 log(1/delta)+2 log u+o(1), uniformly in phi.
The weighted u=O(delta) endpoint contributes a vanishing remainder;
on its complement the angle-averaged first-order term cancels and the
second-order remainder is integrable with u^2(3-2u). Thus

```
R^6 B_epsilon/G = (9/2) log(1/delta)-15/8+o(1),
2 B_epsilon/G = R^(-6)[9 log(R/epsilon)-15/4+o(1)].
```

The constants follow from integral_0^1(3u^2-2u^3)du=1/2 and
integral_0^1(3u^2-2u^3)log(u)du=-5/24. They are derived from this
metric and this cutoff, not fitted to a known boundary coefficient.
The independent review should challenge the asymptotic interchange.

The same compact-source projection as the trace pilot then predicts

```
W_cross,metric/G = 9 N log(1/epsilon)+9L-(15/4)N+o(1),
```

for the specified one-sided convention only. Reuse its saved N,L and
uniform source-separation bounds; a new source quadrature is unnecessary.
The logarithm is compatible with the already known minimal-theory
binding coefficient -9/2 if interpreted as the complete renormalized
two-point logarithm. This pilot does NOT establish that interpretation:
other sectors, action endpoints and the common regulator are unfinished.
No entropy is inferred from this agreement.

## Scope of progress

This seeks a full local sourced Einstein response, extending the previous
scalar trace representative. It is a necessary physical input, not the
published selected diagram, a reciprocal covariance, the entire four-point
amplitude, a renormalized composite two-point function or quantum entropy.
The source remains canonical and no new quartic coupling is introduced.
The actual original-state modular volume AND surface requirement, all
source/contact/edge terms and the unfitted complete entropy sum remain open.
The broader approved strategy comparison is also unfinished.
