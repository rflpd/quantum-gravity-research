# Replica source: stronger geometric moments and global secant candidate

2026-10-28. Parent proof candidate, under independent challenge. Original
fixed source, minimal action, same centers/banks, C0 and geodesic row.
No physical E/L, Lorentzian cap derivative or entropy value is asserted.

## GS1. A global scalar bound from the actual image kernel

Write r^2=U^2+|X|^2, A=1+r^2 and c_o=A/(2U). For H supported in
0<U<2R with K_b(H)=sup exp(b|X|^2) sum_|alpha|<=2 |partial_X^alpha H|,
put L_H=C sqrt(U)G_D H. The required estimate is

```text
sum_(j<=2)|nabla_frame^j L_H| <= C_b K_b(H) U^(3/2) A^(-3/2).
                                                               (GS1)
```

Here scalar frame derivatives include the connection in the second
covariant derivative. To prove the estimate, first work on a bounded
radial interval. The integrable first kernel gradient, horizontal
integration by parts and the Dirichlet trace give p=G_D H=O(U),
p_U=O(1), p_X=O(U), p_UX=O(1), p_XX=O(U). The PDE
p_UU=-H-Delta_X p bounds the remaining second derivative. Multiplying
the derivatives of sqrt(U)p by their geometric U powers proves the
bound on finite coordinate sets, with constants linear in K_b(H).

For large r split source horizontal coordinates into |X'|<r/4 and its
complement, inserting a smooth cutoff at this scale. When U is larger
than a fixed multiple of the source height, direct/image denominators
are separated even in the complement. Otherwise large r means large
|X|, and the local source portion has a Gaussian bound. On the separated
portion differentiate the image DIFFERENCE, using its oddness in source
height U': p<=C U r^-3, p_U<=C r^-3, p_X<=C U r^-4,
p_XX<=C U r^-5, p_UX<=C r^-4 and p_UU<=C r^-4.
The finite source moments absorb U' and its bounded height.
On the local Gaussian portion move horizontal derivatives to the source
and cutoff, use only first kernel gradients, and obtain the previous
finite-height bounds times exp(-b'|X|^2). For p_UU use the PDE. Cutoff
derivatives cost powers of r^-1 and preserve that Gaussian majorant.
These estimates prove GS1 throughout the half-space, without integrating
an absolute second Newton-kernel derivative at its singularity.

GS1 is linear and applies to the actual normalized finite source,
dot F and the strong K_b secant remainder. Therefore L_n and its replica
secant converge with TWO geometric derivatives in the displayed weighted
supremum norm. The minimal stress and its first geometric derivative have
the common bound

```text
sum_(j<=1)|nabla_frame^j S(L,L)| <= C U^3 A^-3,       (GS2)
```

and the stress secant remainder is epsilon_n times that bound, epsilon_n
to zero. This follows by the bilinear product rule with the SAME center.
It includes the propagated stress outside the preparation collar.

## GS2. Additional scalar-leg jets for the preparation H1 secant

The accepted original-label L(q) norm controls q_XX/U and q_U. For a
first spatial derivative of B0 in the preparation tails, also use q_XXX
(without division by U) and q_UX. Both have a strong secant at n=1.

For p_n=G_D F_n, p_n,XXX has a strong uniform secant by moving two
horizontal derivatives onto F_n and leaving one integrable first kernel
gradient. The same holds for p_n,UX. The base p_XXX has continuous bounded
first spatial derivatives: its fourth horizontal derivatives use the
base source's arbitrary horizontal smoothness, and p_UXXX uses its third
horizontal derivative and one normal kernel gradient. The base p_UX has
continuous first derivatives, with p_UUX=-F_X-Delta_X p_X.

In three horizontal derivatives of q_n=C sqrt(U_n/z) p_n(Psi_n), terms
with one normal coordinate derivative contain U_n,X=O((n-1)z) and use
p_n,UXX converging uniformly by K_b control. Two such factors multiply
p_n,UUX=-F_n,X-Delta_X p_n,X, uniformly bounded. Three multiply
p_n,UUU=-F_n,U-Delta_X p_n,U, uniformly bounded by the inherited uniform
normal-source derivative and K_b. After division by n-1 the latter two
classes vanish. Higher derivatives of the smooth map have the same
first-order factors and require only the lower convergent potential jets.
The principal p_n,XXX term uses its strong secant plus the base spatial
first derivative for the shift. The q_n,zX expansion similarly uses
p_n,UU=-F_n-Delta_X p_n and the strong p_n,UX secant. No third weak radial
derivative of tau is used; its original W2,infinity regularity suffices.

Insert these additional jets in the EXACT finite B0,Bi tails of RM7.
One horizontal derivative of B0 uses q_zX and q_XXX; a radial derivative
uses Ar and div Ti, hence only the previous q_z and q_XX. All other first
derivatives require fewer jets. Thus B0,Bi have a strong Gaussian C1
secant. Base B has continuous bounded second derivatives, by the same
tail identities and base potential/PDE estimates using only tau,tau'.

The normalized tensor pushforward is smooth and preserves U=z times a
positive bounded factor. Its two-index/Jacobian transport and base B's
second derivatives therefore preserve the strong first-derivative secant.
For the ACTUAL Phat, including its generally nonzero bottom trace,

```text
sum_(j<=1)|nabla_frame^j Phat_n| <= C U^2 1_(U<=2R) exp(-b|X|^2),
sum_(j<=1)|nabla_frame^j[(Phat_n-Phat_1)/(n-1)-dot Phat]|
                  <= epsilon_n U^2 1_(U<=2R) exp(-b|X|^2).   (GS3)
```

Enlarge the common support height slightly if necessary; it stays fixed.
Upper tails and their first derivatives match zero at the actual joins;
the bottom is preserved rather than zero-extended. The map estimates are
on enlarged banks with a lateral support margin. No Gaussian estimate
is asserted for the propagated stress or for the common-cut scalar source.

## GS3. The stronger geometric moment and actual source secant

For 0<=beta<1 define Z_beta^1 by ||c_o^beta T||_(H^1(H3)). The volume
is U^-3 dU d2X. Multiplication by c_o^beta has bounded logarithmic
geometric derivatives, so it suffices to bound the displayed frame jets.
The preparation's squared radial majorant near zero is U^(1-2beta),
with finite Gaussian horizontal moments and a bounded upper height.
For stress the exact comparison integral is

```text
int_(U>0,R2) U^(3-2beta)(1+U^2+|X|^2)^(2beta-6) dU d2X. (GS4)
```

Angular integration at U=0 permits beta<2; the large-radius power is
r^(2beta-7), permitting beta<3. Thus preparation, not the propagated
stress, imposes beta<1. GS2--3 and dominated convergence prove

```text
||(That_n-That_1)/(n-1)-dot That||_Zbeta1 ->0,
That_n=-sqrt(2)S(Lhat_n,Lhat_n)+Phat_n, 0<=beta<1.      (GS5)
```

This strengthens the old sufficient moment restriction delta<1/2 by
using the actual pointwise image-kernel decay. It is not a claim that
the previous theorem already supplied the larger range.

## GS4. Common-cut isometries and the generator domain

Isometries preserve geometric Sobolev norms and move c_o by a uniformly
bounded ratio when the image of its reference point stays in a compact
set. Their pullbacks are therefore uniformly bounded and strongly
continuous on Z_beta^1. Strong continuity follows first for compact
smooth tensors, then by their density in this weighted space.

For I_n=D_(1/n)R_delta, the derivative at1 has Killing generator
K=-Dilation+pi K_mod,E. Check its domain on the BASE actual tensor, rather
than applying an unbounded generator to every vector in Z_beta^1.
The original source permits the third scalar derivative needed here:
p_UUU=-F_U-Delta_X p_U, while all base horizontal derivatives are available.
The separated-kernel argument for GS1 extends to this finite order.
The explicit quadratic Killing coefficients give

```text
sum_(j<=2)|nabla_frame^j(K.dL)| <= C U^(3/2) A^-1,
Lie_K S(L,L)=2 S(L,K.dL),
sum_(j<=1)|nabla_frame^j Lie_K S(L,L)| <= C U^3 A^(-5/2). (GS6)
```

For example the horizontal K coefficients grow at most quadratically,
whereas their action on the separated kernel costs at most one net power
of r; K^U=U times an affine horizontal coefficient. Near finite boundary
points these preserve the scalar U^(3/2) order. Frame/connection terms
are included. The squared weighted large-radial integrand for the last
bound is r^(2beta-5), integrable for beta<2. For preparation, use its
covariant components and BOTH index terms in Lie_K: its components and
first derivatives remain bounded by a polynomial times the Gaussian on
the original collar, with physical frame order U^2. The mixed bottom
derivative is retained. Thus Lie_K T_0 belongs to Z_beta^1 for beta<1.
The same holds for the separate dilation and rotation generators.

The isometry pullback curve is differentiable on this base vector.
One proof integrates the pulled-back Lie derivative along each of the
two one-parameter factors, using the just-proved generator domains and
strong continuity; no norm differentiability of the operator is assumed.
Splitting the actual common-cut secant as

```text
(T_com,n-T_0)/(n-1)
 =I_n^*[(That_n-T_0)/(n-1)]+(I_n^*T_0-T_0)/(n-1)
```

now gives a strong Z_beta^1 derivative dot That+Lie_K T_0. This agrees
with the429 chart/Ward dictionary and does not restore any Gaussian
spatial bound for the common-cut flat scalar source.

## GS5. Weighted metric-bank source and Euclidean initial data

For alpha,eta>=0, beta=alpha+eta<1 and eta<1/2, the old inverse weight
w=U^-alpha c_o^eta satisfies w<=2^alpha c_o^beta. The quotient w/c_o^beta
and its finite geometric derivatives are bounded. Thus GS5 and GS6 imply
a strong secant in the original weighted H1 source norm, including the
useful alpha=1/2 and any eta<1/2. On a DECLARED fixed common metric bank E,
multiplication by 1_E maps this to weighted H^s, 0<s<1/2, with the
actual nonzero interface jump retained. This multiplier statement uses
the original bounded-geometry bank and the same weighted trace estimates;
it is not conservation of the restricted source.

Set J_E,n=1_E K_E,n, K_E,n=-T_com,n. For the SAME full complete-H3
Euclidean harmonic inverse, the inherited weighted H^s to H^(s+2)
bound and its continuous value/normal trace maps would then give

```text
dot M_E,bank=(1/2)D_H,E dot J_E,
dot M|Sigma in weighted H^(s+3/2),
dot nabla_n M|Sigma in weighted H^(s+1/2),
dot M|RT in weighted H^(s+1), dot nabla M|RT in weighted H^s. (GS7)
```

This is an auxiliary Euclidean cap/initial-data conclusion, contingent
on the actual bank identification and the independent challenges of
GS1--6. The source is combined before inversion. Interface/root contacts
are not erased by the whole-space conservation identity. In the normalized
chart the bank moves and its derivative must instead be included; the
separate bank review determines its exact transport/interface convention.

GS7 does not prove secants of the extracted boundary coefficients and
conormal remainders in LC4, the actual Lorentzian cap or N_EP derivative,
ordered quantum attachment, physical constrained sewing or entropy.
Those remain obligations of the unchanged full reconstruction goal.
