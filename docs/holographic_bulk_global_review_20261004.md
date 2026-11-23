# Independent Global Domain and Joint Fold Audit

October 4, 2026. Sole written artifact of this bounded independent audit.
No additional agent, parent implementation, numerical quadrature, or
symbolic tensor-coefficient reconstruction was run. The parent owns the
full invariant-kernel continuation and its numerical tests. This audit
addresses its domain, distributional tails, and contracted contour identities.

## Results

There is a full finite-Rindler-time initial-slice reduction. Before boundary
arrival its domain is the previously established compact hyperbolic ball.
At arrival it is a horospherical strip; afterwards it is
`-infinity < Z <= 1, -infinity < theta < infinity` in the parent's Fermi
coordinates. The whole causal domain remains inside the right initial
wedge. Adding the complementary half of the global initial slice adds
zero to the removed causal distribution, including after boundary arrival.
This removes a spatial restriction, not the nonzero join itself.

The parent's reflected scalar discontinuity has the correct branch and
normalization. In particular it has no factor `1/pi`. Its large-negative-Z
decay and the actual source's decay give convergent reflected and angular
tails. These bounds do not extend uniformly to infinite modular boost.

There is also an exact full-range simplification of the selected integral:
both descendant vertices can be integrated to the boundary of their
respective regulated domains. Alternatively, its Einstein-current form
contains an explicit additional flux of the cap response's projector
source. Equations (15)-(19) below retain that flux, the joins, all spatial
faces, and the current improvement. The projector term is not eliminated
by calling the source conserved. The actual cap response is not a
homogeneous Einstein solution, even on the preparation slice.

A useful further scalar calculation identifies the endpoint boundary
contact that a source-contracted causal fold must reproduce. It explains
why an interior endpoint zero cannot be used to discard its boundary
flux. It does not, by itself, prove a renormalized canonical realization
of the covariant TT kernel or complete the selected diagram.

## Inputs and Conventions

Inspected the current opening and relevant historical entries of
[research state](RESEARCH_STATE.md), the complete
[join review](holographic_bulk_join_review_20261004.md),
[causal review](holographic_bulk_causal_review_20261004.md),
[exchange review](holographic_bulk_exchange_review_20261004.md), and the
current and inverse identities in the
[Ward review](holographic_bulk_ward_review_20261004.md) and
[inverse argument](holographic_bulk_inverse_argument_20261004.md).
Source jets and the source protocol were inspected read-only.

The archived [2512.11754v2 text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
was read at (4.30)-(4.38), (4.47)-(4.53), and Appendix E; its
[versioned primary article](https://arxiv.org/html/2512.11754v2) was also
opened. Its homogeneous-mode completeness step and its contour rules
are different claims. Appendix E's cancellation of state-preparation
insertions in a canonical commutator does not establish the operator
identification for a spacetime-nonlocal TT projection. The selected
vertex placement must remain that of (4.30); the unsplit Euclidean
exchange is a different object. The infinite modular range and the
vertical contour terms in (4.47)-(4.53) are retained.

Use radius one, `N=r^2-1`, `sqrt(-g)=r`,
`H[f]=nabla nabla f-g f`, and `L=-Box-2`. For `(Box-3)f=0`,
`H[f]` is TT and `L H[f]=H[f]`, not zero. The complete corrected inverse
obeys `L G2=P2`; its physical covariance is `32pi G G2`.
Set `C2=i(G2^>-G2^<)` and `CP=i(P2^>-P2^<)`, with observation first.
Every equation uses tensor Wick factors and this ordering.

The unnormalized composite vertex is `3H[f]/(16pi)`. Consequently the
selected placement is

```text
D_a = -k integral_D dV A:H[c],
k = 9G/(32pi),   A = h_cap/(3G).                              (1)
```

Here `D` is the oriented Lorentzian vertex slab and the cap is held fixed.
Unit composites divide (1) by two. A preparation-source variation has its
own additional minus sign. Complex regulators, vertex-region labels,
external smearing, and cutoff surfaces are common to the entire formula.

## The Global Initial Slice

An initial-slice isometry can set the observation's spatial rapidity to
zero. Write

```text
ax=sqrt(rx^2-1), A0=ax sinh T, B=ax cosh T,
X0^2-X1^2-X2^2=1, X0>0,
X0=r cosh(Y-Yx), X1=r sinh(Y-Yx), X2=sqrt(r^2-1),
Z=rx X0-B X2,   B^2-rx^2=A0^2-1.                            (2)
```

`A0` in this section is an embedding coordinate, not the tensor A of (1).
The right wedge has `X2>0`; the other half of the global initial H2 has
`X2<0`. On that complement, for every finite real T,

```text
Z=rx X0+B |X2| >= rx > 1.                                   (3)
```

These pairs stay on the original spacelike sheet. The continued kernel
has no discontinuity there. This is a geometric proof of zero complement,
not a claim of canonical graviton microcausality. At finite complex
regulator the complement need not be zero. On it the spacelike large-Z
bound, together with the actual source's `O(X0^-3)` decay, controls the
endpoint difference by an integrable `O(eta)` majorant for fixed T.
Thus no complementary initial-slice term survives that limit. Constants
can depend on T. The invariant normal formula must be used on the left;
the right-wedge coordinate lapse is not a positive global lapse there.

With future unit normal n, initial scalar momentum `Pi0=n.F`, and spatial
derivative D, the join is

```text
J_mn = integral_Sigma dSigma [C_mn,nn Pi0-C_mn,ni D^i F0].       (4)
```

The global extension of the actual preparation is fixed by its original
gapped Euclidean source, not an arbitrary extension of wedge data. Its
reflection symmetry gives `Pi0=0`; (4) still has its spatial term.

### Before, At, and After Arrival

For `|A0|<1`, `Z=K cosh chi`, `K=sqrt(1-A0^2)`, recovers the old compact
ball. Boundary arrival is `|A0|=1`, equivalently
`|T|=arccoth(rx)`. It is a change in the slice geometry, not a new
singularity of the coefficient function at some finite Z.

At arrival `B=rx`. Put `zeta=X0-X2=Z/rx` and `v=X1/zeta`. Then

```text
X0=[1+zeta^2(1+v^2)]/(2zeta),
X2=[1+zeta^2(v^2-1)]/(2zeta), X1=zeta v,
dSigma=d zeta dv=dZ dv/rx,
causal domain: 0<Z<=1, v in R.                               (5)
```

It lies strictly in `X2>0`, since `zeta<=1/rx<1`. In particular `Z=-1`
does NOT occur at a finite initial point at the arrival time itself.

For `|A0|>1` set `kappa=sqrt(A0^2-1)`. The parent's proposed coordinates
are exact:

```text
X0=[B sqrt(kappa^2+Z^2) cosh theta-rx Z]/kappa^2,
X2=[rx sqrt(kappa^2+Z^2) cosh theta-B Z]/kappa^2,
X1=sqrt(kappa^2+Z^2) sinh theta/kappa,
dSigma=dZ dtheta/kappa,
r dr dY=X2 dZ dtheta/kappa.                                 (6)
```

The measure here denotes the positive spatial integration density.
For `Z<=0`, `X2>0` is immediate. For `0<Z<=1`, its minimum is at
`theta=0`, and

```text
rx^2(kappa^2+Z^2)-B^2 Z^2=kappa^2(rx^2-Z^2)>0.               (7)
```

Thus the ENTIRE domain `Z<=1, theta in R` lies inside the right wedge.
There is no additional angular window or wedge-complement subtraction.
This proves the parent's domain assertion independently. The sphere and
hyperbola charts do not approach a finite common center at `kappa=0`;
use (5), or the original embedding coordinates, at the transition.

The isolated join therefore becomes a one-variable distribution paired
with a convergent angular average on each side of arrival. Equation (4)
uses `dSigma`; a code using `r dr dY` instead must retain its coordinate
`C^{tb} partial_b F` contraction. Mixing the two adds a spurious lapse.

## Branch and Tail Assessment

The parent supplied the following closed form, independently checked by
the parent against its hypergeometric expression and two derivatives:

```text
x=(1+Z)/2, d=x(x-1), S=sqrt(x)sqrt(x-1),
R=log(sqrt(x)+sqrt(x-1)),
g=3(2x-3)/(32pi x^2 S)-3(4d+3)/(64pi d^2)
  +9(2x-1)R/(64pi S^5).                                    (8)
```

This audit confirms its BRANCH consequence, not a second implementation
of (8). For `T>0` the physical upper path has `Z+i0`. At `x<0`,

```text
sqrt(x)=+i sqrt(-x), sqrt(x-1)=+i sqrt(1-x),
S=-sqrt(x(x-1)),
R=(1/2)acosh(|Z|)+i pi/2.
```

The lower path is the conjugate. Both S values are the same negative
real number. The first two terms of (8) have equal boundary values
strictly below `Z=-1`; only R contributes there. Since
`R_upper-R_lower=i pi` and
`S^5=-(Z^2-1)^(5/2)/32`,

```text
i Disc g = 9Z/[2(Z^2-1)^(5/2)], Z<-1.                       (9)
```

This fixes the sign and the cancellation of pi. It also explains why
extending just the old algebraic discontinuity is incorrect. Negative
T reverses the ordering with the corresponding tensor continuation.

The parent further reports that using the raw mixed derivative
`M=partial partial' Z` cancels the artificial `1+Z` parallel-propagator
poles for arbitrary g, and that the regular part of the complete g has
no integer poles after its cancellations. Those algebraic statements
are parent inputs here, not independently reconstructed polynomial
identities. With them, an analytic regular part cannot create an
integer-pole delta contact at `Z=+1` or `Z=-1`. Half-integer singularities
still require their canonical one-sided finite parts. Define these as
analytic boundary values, not a product of a sharp step function with
an already singular distribution. There is no free null-shell contact
coefficient to adjust. In particular, a pointwise formula on the two
open sectors does not alone specify the endpoint extension.

### Integrable Tails

For fixed post-arrival T, the smooth gapped preparation obeys
`|F0|+|D F0|+|Pi0|<=C X0^-3` in regular orthonormal frames. This follows
also directly from its compact Euclidean-time source: every denominator
has a positive gap, and a fixed H2 isometry changes X0 by bounded positive
factors. The required fixed number of differentiated source bounds hold
as well. From (6), for `Z<-2`,

```text
X0 is comparable to |Z| cosh theta.                          (10)
```

Equation (9) gives `Disc g=O(|Z|^-4)` and its first two x derivatives
have orders `|Z|^-5, |Z|^-6`. The five existing reconstruction formulas
use at most `x^4 g'', x^3 g', x^2 g`; their geodesic-basis coefficients
are therefore `O(|Z|^-2)`. No cancellation beyond (9) is needed for
this bound. In contractions with the initial normal or an orthonormal
spatial vector, the bitensor factors grow at most `C cosh^2 theta` in
the fixed observation frame. This can be checked directly from
`n'.Z=A0`, `p_m=partial_m Z`, and
`P_mn'=-partial_m A0+A0 p_m/(1+Z)`; the normalized spatial derivatives
of (6) have the same bound after their leading parallel-transport terms
cancel. Normal differentiation of the normal-normal contraction obeys
the same sufficient bound.

Consequently the reflected tail in (4), or in its integrated-by-parts
version below, is bounded in invariant measure by

```text
C |Z|^-5 sech(theta) dZ dtheta, Z<-2.                        (11)
```

Its truncation at `Z=-R` is `O(R^-4)` and its angular truncation at
`|theta|=Theta` is `O(exp(-Theta))`. These are rates with unevaluated
constants, not certified numerical errors. They apply to the contracted
tensor; ignoring the lapse conversion in (6) would change the estimate.

On fixed neighborhoods of either null endpoint the raw tensor numerator
grows at most `cosh^2 theta`, whereas the source and its needed Z
derivatives decay as `cosh^-3 theta`. Their angular integrals and
derivatives therefore converge. This includes four derivatives for a
`(Z+1)^(-9/2)` finite part and two for a `(1-Z)^(-5/2)` finite part.
The endpoint Taylor subtractions must be made on these smooth contracted
numerators, with the same analytic extension on both sides of `Z=-1`.

There is also control exactly at arrival. For `Z` near zero in (5),
the kernel's coefficient distributions are ordinary smooth functions
of Z. Its contracted numerator is at most `C X0^2`, so the source-weighted
integrand is bounded by `C/X0`. The exact elementary estimate

```text
integral_R dv / X0 = 2pi/sqrt(1+zeta^2)                     (12)
```

makes the `zeta -> 0` end integrable. The remaining null endpoint is
treated by finite parts as above. Thus the slice exhaustion defining
the isolated causal join is available at arrival as well as on each
side. These estimates do not establish an `O(eta)` rate uniform through
arrival, interchange with infinite boost, or arbitrary joint removal
of the two-vertex regulators.

The source-side Ward identity on the totally geodesic initial slice gives
the useful alternative

```text
J_mn = integral_H2 dSigma [C_mn,nn Pi0+F0 nabla'_n C_mn,nn].    (13)
```

For post-arrival finite T its conformal-boundary integration-by-parts
term vanishes: at a large H2 radius the finite-Z null corridors have
angular width `O(X0^-1)`, while `F0 C_ni` is at most `O(X0^-1)` and
the circle length is `O(X0)`. Away from those corridors the spacelike
or reflected tail decays. At arrival the corridor width is instead
`O(X0^-1/2)`, still sufficient. Apply the estimate to the smooth
finite-part test numerators; it is not an absolute-value estimate of
a null distribution. The wedge edge itself has the spacelike gap (3).

### Critical-Point Asymptotic Challenge

The parent's subsequent critical chart is exactly (5), with
`z_h=rx/Z`, `v=x_parent`:
`X0=(z_h^2+v^2+1)/(2z_h)`,
`X2=(z_h^2+v^2-1)/(2z_h)`, `X1=v/z_h`. Its proposed `O(v^-2)`
angular tail is consistent with (12). Its provisional `O(Z^2)` radial
suppression is NOT generally correct, either pointwise in v or after
angular integration. The following actual-source asymptotic is a useful
independent implementation challenge, without rebuilding its polynomials.

Take the positive arrival `A0=1`. Smooth gapped source data give, for
fixed `u=v/z_h`,

```text
F0(z_h,z_h u)=f_infinity z_h^-3 (1+u^2)^-3+o(z_h^-3),
f_infinity=lim_(z_h->infinity) z_h^3 F0(z_h,0)>0.              (25)
```

All these directions approach the same ideal point of H2, so their
leading boundary coefficient is the same. The initial source momentum
vanishes. Use the unit spatial directions
`e_z=z_h partial_z_h`, `e_v=z_h partial_v` and the fixed future normal n.
At the critical observation,

```text
p_t=-X2, n'.Z=1, e_z.Z=-Z, e_v.Z=0,
M_tn=rx, M_tz=e_z p_t, M_tv=e_v p_t.
```

The parent's raw-basis identity fixes `B5(0)=-g_x(0)/12`, where this
derivative is with respect to the INVARIANT `x=(1+Z)/2`. From the
already-qualified direct discontinuity, `g_x(0)=15/pi`, hence
`B5(0)=-5/(4pi)`. This is a single local jet check, not an independent
coefficient reconstruction. In `C_tt,ni`, the only order-`z_h^2` term
at fixed u is `2 B5(0) p_t M_ti`; the other terms are lower order.
The source gradients obey

```text
e_z F0=-3F0(1-u^2)/(1+u^2)+o(z_h^-3),
e_v F0=-6F0 u/(1+u^2)+o(z_h^-3),
sum_i M_ti D_i F0=-3F0 p_t+o(z_h^-2).
```

Consequently, defining `j_tt` to INCLUDE the `1/rx` measure factor,

```text
J_tt=integral_0^1 dZ integral_R dv j_tt(Z,v),
j_tt(Z,z_h u)
 = -15 f_infinity/[8pi rx z_h(1+u^2)]+o(z_h^-1),
j_tt(Z,v) = -15 f_infinity Z/(8pi rx^2)+o(Z)  (fixed v),
lim_(Z->0+) integral_R dv j_tt(Z,v)=-15 f_infinity/(8rx).     (26)
```

The last limit follows by `dv=z_h du` and the integrable bound behind
(12); it is not inferred by integrating a fixed-v expansion uniformly
over an expanding interval. The omitted leading contribution has width
`v=O(z_h)=O(1/Z)`. This proves integrability but supplies a NONZERO
constant radial endpoint after the full angular integral. A fixed-v
truncation near Z=0 can therefore give misleading radial convergence.
This challenge uses covariant observation component tt, physical upper
ordering, and no `3G` multiplier. It does not predict a finite-T join
value or settle the full fold.

An exact remedy for the expanding angular scale is to integrate in
`u=v/z_h=Zv/rx` itself:

```text
X0=[z_h(1+u^2)+1/z_h]/2,
X2=[z_h(1+u^2)-1/z_h]/2, X1=u,
dSigma=dZ du/Z,  r dr dY=X2 dZ du/Z.
```

The leading tt integration density in these variables is
`-15 f_infinity/[8pi rx(1+u^2)]` at Z=0. Its angular width stays fixed.
This change is a spatial integration reparametrization; it must not
change which variables are held fixed in the tensor/source derivatives.

### Final Full-Component Endpoint Check

The parent's proposed six-component critical endpoint is independently
confirmed. Write `Nobs=rx^2-1`, `Lsrc=alpha cosh(Yx)+beta`, and
`Asrc=Csrc/Lsrc^3`; Lsrc and Asrc are the parent's L and A in this
endpoint formula, not the differential operator or cap tensor above.
The exact reflection-even source at its initial slice has the form

```text
F0=sum_w w [(2ch^2+1)U^2-1]/[8(sh^2 U^2+1)^(5/2)],
Csrc=sum_w w (2ch^2+1)/(8sh^5),
U=alpha[cosh(Yx)X0+sinh(Yx)X1]+beta X2.
```

Thus `F0=Csrc U^-3+O(U^-5)`. In the rescaled critical chart,
`U=Lsrc z_h(1+u^2)/2+alpha sinh(Yx)u+O(z_h^-1)`.
The source gap controls the expansion and its derivatives, giving
`f_infinity=8Csrc/Lsrc^3=8Asrc`. The sum can equally be the corresponding
source integral; its quadrature accuracy is not assumed in this identity.

Differentiate the invariant with source points held fixed, BEFORE
imposing the observation's critical-time relation. In covariant
observation components ordered `(t,r,Y)`, the exact critical gradients are

```text
p_t=-X2, p_r=Z/rx-X2/Nobs, p_Y=-rx X1,
p_m=-z_h(1+u^2) ell_m/2+O(1+|u|),
ell=(1,1/Nobs,0).                                           (27)
```

With observation labels a,b and source labels n',i', the leading raw
T5 term is `C_ab,n'i'=B5(0)(p_a M_bi'+p_b M_ai')`.
Contracting with the initial gradient gives the leading join integrand
`6 B5(0) F0 p_a p_b`. Every other raw structure is lower order in
`z_h` after the `dZ du/Z` measure. Using (27), its limiting density is

```text
lim_(Z->0+) dJ_ab/(dZ du)
 = -15 f_infinity ell_a ell_b/[8pi rx(1+u^2)],
lim_(Z->0+) dJ_(tt,tr,tY,rr,rY,YY)/dZ
 = -15Asrc/rx * (1,1/Nobs,0,1/Nobs^2,0,0).                  (28)
```

The second line includes the FULL angular integral. The positive tr/tt
ratio follows from the same sign of the leading p_t and p_r; rr has
its square. Since p_Y is only `-rx u`, each Y index suppresses the
rescaled density by an extra power of `1/z_h`. The angular domination
in (12) makes these limits valid after integration. In particular the
zeros of tY, rY, and YY do not require reflection in u or Yx=0.
As a separate tensor check,
`g_obs^{ab} ell_a ell_b=-1/Nobs+Nobs/Nobs^2=0`:
the complete endpoint vector is traceless. It is a coordinate tensor
endpoint of the isolated join, with no `3G` multiplier, not an entropy
coefficient or a completed causal fold.

### Sheets Beyond the Real Path

For a fixed initial source in the right wedge and `T>0`, Z decreases
monotonically and passes the two thresholds at most once. Arbitrarily
large finite Rindler time does not require arbitrarily many global-time
windings: the observation's global time remains between zero and pi/2
in this embedding chart. Nevertheless it does require the negative-x
bank in (9).

Complex modular contour motion is different. Continuing by `2pi i`
can return the embedding invariant to its numerical value while winding
its singular points. Track `(sqrt(x),sqrt(x-1),R)` along the path.
Recomputing principal roots, or replacing their product by the principal
`sqrt(d)`, loses that information. The hypergeometric equation has the
local exponent difference `-5/2` at x=0; its singular branch changes
sign on a circuit there. Integer exponent differences at infinity also
allow logarithmic monodromy. KMS is an ordered boundary-value statement,
not permission to reset every constituent of (8) to its principal value.
The modular strip deformation must carry both banks and its vertical
endpieces. Nothing here proves those endpieces vanish.

## Exact Joint Cap and Fold Identities

All equations in this section hold first at finite cutoffs and separated
complex contours. They therefore cover every finite T and s without
assuming that an isolated sharp join can be multiplied by another sharp
causal distribution. Tensor indices on an external point are spectators.
Directed measures follow one volume form; in Rindler coordinates the
time flux is `r U^{tb} partial_b f` with its coordinate Stokes sign.

For a general symmetric U,

```text
U:H[f] = div(U grad f) -(div U).grad f -(tr U)f.               (14)
```

The last two terms are zero for the COMPLETE TT kernel, including its
prescribed distributional contacts. They must be reinstated if a
regulator or approximation breaks the Ward identity.

Let E be the fixed cap domain. Define its normalized response and its
projector source by

```text
A(y)=integral_E dV_x U(y,x):H[F](x),
Q(y)=L_y A(y)=integral_E dV_x P_W(y,x):H[F](x).
```

Here `P_W=L_y U` is the matching continued projector, not an identity
delta. Applying (14) to BOTH vertices gives the exact identity

```text
D_a = -k integral_boundary(D) dSigma_m A^{mn} partial_n c
    = -k integral_boundary(D) dSigma_m
          integral_boundary(E) dSigma_a
             U^{mn,ab}(y,x) partial_b F(x) partial_n c(y).     (15)
```

This reduces the double volume to a double boundary pairing without any
homogeneous Einstein mode sum. Every face and its contour weight stays
in (15). The cap time faces are precisely the regulated, generally
nonzero J. At a finite cap width they use the exact complex endpoint
jets, not frozen initial jets. The cap spatial faces cannot be replaced
by `H[F]` until their limit is controlled. One may write
`A=B_E[U]+J_eta[U]`, and similarly
`Q=B_E[P_W]+J_eta[P_W]`, with the identical orientations and regulators.

For the gravitational form define, with the Ward review's ordering,

```text
j^a(A,V)=A^{bc} nabla^a V_bc-V^{bc} nabla^a A_bc,
S^{da}(A,V)=A^{df} V^a_f-V^{df} A^a_f,
W^a(A,V)=32piG omega_P^a(A,V)=2 nabla_d S^{da}-j^a,
div W=A:(L V)-V:(L A).
```

Take `V=H[c]`, with the scalar equation valid in the regulated bulk.
Both Q and A are TT there. Another application of (14) gives

```text
integral_D A:H[c]
 = integral_boundary(D) dSigma_a W^a(A,H[c])
   + integral_boundary(D) dSigma_a Q^{ab} partial_b c,

D_a = -k integral_boundary(D) dSigma_a
             [32piG omega_P^a(A,H[c])+Q^{ab} partial_b c].     (16)
```

Equation (16) is the requested source-contracted fold identity including
the projector/constraint term. Its sign follows from the explicitly
ordered current, not from naming a symplectic convention. Equivalently,

```text
div [W^a(A,H[c])-(A-Q)^{ab} partial_b c]=0.                   (17)
```

For example, where the controlled cap limit is `A=H[F]+J`,
`Q=H[F]+LJ`, so the conserved improvement in (17) is
`W-(J-LJ) grad c`. This exhibits the noncanonical join contribution
without pretending that either descendant is a vacuum Einstein mode.

The extra term in (16) is not a second, optional interaction vertex.
It is the exact correction to replacing the covariant Green identity
by the homogeneous Einstein cut. It may combine with other boundary
terms for a particular contraction. No assertion that it is numerically
nonzero in every final contraction is needed or justified. Its omission
as an identity, however, is invalid.

There is a useful nonvanishing discriminator for the actual preparation.
The complete kernel's local equal-time behavior gives `J|_0=0` and
`n.J|_0=0`; the temporal-source first jet is zero as in the join review.
Transversality then gives `n^2 J_nn|_0=0` in Gaussian normal coordinates.
Thus, in the controlled source-free initial neighborhood,

```text
Q_nn|_0 = H[F]_nn|_0 = (D^2-2)F0.                           (18)
```

This is not identically zero for the actual positive, nonzero, decaying
analytic F0. A positive interior maximum rules out `D^2 F0=2F0`
globally; analyticity rules out its holding on an open wedge alone.
The cap leg consequently carries a genuine constraint source on the
initial slice. Adding only homogeneous Einstein modes cannot remove it.

If a smooth window w is used instead of directed faces, the equivalent
bookkeeping is

```text
integral_D w U:H[c]
 = integral_boundary(D) w U grad c
   - integral_D (nabla_a w) U^{ab} partial_b c,

L(w C2)=w CP-2(nabla w).nabla C2-(Box w)C2.                  (19)
```

The second line includes both endpoint jumps for a finite slab. The
last two terms must not be replaced by a guessed canonical tensor
delta. Counting them AND the same sharp faces as separate corrections
would double count. Keeping all these expressions at the common
regulator avoids that ambiguity.

## A Concrete Endpoint Contact in the Causal Fold

This calculation is independent of the parent's full-g coefficients.
In a boundary Poincare chart, the scalar factor has

```text
c_f(z;t,x)=pi z^3 sgn(t) delta''(z^2+x^2-t^2).
```

For `p>0` and real k, put `lambda=sqrt(p^2+k^2)`. Its one-sided transform
is exactly

```text
integral_0^infinity dt integral_R dx exp(-p t+i k x) c_f
 = pi z^3 partial_(z^2)^2 K0(lambda z)
 = (pi/4) z lambda^2 K2(lambda z)
 = pi/(2z)-pi z lambda^2/8+O(z^3 log z).                      (20)
```

The first equality uses the elementary mass-shell integral giving K0;
the two z-squared derivatives give the second equality. Thus the
retarded scalar Poisson kernel has leading boundary source
`+pi delta(t)delta(x)/(2z)`. The advanced portion of the unwindowed
commutator has the opposite sign. The two cancel in the full commutator;
they do NOT cancel after the vertex time interval is restricted.

To avoid a product of two sharp causal distributions, first take an
external smooth compact test `j(s,Yb)` supported in `0<s0<s<s1` and set

```text
q_A(u,z,Y)=integral_(s>u) ds dYb j(s,Yb)c_f(u,z,Y;s,Yb),
q(u,z,Y)=integral ds dYb j(s,Yb)c_f(u,z,Y;s,Yb).
```

For fixed z>0 the equal-time scalar jets vanish, so applying H under
the first integral creates no interior endpoint contact. The advanced
Poisson solution q_A is smooth in the bulk, equals q near u=0, vanishes
for `u>s1`, and has the smooth boundary expansion

```text
q_A=-pi j(u,Y)/(2z)+O(z),  partial_z q_A=+pi j/(2z^2)+O(1).    (21)
```

At fixed positive radial cutoff, external smearing permits pairing the
causal tensor distribution with this smooth bulk scalar. After that
common causal boundary-value limit, the exact finite-spatial-cutoff
Ward expression is

```text
Phi_epsilon(x)=integral_(u>0,z>=epsilon) dV C2(x;y):H[q_A](y)
 = -integral_Sigma0 C2(x;0) grad q
   -integral_(z=epsilon,u>0) du dY
          epsilon [C2_x,zz partial_z q_A+C2_x,zi partial_i q_A]
   + other spatial faces.                                  (22)
```

All indices in the displayed radial term are covariant source indices;
its factor `-epsilon` includes the inverse metric and directed measure.
Before removing the imaginary regulator, differentiating the endpoint
of the defining q_A integral also produces its finite-regulator endpoint
jets. They must be kept, or accounted for by the window formula (19).
Equation (22) does not assert that those jets vanish at finite regulator.
For fixed finite times the bifurcation face is outside causal support,
and transverse ends are controlled. At an interior anchor x on Sigma0,
the first face tends to zero: the complete order-minus-two covariance
has a vanishing equal-time value as a spatial distribution. Locally its
degree-minus-one causal kernel paired over a two-dimensional causal disk
is `O(|t|)`, including its null finite parts. Its noncanonical momentum
jump is a separate issue and is not set to a canonical delta here.

The known radial coefficient suggests a particularly sharp boundary
test of (22). If its weak Lorentzian limit on this smeared domain is

```text
C2_x,zz(x;z,b)/z -> (2/pi) H_x[c_f(x;b)],                    (23)
```

with the mixed radial term controlled in the same topology, (21)-(22)
give `Phi|_Sigma0=-H[q]|_Sigma0`, and hence the canonical half-vertex
value `-3G Phi=3G H[q]` on that slice. The sign and normalization are
fixed: the radial flux is negative, not zero or half of this result.
This provides a concrete source-contracted route around the forbidden
homogeneous-mode argument.

Equation (23) is known on separated analytic boundary data from the
Euclidean inverse theorem. This audit has NOT proved its joint weak
version at the intersecting Lorentzian boundary cuts of (22). An exact
definition of its remainder, including subleading terms of (21), is

```text
R_epsilon(x;j)=H_x[q](x)
 - integral_(z=epsilon,u>0) du dY
       epsilon [C2_x,zz partial_z q_A+C2_x,zi partial_i q_A],
Phi_epsilon=-I_Sigma0-H[q]+R_epsilon+other spatial faces.      (24)
```

The products in this expression inherit (22)'s external smearing and
common prescription. Proving `R_epsilon -> 0` is the remaining
boundary-limit claim for this route. Setting z to zero at fixed imaginary regulator
would miss (20); setting the endpoint scalar to zero at fixed bulk z
and then discarding the radial face makes the same mistake.

Nor would equality of the fold's value on Sigma0 imply a homogeneous
off-slice equation. For a general observation x, its lower face in
(22) is the retained join `-J_q(x)`. Under (23) the continuation would be
`Phi(x)=-H[q](x)-J_q(x)`, with projector source
`L Phi=-H[q]-LJ_q`. Differentiating a slice-only equality and omitting
this term would erase exactly the constraint data at issue in (16).

## What the Global Extension Does Not Prove

The global initial-slice extension justifies the domains (5)-(6) and
removes a needless complement integral. It does not turn G2 into a
canonical homogeneous propagator or make J vanish. A global Cauchy
evolution in AdS still requires its reflecting conformal-boundary data.
Beyond arrival, that boundary is reached; a whole slice without its
boundary condition is not a substitute for the cap contour.

There is a tempting further simplification which is NOT established by
the preceding isolated-join bounds. In (15), the J contribution alone
has zero lower time face. If its observation-boundary limit can be
passed through its initial-slice integral, its remaining radial term
can be written as an initial-slice pairing with `H[c_f]`, using the
antisymmetry of C2 under argument exchange. This would remove the
post-arrival bulk join integral from the final contraction. The required
limit is a simultaneous observation-boundary/source-infinity limit;
the fixed-observation bounds (11)-(12) do not prove it. Retain the
radial flux of J in (15), or prove that additional joint limit. In
particular, an apparent zero or surface cancellation obtained by that
unproved swap is not a completed Figure 4(a) calculation.

The gravitational current in (16) is the bare EH P-current. On a
subregion slice its `2 nabla S` improvement supplies an edge charge
and cannot be dropped. A renormalized contour identity must add the
counterterm symplectic current, boundary-source vertices in the chosen
composite scheme, and action-derived corner momenta. These are retained
ledger entries, not parameters to fit the known bare charge. Matter
terms, the other exchange placements/topologies, interacting state and
reference variations, modular endpieces, and the HW vector/charge
translation remain separate required contributions.

No finite-time bound here is uniform as `|s|` or `|T|` tends to infinity.
In particular one cannot integrate a compactly tested identity over the
full modular range and discard the accumulating horizon or vertical
contour terms. The proposed route keeps that full range through the
regulated identities (15)-(19), with the two-sector isolated join as a
separate controlled input. Selected-diagram, renormalized full-order-G,
and new-physics completion claims remain false.

## Independent Checks Performed

Standalone in-memory SymPy checks, importing no parent modules, passed
for the embedding constraint and `Z=rx X0-B X2` in (6), the induced
measure determinant `1/kappa^2`, the arrival embedding and measure
determinant one in (5), and
`partial_(z^2)^2 K0(lambda z)=lambda^2 K2(lambda z)/(4z^2)` in (20).
The branch result (9), positivity (7), tail estimates, and current
identities are analytic deductions given above. No parent polynomial,
finite-part quadrature, numerical join value, or full test suite was
independently reproduced. Parent-reported closed-g comparisons near
`1e-50` and its prospective `T=.6` calculation are not this audit's tests.
An additional in-memory check for (26) verified the single direct
discontinuity jet `g_x(0)=15/pi`, `B5(0)=-5/(4pi)`, and the unit-gradient
contraction in (25)-(26), without reconstructing any tensor polynomial.

The parent's later update reports an UNQUALIFIED two-sector `T=.6` run:
degree 20-to-32 changes fail at about `.0033`; degree 48-to-64 passes
`1e-4` while the trace residual worsens from about `1e-6` to `5e-6`.
Its preliminary `J_tt` near `-.0026508` and `J_YY` near `-.00031305`
are not accepted values here. The parent retains the raw double-precision
branch and reports a planned higher-precision contraction/transform.
Its independent complex-kernel comparison reports old SciPy error about
`1.99e-5` near `Z=-2`, versus `2.98e-15` for the closed/raw expression;
the old implementation's use outside its qualified domain is retained
as a failed branch. The finite-epsilon Fermi-strip comparison remains
parent work in progress. None of these reports certifies the constants
in (11), the derivative errors of a finite-part interpolant, or the
joint boundary remainder (24).
The parent also reports retaining a wrong relative-Y-sign contraction
with about ten percent error, whose corrected form agrees with its full
tensor evaluation to about `3e-16`. This is parent evidence, not an
independent run. Its critical-chart implementation and extended-precision
transform controls remain parent work; (25)-(26) are this audit's
independent correction to the proposed critical radial asymptotic.

Final freeze: the full-component endpoint (28) and source coefficient
were checked independently with in-memory exact algebra. Observation
derivatives, all six rank-one components, their trace, the scalar
source asymptotic, and the angular normalization passed. An initial
structural-equality assertion needed algebraic simplification of its
equivalent radial expression; no formula or target changed. No parent
coefficient implementation or numerical suite was run. The parent now
reports that its extended numerical repair passes degree 48-to-64 at
about `1e-8` relative and trace `2.3e-10`; the earlier precision failures
and wrong-zero endpoint branch remain retained parent work. These
reported improvements do not prove the joint boundary remainder (24),
which remains open. This closes the bounded independent review without
a full-fold or selected-diagram completion claim.
