# Actual mixed null force: independent bounded analytic review

2026-10-24. Internal model review, not external peer review. This is the
only file written by this reviewer. No production run, finite-T numerical
integration, saved-array replay, or frozen-file modification was performed.
Elementary symbolic simplification of the primary stress and spatial
integral was used as an algebra check. T denotes the Euclidean preparation
gap, not temperature; D=3/2 denotes the scalar dimension.

The proposed normalization, canonical null stress, improvement contact,
primary force, and primary radius-family identity are correct. The new
compact spatial formula also follows directly from the global stress and
boost measure. No correction to the frozen numerical integrand is indicated.
Two qualifications should accompany interpretation: the compact global
integration domain in argument (4) assumes alpha<pi/2, which covers this
run; and the larger-wedge BKM bound in argument (8) requires an explicit
identification with the physical **free bulk wedge** functional. A thermal
boundary GFF calculation alone does not establish that identification.
The abstract HSMI mixed-state domain condition and ordinary finite-p shape
differentiability remain separate, unproved premises in that route.

Inputs read include the [earlier null-shape literature review](holographic_mixed_null_shape_literature_review_20261024.md),
the [October 4 entropy-shape review](holographic_bulk_entropy_shape_review_20261004.md),
[radial_modes](../scripts/holographic_bulk_fock_constraints.py), and the
[mixed preparation argument](holographic_mixed_preparation_argument_20261024.md).
The subsequently available [force argument](holographic_mixed_null_force_argument_20261024.md),
[protocol](holographic_mixed_null_force_protocol_20261024.md), and
[script](../scripts/holographic_mixed_null_force.py) were inspected without
execution. The [wavepacket domain review](holographic_mixed_wavepacket_review_20261024.md)
was consulted specifically for its common-GFF qualification. The final
paragraphs also check the requested general surface-ledger factors.

**Normalization follows from the canonical modes.** In global coordinates,

```text
ds^2=-(1+R^2)d tau^2+dR^2/(1+R^2)+R^2 dTheta^2,
u_n(R)=(-1)^n/sqrt(2pi) (1+R^2)^(-D/2)
       P_n^(0,D-1)((1-R^2)/(1+R^2)),
omega_n=D+2n.
```

These are the angularly uniform modes in the existing implementation.
In particular, u_0=(1+R^2)^(-D/2)/sqrt(2pi). Its Klein-Gordon norm is

```text
2D integral_0^(2pi) dTheta integral_0^infinity dR
     R/(1+R^2) |u_0|^2
 = 2D integral_0^infinity R(1+R^2)^(-D-1)dR = 1.             (R1)
```

The radial sign is consequential: the boundary limit of u_n is
`R^D u_n -> (D)_n/[n! sqrt(2pi)]`, with a positive coefficient.
It gives the source amplitudes in the preparation argument, rather than
an extra alternating sign. Writing r_n=b_n/b_0,

```text
r_n=(D)_n/n! exp(-2nT) I(D+2n)/I(D),
v_T(tau,R)=sum_n r_n u_n(R) exp(-i omega_n tau)/sqrt(Zbar),
Zbar=sum_n |r_n|^2 >= 1.                                  (R2)
```

This is a coherent one-particle wavepacket. The ensemble is the affine
mixture of its projector with the vacuum, not a diagonal mixture of radial
mode projectors. Its stress must retain all radial cross terms.

The cylinder-to-bulk generating function, with L=T+t, is

```text
<0|Phi(tau,R,Theta) O_cyl(-L,phi)|0>
 = 1/sqrt(2pi)
   [sqrt(1+R^2)(exp(L+i tau)+exp(-L-i tau))
                         -2R cos(Theta-phi)]^(-D).         (R3)
```

Its leading large-L coefficient is exactly `exp(-DL)u_0 exp(-iD tau)`;
its boundary limit gives the stipulated cylinder two-point normalization.
This fixes the bulk factor independently of the horizon flux formula.

For zeta=exp(-L+i phi) and w=i(zeta-1)/(zeta+1),

```text
|dw/d(log zeta)| = 2|zeta|/|1+zeta|^2,
b_tau=(|zeta|^2-1)/|1+zeta|^2 < 0,
b_x=-2 Im(zeta)/|1+zeta|^2.
```

Dividing this scalar conformal weight by
`b_0=exp(-DT)I(D)` gives exactly

```text
dmu = j(t)exp(-Dt)/I(D) dt dphi/(2pi)
                        *2^D/|1+zeta|^(2D).              (R4)
```

There is no additional Jacobian while t,phi remain the integration
variables. The measure dmu is not a probability measure: even its primary
limit has total mass 2^D. Renormalizing it to unit mass would be wrong.
The original normalized time/angle measure before its conformal weight
does have unit mass; Zbar is instead the Hilbert-space norm in (R2).

**The affine chart fixes the factors in the null kernel.** Put H=cosh(Y).
The future horizon can be written in the original ball Poincare chart as

```text
t_P=a lambda/(2H+lambda),
x=2a sinh(Y)/(2H+lambda),
z=2a/(2H+lambda).                                         (R5)
```

This is an affine AdS null geodesic. At the cut its tangent is one half
the sum of the unit future-time and unit inward spatial normals, consistent
with `g_pm=1/2`. Inserting (R5) into the Euclidean-continued plane kernel

```text
[z/(z^2+(x-b_x)^2-(t_P+i b_tau)^2)]^D
```

gives `[a/(A+lambda B)]^D`, with precisely the A and B in the question.
Thus (R2)-(R5) give

```text
v_T(lambda,Y)=a^D/sqrt(2pi Zbar)
                          integral dmu (A+lambda B)^(-D). (R6)
```

No extra affine or transverse normalization is missing. For real source
coefficients the past-horizon wavefunction and its derivative are the
complex conjugates in the corresponding outward affine parameter. The
two stress densities, and hence the two forces, agree.

There is also uniform control, beyond pointwise convergence. Set
`r_*=exp(-1)` and `m=(1-r_*)/(1+r_*)=tanh(1/2)`. For T>=1,

```text
|b_tau|>=m,   m<=|w|<=1/m,
A/H >= b_tau^2 >= m^2,
Re B >= (m^2-a^2)/2 > 0,
integral dmu <= 2^D/(1-r_*)^(2D).                          (R7)
```

The last strict inequality for Re B uses the specified
`a=tan(pi/8)<m`; it also holds in a small radius neighborhood and at the
stated enclosing radius. Consequently the principal branch is the
Euclidean continuation and, uniformly in T>=1,

```text
|partial_lambda^j v_T| <= C_j (cosh(Y)+lambda)^(-D-j),
|partial_lambda^j (2|v_T|^2)|
                    <= C'_j (cosh(Y)+lambda)^(-2D-j),
integral_0^infinity |v'_T|^2 d lambda <= C sech(Y)^4.        (R8)
```

These estimates justify differentiating under the source integral and
removing the affine endpoint. They control both the cosh(Y)-weighted
radius moment and the exp(-Y)-weighted constant-flat-cut flux. As T tends
to infinity, w tends uniformly to -i, the conformal factor tends to 2^D,
and Zbar tends to one. Dominated convergence using (R8) therefore proves
the primary limit of these forces and moments. Trace-distance convergence
alone would not prove convergence of these unbounded observables.

**The canonical stress and contact have the proposed signs.** For the
normalized one-particle state,

```text
delta W(X,X')=v_T(X)v_T*(X')+v_T*(X)v_T(X'),
F=delta<:Phi^2:>=2|v_T|^2,
delta<T_lambda lambda>_can=2|v'_T|^2,
s_can=-2pi integral_0^infinity delta<T_lambda lambda>_can
     =-4pi integral_0^infinity |v'_T|^2 <= 0.               (R9)
```

The factor two is the number-state contraction. It is not a borrowed
vacuum-to-pair coefficient. For increasing inward cut displacement,
the canonical modular energy decreases, so the force has the displayed
minus sign on both horizons in the p,m convention. A finite mixing
probability multiplies the stress and modular-energy difference by p
exactly; (R9) is the coefficient per unit probability. It is not the
exact finite-p entropy force.

With xi=1/8, an affine generator has

```text
T_imp=T_can-xi F'',
F'=4 Re(v* v'),
F''=4[|v'|^2+Re(v* v'')].
```

The bounds (R8) imply both `F'(infinity)=0` and
`lambda F'(lambda), F(lambda) -> 0`. Hence direct integration gives

```text
s_imp=s_can-2pi xi F'(0),
s_can=s_imp+2pi xi F'(0),
K_can[C]=K_imp[C]+2pi xi integral dY F(C,Y).                (R10)
```

The last identity refers to the corresponding horizon representation of
the same canonical generator. It does not change the minimal metric
coupling or authorize adding an unrelated entropy surface operator.
Argument (2)'s change `lambda=cosh(Y)q/(1-q)` also checks: the surviving
weight is `(1-q)^(2D)`, the transverse factor is `sech(Y)^(2D+1)`, and
the prefactor is `-2D^2 a^(2D)/Zbar`.

**The primary flux can be integrated explicitly.** Write
`s=sin(alpha)`, `c=cos(alpha)`. The limiting wavefunction simplifies to

```text
v_0(lambda,Y)=s^D/sqrt(2pi)
                  [cosh(Y)+(lambda/2)exp(i alpha)]^(-D),
|v'_0|^2=D^2 s^(2D)/(8pi)
         [cosh(Y)^2+c lambda cosh(Y)+lambda^2/4]^(-D-1).
```

For D=3/2, put `u=lambda/[2cosh(Y)]`. The elementary integral is

```text
J(c)=integral_0^infinity (1+2cu+u^2)^(-5/2)du
    =(c+2)/[3(1+c)^2],
s_0(Y)=-(3/4)s^3 (c+2)/(1+c)^2 sech(Y)^4.                 (R11)
```

For example, shifting the integration variable to u+c reduces J to the
antiderivative of `[x^2+(1-c^2)]^(-5/2)`; its endpoint expression is
`(2-3c+c^3)/[3(1-c^2)^2]`, which reduces to (R11).
The cut term follows separately from F:

```text
F'(0,Y)=-(D/pi)s^3 c sech(Y)^4,
2pi xi F'(0,Y)=-2xi D s^3 c sech(Y)^4.                    (R12)
```

At alpha=pi/4 the coefficients multiplying sech(Y)^4 are

| Quantity | Exact coefficient | Decimal |
| --- | --- | --- |
| Canonical force | 15/8 - 3sqrt(2)/2 | -0.24632034355964257 |
| Improvement contact | -3/32 | -0.09375 |
| Improved flux alone | 63/32 - 3sqrt(2)/2 | -0.15257034355964257 |

Thus `s_imp/s_can=23/28-sqrt(2)/7=0.61939806251812928` at this
angle. The pure-pair one-third ratio is not the number-state result.
As another contact check, `F(0,Y)=s^3 sech(Y)^3/pi`, so the integrated
modular contact is `pi xi s^3`. Its alpha derivative is
`3pi xi s^2 c`, exactly the radius moment of (R12).

**The independent radius calculation starts from global T_tt.** For any
angularly uniform wavefunction, normal ordering the minimal real-scalar
stress gives, with A_g=1+R^2,

```text
E(R)=delta<T_tau tau>
    =|partial_tau v|^2+A_g^2|partial_R v|^2
                                      +A_g m^2 |v|^2.     (R13)
```

The negative mass term is essential. For the primary,
`partial_tau v=-iD v`, `partial_R v=-DR v/A_g`, and
`m^2=D(D-2)`, so

```text
E_0(R)=2D(D-1)A_g |u_0|^2
      =D(D-1)/pi A_g^(1-D)
      =3/(4pi sqrt(1+R^2)).                              (R14)
```

This also gives total global energy
`2pi integral R E_0(R)/(1+R^2)dR=D`, an independent normalization
check. Neither (R13) nor (R14) uses the shape-flux identity.

On the original Poincare t_P=0 slice let rho^2=x^2+z^2. The coordinate
Jacobian has `partial_tau/partial_t_P=2/(1+rho^2)` and vanishing radial
and angular time derivatives there. Also
`sqrt(1+R^2)=(1+rho^2)/(2z)`. It follows that

```text
delta<T_tP tP>=6z/[pi(1+rho^2)^3].
```

The canonical spatial modular integral over the half-disk rho<a is
therefore

```text
K_bulk,0(a)=integral_(rho<a,z>0) dx dz/z
                 [pi(a^2-rho^2)/a] delta<T_tP tP>
 =6pi/a integral_0^a rho(a^2-rho^2)/(1+rho^2)^3 d rho
 =3pi a^3/[2(1+a^2)]
 =3pi(1-c)^2/(4s),
d_alpha K_bulk,0=(3pi/4)s^2(c+2)/(1+c)^2.                 (R15)
```

The radial integral before multiplying by 6pi/a equals
`a^4/[4(1+a^2)]`. At alpha=pi/4, K is
`0.28585432504347217` and its derivative is
`1.0943724517224430`. These are bulk matter modular energies; the
boundary stress formula `2D(1-alpha cot(alpha))` is a different quantity.

Increasing a moves the circle opposite to the inward spatial normal.
Since `da/dalpha=(1+a^2)/2`, each null component is

```text
delta X^p/dalpha=delta X^m/dalpha=-cosh(Y)/sin(alpha).
```

Using only now the independently calculated force (R11),

```text
-2/s integral_R cosh(Y)s_0(Y)dY
 =(3/4)s^2(c+2)/(1+c)^2 * 2 integral_R sech(Y)^3 dY
 =(3pi/4)s^2(c+2)/(1+c)^2,                                (R16)
```

because `integral_R sech(Y)^3 dY=pi/2`. This verifies the primary
radius identity against actual global stress, rather than inferring the
spatial answer from flux. The noncompact profile is permitted for this
modular-energy check by (R8). On the spatial side `T_tP tP/z` is bounded
at z=0; the omitted boundary strip vanishes and the moving semicircle
has zero boost weight. This argument supplies no finite-p entropy
derivative theorem for the noncompact profile.

**The new finite-T spatial formula has the correct measure.** On the
global slice the boost is
`xi^tau=2pi[(R/sqrt(1+R^2))cos(Theta)-c]/s`, and the volume-normal
factor is `R/(1+R^2)dR dTheta`. For `0<alpha<pi/2`, set

```text
u=1/sqrt(1+R^2),
Phi(u)=acos[c/sqrt(1-u^2)],
q(u)=sqrt(s^2-u^2).
```

The wedge is `0<u<s`, `-Phi(u)<Theta<Phi(u)`. Since
`R dR/(1+R^2)=-du/u`, integrating the boost over Theta gives

```text
K_bulk=4pi/s integral_0^s du E(u)/u [q(u)-c Phi(u)],
d_alpha K_bulk=4pi/s^2 integral_0^s du E(u)/u
                                            [Phi(u)-c q(u)]. (R17)
```

Here E(u) is (R13), with the state fixed. To check the derivative
without invoking flux, at fixed u one has `partial_alpha Phi=s/q`,
`partial_alpha q=sc/q`, and hence
`partial_alpha(q-c Phi)=s Phi`. The upper-end boost bracket vanishes.
Differentiating the prefactor gives the second line of (R17) exactly.
With the primary E(u)=3u/(4pi), the original boost integral gives (R15).

For alpha>pi/2, the center is inside the wedge and there is an additional
full-angular region; the stated `0<u<s` formula cannot simply be reused.
The present alpha=pi/4, its finite-difference neighborhood, and alpha_big=.82
all satisfy the necessary restriction. Near u=0 the normalizable gapped
mode sum gives `v=O(u^D)`, `partial_R v=O(u^(D+1))`, and `E=O(u)`.
Thus E/u is bounded. Near u=s at positive c, the first boost bracket is
`O((s-u)^(3/2))` and its differentiated bracket is `O(sqrt(s-u))`.
These estimates justify this fixed-state spatial derivative and its
endpoint limits for the actual wavepacket.

**What the entropy statement establishes must remain separated from
these stress calculations.** For a cut parameter h, write k(h) for the
vacuum modular-energy difference of the normalized one-particle state.
At a compatible regulator, or in the matched continuum subtraction,

```text
Delta S(p,h)=p k(h)-D_p(h).                                (R18)
```

The canonical Ward/first-law calculation determines the shape derivative
of k. The one-particle tangent has precisely one smooth delta-W insertion
in each state-dependent vacuum Wick moment; normal-ordered moments of
degree four or higher vanish. Thus the earlier canonical local TT estimate
and its vanishing excision term extend to this tangent. This concerns the
sequential derivative of the first-law coefficient. It does not make the
finite-p mixture Gaussian or prove interchange of two continuum limits.
The earlier restriction to the canonical continuum cut prescription, with
no extra scalar cut interaction, is still required.

The elementary step in argument (8) is sound. Given convexity of D_p(cut)
on [-c0,c0] and the uniform bound `0<=D_p<=L(p)`, all secant slopes in
[-c0/2,c0/2] are bounded in modulus by `2L(p)/c0`. For a fixed signed
compact profile, `g(z)=z f(log z)` is bounded. With
`F_profile=||g||_infinity` and `|h|F_profile<=c0/2`, isotony gives

```text
W(|h|F_profile) subset R(hf) subset W(-|h|F_profile),
|D_p(R(hf))-D_p(W(0))|
               <= 2L(p)|h|F_profile/c0.                   (R19)
```

No convexity along the signed-profile path is needed. For the stated
`L(p)=B[p+(1-p)log(1-p)]=O(p^2)`, the relative-entropy difference
quotient divided by p is O(p), uniformly as h tends to zero. Thus the
upper and lower shape difference quotients of Delta S/p approach the
same leading coefficient as p tends to zero from above. If the ordinary
shape derivative exists at fixed p, its divided-by-p limit equals that
coefficient as well. The latter existence does not follow from (R19).

Three premises remain visible in using (R19):

1. **Bulk identification of the BKM estimate.** The bound on Q_big must
   concern the same bulk local net, vacuum, and prepared normal functional
   that occur in D_p(W(cut)). A sufficient clause is: *in the stipulated
   fixed free scalar realization, identify the enclosing bulk wedge's
   vacuum/state/modular representation with the thermal GFF diamond
   representation used for Q_big*. A state-preserving inclusion or channel
   in the direction giving `D_bulk<=D_GFF` would also suffice for the bound;
   equality is stronger than necessary. Alternatively construct the
   half-circle L2 vector directly in the bulk wedge representation and
   identify its embedded L1 functional with the physical reduced
   wavepacket. The existing wavepacket review expressly treats the
   common-representation physical identification as an input, not a newly
   proved net equivalence. The same input must hold at alpha_big. Matching
   global modes, stress tensors, or scalar correlator values alone does
   not supply this local-algebra statement. No equality of full boundary
   CFT and gravitationally dressed bulk algebras is claimed or required.
2. **Constant-wedge convexity.** The purely HSMI route retains a
   representative/domain hypothesis. Ceyhan-Faulkner require an implementing
   vector of finite translation energy and finite earlier-cut relative
   entropy; Hollands-Longo Theorem 6.3 uses an implementing affiliated
   commutant operator with the stated domain. Finite physical ensemble
   energy, faithfulness, or a sandwiched L2/BKM bound does not establish
   those conditions. See the actual [Ceyhan-Faulkner Theorem 1](https://arxiv.org/html/1812.04683v2)
   and [Hollands-Longo Theorem 6.3](https://arxiv.org/html/2503.04651v2).
   The alternative free-field QNEC route is available under its continuum
   null-quantization prescription: constant reflection-invariant wedges
   split into even/odd factors, and adjoining the even vacuum preserves
   the odd-state relative entropy. The [free-field QNEC proof, section 3.1](https://arxiv.org/html/1509.02542v2)
   starts with a density matrix and an unrestricted auxiliary system,
   rather than restricting to coherent or globally pure states. This
   supports the regular mixture route already distinguished in the
   literature review; it is not proof of the abstract domain condition or
   of arbitrary-regulator entropy convergence.
3. **Geometry and scope of the uniform bound.** The endpoint containment
   condition `a(1+c0)/(1-c0)<tan(alpha_big/2)` with c0=.01 is consistent
   with the inverse boundary map `u_cut=a(cut-1)/(cut+1)`. The other null
   endpoint stays fixed. The angular separation bound persists since
   `tan(.82/2)<tanh(1/2)`. These facts support transferring the previously
   reviewed GFF construction to that diamond, subject to item 1. They
   do not extend the compact-profile argument to the radius profile:
   for `f(Y)=-cosh(Y)/s`, the flat displacement
   `g(z)=-(z^2+1)/(2s)` is unbounded. The direct radius calculation (R17)
   and stress majorants address modular energy, not this missing uniform
   noncompact entropy remainder.

Accordingly, the new argument's conditional secant claim is appropriately
bounded, with item 1 added explicitly to its premises. It supplies neither
a theorem of ordinary differentiability for every fixed p nor a simultaneous
state/shape/metric/G limit. The frozen force can be used as a leading G^0
matter input with these qualifications; it is not a complete finite-p
entropy, QES displacement, or order-G reconstruction.

**The optional surface-ledger factor check passes.** The new
[mixed surface note](holographic_mixed_surface_orderG_20261024.md) uses the
general normal-graph expansion from the [October 4 finite-shape review](holographic_bulk_finite_shape_review_20261004.md),
not that review's special pure-source metric. With
`g=g0+epsilon G hhat`, `X=epsilon G vhat`, the background length term is
`(epsilon G)^2/2 integral(vhat^p vhat^m+vhat'^p vhat'^m)`.
The mixed metric/shape length term is
`epsilon^2 G^2 integral fhat_a vhat^a`, up to its endpoint term, where
`fhat_a=(1/2)partial_a hhat_YY-partial_Y hhat_aY`.
After division by 4G and addition of the matter term, the coefficient of
epsilon^2 G is

```text
C[vhat]=(1/8) integral vhat^p J vhat^m
                     +(1/4) integral(F_p vhat^p+F_m vhat^m),
F_a=fhat_a+4s_a,                 J=1-partial_Y^2.
```

Its variations give `J vhat^m=-2F_p`, `J vhat^p=-2F_m`.
Self-adjointness of the decaying Green function
`J^-1(Y,Y')=exp(-|Y-Y'|)/2` then gives

```text
C_on=-(1/2) integral F_p J^-1 F_m.                         (R20)
```

This is the coefficient, not the second epsilon derivative; the latter
has an additional factor two. The claim requires the metric-force and
Jacobi endpoint terms to vanish or be retained. It is nonpositive in
the real reflection-even sector F_p=F_m, with no general Lorentzian
minimum assertion. The actual mixed metric force fhat is not computed
here; replacing it by zero or by the old pure-source value would not
evaluate the physical surface coefficient. The isolated difference from
a coordinate-fixed reference curve also retains the note's gauge and
fixed-X ledger qualifications.

**Numerical evidence was inspected, not independently rerun.** The
[frozen report](../data/derived/holographic-mixed-null-force-v1/report.json)
records 19 passing gates, and the [replay record](../data/derived/holographic-mixed-null-force-v1/replay.json)
records five. The largest recorded finite-T spatial-versus-horizon
derivative discrepancy is 2.4646009354416513e-11. These support the
implementation and its empirical convergence checks. They do not certify
quadrature error, prove the algebra identification or convexity premises,
or settle entropy derivative existence. The analytic identities above
were derived independently of these numerical values. No further run or
change to frozen inputs is needed for the bounded conclusions of this
review.
