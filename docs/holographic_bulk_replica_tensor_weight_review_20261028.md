# Complete replica tensor: weight and isometry-domain review

FINAL scoped acceptance, 2026-10-28. Own this new file only; no agents.
Started20:33:09UTC. Core weight/generator proof saved20:37:29/20:39:00.
Parent checkpoint20:41; physics deadline20:46. Scope: global geometric
weights, actual stress tails and the common-cut isometry generator.
The normalized preparation-tensor secant is a distinct input audited below.

## TW1. Exact comparison, including derivative control of the weight

Let c_o(Y)=(1+U^2+|X|^2)/(2U), beta=alpha+eta, and J=I_n^-1.
Write Ubar=U/L_n with the exact L_n in SC8 of the frozen chart review.
For n in a fixed sufficiently small interval around1 its polynomial
coefficients are bounded, so

```text
0<L_n(Y)<=C(1+U^2+|X|^2)=2C U c_o(Y).
e^(-d(o,J^-1 o)) c_o(Y)<=c_o(JY)<=e^(d(o,J^-1 o))c_o(Y).
w(JY)=U^-alpha L_n^alpha c_o(JY)^eta<=C c_o(Y)^beta. (TW1)
```

The distance constants are uniform because J varies smoothly near the
identity. This bound is global, including the moving boundary pole.
It is a VALUE estimate, not a statement about differentiating J_n.
For fixed-target comparison also U^-alpha c_o^eta<=2^alpha c_o^beta.
The logarithmic geometric derivatives of U, c_o and their isometric
pullbacks are uniformly bounded to the finite orders used here. Thus
the bounded ratio w/c_o^beta has bounded first derivatives. Multiplication
by that ratio gives the corresponding H1 bound and, by interpolation,
the H^s bound for0<s<1. No Gaussian spatial weight is used in TW1.

Pure distance moments themselves have uniform isometry bounds:
||c_o^beta I_n^* A||_H^j<=C ||c_o^beta A||_H^j, j=0,1.
The finite derivatives of the distance-weight ratio are bounded, and
covariant tensor derivatives commute with isometric pullback. Compact
approximation then gives strong continuity, also in interpolated H^s.

## TW2. Image-kernel envelope and the strengthened base moment

Put A=1+U^2+|X|^2. For a normalized scalar source H on0<=U<=Z0 with
Gaussian horizontal derivatives through order2, let p=G_D H and L=sqrt(U)p.
The source normalization C can be absorbed into constants. The actual
base source and the already proved ML1 source secants belong to this class.
The useful uniform estimates are

```text
|nabla_frame^j L|<=C U^(3/2) A^(-3/2), j=0,1,2.       (TW2)
|nabla_frame^j S(L,L)|<=C U^3 A^-3, j=0,1.             (TW3)
```

Here and below derivatives of a tensor are covariant derivatives in the
hyperbolic metric. For the nonsingular far-source part, the exact image
identity, with d_-^2=(U-s)^2+|X-X'|^2 and d_+^2=(U+s)^2+|X-X'|^2, is
G_D=U s/[pi d_- d_+(d_-+d_+)]. This retains the boundary factor U.
Split the source at |X'|=|X|/2 when |X| is large. The inner part gives
the displayed powers by differentiation; the outer part is Gaussian.
For U>2Z0 the same estimate follows directly from the two separated
image distances. In the remaining local part move horizontal derivatives
onto H, retain at most one integrable |Y-Y'|^-2 kernel derivative, and
use p_UU=-H-Delta_X p. The zero trace gives p=O(U), not merely O(1).
These operations prove TW2 with constants controlled by the stated
horizontal source norm; no third normal source derivative is invoked.

The original base preparation tensor obeys, through two geometric
derivatives, |nabla^j P|_frame<=C U^2 1_(U<=R) exp(-b|X|^2).
This follows from its actual radial moments; differentiating twice uses
tau and tau', while horizontal derivatives are supplied by the original
Gaussian. Its upper joins have the required weak derivatives.
Consequently the pure-moment base tensor satisfies

```text
c_o^beta T_0 in H1, 0<=beta<1,
T_0=-sqrt(2)S(L,L)+P.                                (TW4)
```

Indeed the preparation contribution has near-boundary squared radial
integrand U^(1-2beta). The stress contribution is bounded by
U^(3-2beta) A^(2beta-6) dU d2X. Plane integration reduces its radial
integral to C integral U^(3-2beta)(1+U^2)^(2beta-5)dU:
the stress allows beta<2 at0 and beta<3 at infinity. Thus beta<1 is
available for the COMPLETE base tensor. The old D2 restriction eta<1/2
was a sufficient moment estimate, not an obstruction at beta=1/2.

## TW3. The full tensor Lie derivative removes the spurious boundary loss

Let K=-Dilation+pi K_mod,E, kappa=K^U/U=-1+pi Y/a. Its components are
K^U=U kappa, K^X=X kappa,
K^Y=-Y+pi(a^2+Y^2-X^2-U^2)/(2a).
For a covariant tensor A write H=U^2 A for its Poincare frame matrix.
Direct differentiation, including BOTH tensor indices, gives

```text
U^2 Lie_K A=K.partial H+B^T H+H B,
B=DK-kappa I=(pi/a)[[0,0,U],[0,0,X],[-U,-X,0]].       (TW5)
```

B is antisymmetric and has no inverse U. The apparent |K|_g=O(1/U)
loss in a crude covariant derivative estimate is therefore not legitimate
for these boundary-adapted fields. In particular the actual moment tensor
P has |nabla^j Lie_K P|_frame<=C U^2 1_(U<=R)exp(-b|X|^2), j=0,1,
after absorbing polynomial factors in a weaker Gaussian. This uses its
ordinary derivatives through2. Those follow from the base moment formulas:
horizontal derivatives move onto the original smooth f; p_UU follows from
the PDE; tau,tau' suffice for the two radial derivatives. The actual
vanishing joins give no surface delta. No claim that P is conserved alone
is made or needed for this estimate.

For the base scalar one needs more than an undifferentiated envelope.
The same image split, now using the original F_U and horizontal derivatives,
gives |(U partial_U)^j partial_X^alpha L|
<=C U^(3/2) A^(-(3+|alpha|)/2), j+|alpha|<=3.
The purely third normal derivative is reduced using
p_UUU=-F_U-Delta_X p_U; this requires tau', not tau'''.
The improved ordinary horizontal power is essential. Together with the
explicit polynomial coefficients of K it yields

```text
|nabla_frame^j(K.partial L)|<=C U^(3/2) A^-1, j<=2.
Lie_K S(L,L)=2 S(L,K.partial L),
|nabla^j Lie_K S(L,L)|_frame<=C U^3 A^(-5/2), j<=1.   (TW6)
```

The middle identity uses K Killing and the MINIMAL stress; no improvement
or equation-of-motion cancellation is inserted. Weighted square integration
now gives near0 U^(3-2beta) and at infinity U^(2beta-5), so the stress
generator allows beta<2. With the actual P term, beta<1 is sufficient:
c_o^beta Lie_K T_0 belongs to H1.

The same estimates hold separately for dilation and the modular rotation,
so they control the generators along the finite product I_n, not just its
first velocity. For either one-parameter pullback S_t, first establish
S_t T_0-T_0=integral_0^t S_r Lie_K T_0 dr against compact tests. The
right side is a Bochner integral in the weighted H1 space by strong
continuity. Equality as distributions then gives equality in that space.
This avoids assuming graph convergence of arbitrary spatial cutoffs under
an unbounded Killing generator. Dividing by t and composing the two
one-parameter factors shows
(I_n^*T_0-T_0)/(n-1)->Lie_K T_0 in c_o^beta H1, beta<1.
This proves the base isometry secant; a value weight bound alone would not.

## TW4. Targeted normalized preparation-secant audit

The parent candidate adds a real input beyond frozen MM9: strong uniform
secants of original-label q_XXX (without dividing by z) and q_zX.
This augmentation is justified as follows. For p_n=G_D F_n,
p_n,XXX=partial_X G_D(partial_XX F_n), and
p_n,UX=partial_U G_D(partial_X F_n). Each retains only one integrable
kernel gradient. The already proved strong K_b source secant therefore
gives strong secants for both jets. The base p_XXX has bounded uniformly
continuous first derivatives using base horizontal orders4 and3 with a
first normal gradient. The base p_UX has its normal derivative from
p_UUX=-F_X-Delta_X p_X; its horizontal derivatives are also continuous.

For the chain rule in q_n=C sqrt(U_n/z)p_n(Psi_n), a term with one
U_n,X=O(epsilon z) uses the uniformly CONVERGENT p_n,UXX. Two such factors
use uniformly bounded p_n,UUX=-F_n,X-Delta_X p_n,X; three use uniformly
bounded p_n,UUU=-F_n,U-Delta_X p_n,U. Their sizes after division by
epsilon are respectively O(1), O(epsilon), O(epsilon^2) on the fixed
collar. No secant of F_n,U or third radial source derivative is needed.
The principal p_n,XXX term uses its strong secant plus the C1 base shift.
The q_zX chain rule uses the strong p_n,UX secant; p_n,UU occurs with
an O(epsilon) coefficient and only needs convergence, supplied by the PDE.
The smooth prefactor and higher coordinate derivatives have the same
controlled Taylor orders. This proves the proposed augmented-jet step.

In B0 a horizontal derivative then uses q_zX, q_X/z and q_XXX; a normal
derivative uses q_z, q/z and q_XX. These are now all controlled. The same
tail formulas give the easier Bi derivatives. Original Gaussian factors
outside the potentials give a COMMON Gaussian C1 secant of B0,Bi.
Base B has bounded continuous second derivatives: the two normal ones
use tau' and p_UU, mixed ones use p_UX, horizontal ones use the available
base horizontal derivatives. At R the cubic tail vanishing makes the
second derivatives match zero; the R/2 join uses continuous tau,tau'.

Finally use CR2, not a new radial P formula with F_n substituted:
P_hat,frame=-2U [Jac(Psi_n)^-1 DPsi_n C_n DPsi_n^T] composed with Psi_n^-1.
Here C_n=z times a matrix built from B0_n and z Bi_n, with the correct
half mixed slots. U/z and its inverse remain smooth, positive and bounded.
The just-proved C1 secant, the base C2 coefficients, and the smooth map
therefore give a strong zeroth and first GEOMETRIC frame-jet secant bounded by
epsilon_n U^2 1_(U<=Z0) exp(-b|X|^2), epsilon_n->0.
Both tensor indices and the generally nonzero mixed bottom derivative
are retained. Thus the parent's GS3 preparation estimate is accepted.

## TW5. Strong global secant, fixed-bank scope and parent disposition

TW2 applies linearly to the K_b source secant remainder. Its two scalar
frame jets converge with the same envelope times epsilon_n->0, so the
minimal-stress secant and its first geometric derivative do too. TW4
supplies the corresponding preparation remainder. Integrating the explicit
majorants in TW2 proves STRONG convergence in Z_beta^1={T:c_o^beta T in H1},
for every fixed0<=beta<1. Interpolation alone is unnecessary once these
first-jet remainder bounds are supplied; it remains a weaker alternative.

Uniform isometry bounds and strong continuity from TW1, together with
the TW3 base generator domain, imply

```text
(T_com,n-T_0)/(n-1)->dot That+Lie_K T_0 in Z_beta^1,
T_com,n=I_n^*That_n.                                  (TW7)
```

Split the secant into I_n^*[(That_n-T_0)/(n-1)] and the base isometry
secant; this applies no unbounded generator to a general secant remainder.
With beta=alpha+eta<1, eta<1/2, TW1 transfers TW7 to the old weighted H1
inverse-source norm. In particular alpha=1/2 and0<eta<1/2 are allowed.

On a DECLARED fixed bounded-geometry metric bank E, the original multiplier
1_E maps weighted H1 to weighted H^s,0<s<1/2. Its jump remains; no assertion
div(1_E T)=0 is made. Therefore the same strong bank-source secant follows.
The inherited FULL harmonic inverse and trace maps give the auxiliary
Euclidean cap and initial-jet derivatives in GS7 IF this is the actual
common-bank identification. This review does not independently determine
that physical bank/interface identification; it is the separate bank audit.

Read the COMPLETE GS1--GS7 candidate (equations GS1--GS7 and sections1--5)
at SHA256 `4484bf7c25e57738da15db23f23f9601971eb14ed0f654818c5b1e50bbbc9e27`,
`docs/holographic_bulk_replica_global_source_candidate_20261028.md`.
ACCEPT GS1--GS6: image far/local estimates, augmented finite scalar jets,
actual normalized P first-jet secant, stronger beta<1 moment, and base
isometry-generator/whole-source secant. TW3 spells out the tensor-index
cancellation and the enhanced horizontal derivative estimate needed for
GS6; TW4 supplies the finite derivative-order bookkeeping for GS3.
ACCEPT GS7 as the stated fixed-bank inverse/trace implication, conditional
on actual bank identification. No genuine beta>1/2 obstruction was found.
This does NOT establish LC4 coefficient/jet/conormal secants, a Lorentzian
cap or N_EP derivative, the physical constrained kernel, ordered full
state/action response, E/L, or entropy. Gaussian spatial source norms in
the common-cut chart remain invalid exactly as the429 checkpoint records.

## Read provenance and closure

The429 handoff/state were read before research. Other frozen inputs:
CR1--4 complete, `holographic_bulk_conserved_replica_source_argument_20261028.md`,
SHA256 `dacfa4387dc3b9f75bd32419abbea872d421cfa52c019d133c1dc8b6358296c9`;
D1--D9 and inherited inverse/trace scope,
`holographic_bulk_actual_prepared_domain_review_20261025.md`, SHA256
`8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377`;
ML1--3, `holographic_bulk_metric_mixed_leg_argument_20261028.md`, SHA256
`34b467e0989f8504dfa78ef7646eb787cd4d250fffff295e3bdbc31cd744322f`;
RM tail derivatives and base continuity, `holographic_bulk_raw_density_moment_review_20261028.md`,
SHA256 `b1c2f5cb4c6f65b54ffc04ea8fce87e1afa30006d8e386e80a8aa978fcafaeef`;
normalized finite-family FN1--5 source/embedding estimates, SHA256
`3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0`.
The final candidate hash was reread/rechecked unchanged. The initial
GS1--2-only snapshot was not the final acceptance target. No new algebra
suite was run; the parent's reported checks were not substituted for proof.

Core partial saved before20:41; final physics/own-monitor stop20:44:35UTC,
before20:46. Direct guards20:33:10,20:33:35,20:35:45,20:37:29,20:38:23,
20:39:43,20:41:14,20:42:36,20:43:53. The33:35.950--35:45.805 interval
was129.855seconds (130 rounded), a mandatory-cadence LAPSE reported to the
parent. All other gaps were below120seconds; watcher samples did not
excuse the lapse. Initial allowance57%, final direct allowance54%.
Own45s watcher54292 confirmed live33:11, inspected repeatedly through
43:55 at54%, then stopped44:35, exit130. No agents or calculation
sessions remain. Only this file was written; frozen inputs were not edited.
