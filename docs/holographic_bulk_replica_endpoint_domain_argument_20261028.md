# Replica derivative of the endpoint preparation tensor on the actual cap

2026-10-28. Parent argument under a separate coordinate/pairing challenge.
Fixed minimally coupled scalar, fixed optical background and original
source labels. Only the scalar replica-period derivative of the P SLOT
is studied. Metric covariance, modular window, geometry, density and
cut derivatives are retained separately. No full replica entropy claim.

## RD1. Smooth differentiated optical leg, including the closed boundary

Use S1--9 of the
[sewing argument](holographic_bulk_scalar_replica_sewing_derivative_20261028.md).
Let gamma=theta_g>0, beta=2pi, I=[gamma,beta-gamma] and
Iplus=[gamma/2,beta-gamma/2]. The original source angles theta' lie
in I, and their optical spatial support lies in one closed rectangle C.
For |n-1|<=gamma/(2beta), theta in Iplus and theta' in I, write
delta=theta-theta'. The exact differentiated multiplier is

```text
d_n(p,delta)=partial_n C_n
           =-beta cosh(p delta)/(4 sinh^2(beta n p/2)). (RD1)
```

Its angular dependence is cosh(p delta), without an absolute-value
cusp. The n-independent vacuum covariance term has disappeared.
The margin beta n-|delta| is at least gamma. For j=0,1 and every
finite angular derivative k, the multipliers partial_n^j partial_delta^k
d_n have bounds C_k p^-2 on0<p<=1 and C_k(1+p)^(k+j)exp(-gamma p)
on p>=1, uniformly in n and angles in these ranges. Using the worst
infrared power for all k is sufficient; some derivatives are better.

Define the differentiated optical leg by the SAME original source:

```text
Udot_c,n(theta)=int_I dtheta' d_n(h,theta-theta') Q_c,theta'. (RD2)
```

At low frequency use the actual local Dirichlet spectral kernel, not
a global h^-2 norm. On a larger CLOSED observation rectangle Bplus,
every required spatial derivative of e_p^D(X,Y) is O(p^2), uniformly
for Y in C. The explicit reflected cosh-distance formula in IR2--5
extends smoothly across v=0. Its product with RD1 is bounded at p=0.
The omitted band below mu therefore has local C^k error bounded by
C_k mu int_I ||Q_c,theta'||_2 dtheta'. Oddness in v is retained.

For high frequency, spectral calculus on the full optical H2 applied
to the normalized odd extension of Q gives arbitrary finite elliptic
Sobolev regularity: every power of1+h^2 times the multiplier is bounded.
Local elliptic regularity and the two-dimensional Sobolev embedding
then give C^k control on Bplus. The odd extension is an L2 input;
it need not have the forbidden nonzero-boundary H_D^(1/2) regularity.
For high-frequency cutoff Lambda the same argument bounds the C^k
tail by C_k exp(-gamma Lambda/2) int_I ||Q_c,theta'||_2 dtheta'.
All finite powers are absorbed in the remaining half exponential.

Angular differentiation acts on the multiplier with theta' fixed,
not on the possibly only weakly regular angular source. Minkowski
and angular Cauchy--Schwarz give, for each finite k needed here,

```text
||Udot_c,n||_C^k(Iplus x Bplus)
 +||partial_n Udot_c,n||_C^k(Iplus x Bplus)
 <= C_k sqrt(beta I0(c)).                              (RD3)
```

This is local C^k regularity, not a claim that the low-frequency field
is globally L2. The constants are uniform in original compact centers.
The same bounds hold for differences of the actual source data.

## RD2. Difference quotients and the missing physical boundary factors

At finite common regulators, let
V_c,n=(U_c,n-U_c,1)/(n-1), where U_c,n is the original optical scalar
leg computed with C_n and the unchanged source. The identical vacuum
term cancels exactly. The fundamental theorem of calculus and RD3
give the continuum local statement

```text
V_c,n=int_0^1 Udot_c,1+s(n-1) ds,
||V_c,n-Udot_c,1||_C^3 <= C |n-1| sqrt(beta I0(c)).     (RD4)
```

Both frequency cutoffs converge in the same C^3 topology before or
after this n derivative. There is no assertion of arbitrary smoothness
for U_c,1 itself, which still contains the vacuum coincidence term.

For any of these odd C^3 fields U, write U=sinh(v) A. The identity
U(v)/v=int_0^1 partial_v U(sv)ds and the smooth even factor v/sinh(v)
bound A in C^2 on a slightly smaller closed rectangle by the C^3 norm
of U. This includes angular and transverse derivatives. The quotient
is an even smooth function at v=0; no new boundary datum is chosen.

In the original Euclidean coordinates put
P_geom=(a^2-x^2-y^2-z^2)^2+4a^2y^2. Since
sinh(v)=2az/sqrt(P_geom) and the physical scalar is N^-1/2 U,

```text
dot L=(sinh v)^(3/2) A,
dot psi=dot L/sqrt(z)=z (2a)^(3/2) P_geom^(-3/4) A.    (RD5)
```

It is essential to retain the extra odd factor U=O(v). Merely bounding
U without its vanishing trace would give a different radial power.
RD5 applies identically to the secant-minus-derivative error in RD4.

## RD3. Original coordinate source and direct pairing

The required coordinate-pullback estimate is independently challenged
in the companion review. Its inputs are explicit: on |y|>=g,0<z<=R,
P_geom>=4a^2g^2; v=asinh(2az/sqrt(P_geom));
u=atanh[2ax/(a^2+x^2+y^2+z^2)]; theta is the original argument of
a^2-x^2-y^2-z^2+2iay, with each reflected bank kept in its own branch.
The optical image is in the same closed rectangle and angle gap.
All coordinate derivatives through order2 have at most polynomial
growth in |X|. Applied to RD5 this yields finite polynomial bounds

```text
|partial_X^alpha dot psi| <= C z (1+|X|)^M, |alpha|<=2,
|partial_z dot psi| <= C (1+|X|)^M.                   (RD6)
```

Use the ORIGINAL U,V,W radial moments of the endpoint source review,
now applied linearly to dot psi. The fixed C2 weight supplies bounded
w' on the finite radial interval; w(0) is not discarded. The finite
moments and their required X derivatives have polynomial bounds.
The explicit f_c and its first derivatives in the P formula supply
a common Gaussian envelope E(X), after polynomial absorption:

```text
|dot P_zz|+z^-1|dot P_zi| <= C E(X), dot P_ij=0.       (RD7)
```

Both mixed slots and both endpoint rows retain their original factors.
The upper-radius moments vanish at R, so no new upper face source is
generated. The lower radial moments are retained as part of dot P.
Source-center differences satisfy the same Gaussian-envelope estimate.

In the Euclidean orthonormal frame this is z^2 E(X) decay. The original
optical tensor rotation is bounded, and
N^3 z^2=N P_geom/(4a^2). Therefore the SAME polynomial absorption gives

```text
int_I dtheta N^3 |dot P_hat,c(theta,v,u)| <= C_c/v.    (RD8)
```

The endpoint theorem applies directly: with original word and inherited
W_theta held fixed, the P-slot replica derivative has absolute pairing
bounded by C_c N_EP(H). It is defined for the actual cap decomposition
q_good+q_weak already proved to lie in this domain. No metric inverse
is applied to unconserved dot P, and no metric field is evaluated at
an independently chosen imaginary time.

Linearity of the radial moments and RD4--8 also give

```text
| pairing((P_n-P_1)/(n-1)-dot P_1,H) |
       <= C |n-1| N_EP(H).                            (RD9)
```

Here P_n is formed from the SAME radial endpoint variation and C_n;
it is not a new primary state or a new n-dependent normal ordering.
Finite-variation center measures preserve the bound. Common source,
frequency and metric approximants converge in the indicated topologies.

## RD4. Exact scope and next obligations

RD9 is the derivative of the P COEFFICIENT in the original endpoint
pairing at fixed background, source and metric/modular placement. If
the complete row is differentiated, its modular multiplier, centering,
metric covariance, geometry, source and cut also vary. They have not
been held physically constant by proving this separate product-rule term.
Retain the common finite regulator and original ordering before assembly.

The scalar period contribution must not be added twice if a transported
replica domain already includes it. The unbounded bulk dot K interaction,
original surface/current residual, constrained physical cut and complete
state/renormalization comparison remain open. No numerical coefficient,
entropy correction, new evidence or new physics is claimed.
