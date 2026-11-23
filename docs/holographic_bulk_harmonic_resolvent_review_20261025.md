# Independent review of the harmonic resolvent assembly

2026-10-25. Independent bounded proof challenge. An initial provisional note
was saved before the detailed audit; this version incorporates the parent's
subsequent vacuum and scalar-cancellation supplements. Only this file is
written. The accepted kappa=8piG, action, gauge, and original source are kept.

**Accept the full Euclidean inverse, its coefficients, and the scalar
cancellation on the complete-H3 domains specified below.** The projection is
a bounded order-zero operator on L2; it need not act on differentiable sources
only. The old mass2 vector results do not prove a parameter family. Sections
5–6 supply the bounded Euclidean family and the nearby-mass Poincare mode
extension needed to differentiate it.

**The explicit vacuum supplement advances beyond a symbolic replacement of
TT inverses.** Its full analytic boundary value, homogeneous equation, support,
and complete local parametrix suffice for causal identification in interior
causally convex regions. Identification across conformal-boundary reflections
also requires the stated reflecting domain. Polynomial boundary-value bounds
and a local parametrix alone do not establish that global domain or determine
a vacuum two-point function among all bisolutions.

The cancellation leaves a transverse vector square, but its continuation must
retain its massless-projector subtraction. It cannot be replaced by the
derivative of the two Proca polarizations while leaving the other scalar terms
unchanged. No physical cut, full-source spacetime identity, or novelty is claimed.

## 1. Inputs and conventions

Read the [resolvent candidate](holographic_bulk_harmonic_resolvent_candidate_20261025.md),
[Euclidean extension](holographic_bulk_harmonic_euclidean_extension_20261025.md),
[cut reduction review](holographic_bulk_cut_reduction_review_20261025.md),
[October 4 vector construction](holographic_bulk_full_window_review_20261004.md),
and [vector protocol](holographic_bulk_vector_domain_protocol_20261004.md).
The [October 9 domain argument](holographic_bulk_euclidean_domain_argument_20261009.md)
and [finite-regulator TT domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
supply the complete-H3 form and TT realization. Subsequent inputs are the
[vacuum candidate](holographic_bulk_harmonic_vacuum_candidate_20261025.md),
[scalar cancellation](holographic_bulk_harmonic_scalar_cancellation_20261025.md),
and [literature comparison](holographic_bulk_harmonic_literature_check_20261025.md).
The old vector and TT scripts were read, not executed or modified.

Use Ric=-2g, scalar L0=-Box, Gm=(L0+m)^-1, and delta=-div on one-forms.
Every mass label below denotes MASS SQUARED. Let H be the scalar Hessian,
g^dagger=tr, Rv=2 nabla_(a v_b), and

```text
F=div-d tr/2,       F^dagger u=-nabla_(a u_b)+g_ab div(u)/2,
R^dagger=-2div,     A=F R=Box_vector-2=-A_v,
E_H=E+F^dagger F,   E R=0,           E_H R=F^dagger A.       (R1)
```

Daggers initially mean Euclidean L2 adjoints. Lorentzian use below means
formal differential transposes, with source measures and index placements
continued together. They do not turn a retarded inverse into another retarded
inverse by taking its Hilbert adjoint.

## 2. The full inverse is a bounded operator identity

Take the complete-H3 Sobolev spaces of the indicated bundles, using form
closure from compact smooth sections. The positive one-form operator has

```text
Delta_1=d delta+delta d=-Box_vector-2,
A_v=Delta_1+4 >=4.
```

The weaker bound A_v>=2 would already suffice. Complete-space elliptic
regularity and coercivity give A_v^-1:H^s -> H^(s+2), in particular for
s=-1,0,1. Thus

```text
F:L2 -> H^-1,    A_v^-1:H^-1 -> H1,    R:H1 -> L2,
P=1+R A_v^-1 F:L2 -> L2,
P^dagger=1+F^dagger A_v^-1 R^dagger:L2 -> L2.              (R2)
```

These maps also preserve H2. Calling P order zero is therefore justified by
an actual Sobolev bound, not just by formal derivative counting. P is generally
an oblique projection. On these weak domains,

```text
F P=0,      P R=0,      P^2=P,      R^dagger P^dagger=0.
```

In particular P^dagger J is a conserved L2 tensor for every J in L2.
No L2 divergence of J is required; its distributional H^-1 divergence suffices.

Define U_TT as the complete-H3 TT inverse followed by the orthogonal L2 TT
projection. The reducing-subspace and regularity argument in the October 15
review gives U_TT:L2 -> H2. With the already established conserved-source
identity for D_L=4kappa U_TT-2kappa g G3 tr, both terms in

```text
D_*=P D_L P^dagger+2kappa R A_v^-2 R^dagger               (R3)
```

map L2 into H2. For the second term the explicit chain is
L2 -> H^-1 -> H3 -> H2. Equivalently it is 2kappa K K^dagger with
K=R A_v^-1, a bounded map between the appropriate L2 bundles; its sign is
positive for positive kappa. All equalities can first be checked on smooth
data and extended by these estimates.

For a general L2 source, the exact equations are

```text
E_H P D_L P^dagger J = E D_L P^dagger J = 2kappa P^dagger J,
E_H (2kappa R A_v^-2 R^dagger J)
 =2kappa F^dagger A^-1 R^dagger J=2kappa(1-P^dagger)J.
```

The sign uses A A_v^-2=-A_v^-1=A^-1. It is not permissible to replace this
with +A_v^-1. Hence E_H D_*=2kappa I on all L2 symmetric sources. The known
full tracefree/trace inverse is unique in its H2 operator domain, so

```text
D_*=D_H=4kappa L_tf^-1 Pi_tf-(8kappa/3)g G4 tr,
L_tf=-Box_tensor-2 on the entire tracefree bundle,
||D_H||_(L2->L2)<=4|kappa|.                              (R4)
```

This also proves the left-inverse statement on D(E_H). The two summands of
(R3) by themselves do not need to satisfy the sharp bound in (R4). The
quadratic gauge-coordinate form ||A v||^2/(4kappa) has inverse
2kappa A_v^-2, agreeing with (R3). No extra factor of two, sign change in
the conformal sector, or positive metric probability interpretation follows.

These are complete-space domains. They do not silently impose the same
adjoints on an RT face or on a finite region with an unspecified boundary form.

## 3. Scalar expansion, trace, and Ward checks

The intertwining A_v^-1 d=d G4 and F(g f)=-df/2 imply

```text
P(g f)=B f,          B=g-H G4,          F B=0,
D_H=4kappa U_TT-2kappa B G3 B^dagger
                         +2kappa R A_v^-2 R^dagger.      (R5)
```

Both source and observation TT properties are used to remove P and P^dagger
from the TT factor. The Euclidean realization has these properties. The bare
name of a Lorentzian TT kernel would not establish them.

B and B^dagger are bounded on L2. In particular H G4 is bounded by scalar
elliptic regularity (also by the integrated Bochner Hessian identity); its
adjoint G4 H^dagger is interpreted by duality on H^-2 data. The resolvent
identities are exactly

```text
G3 G4=G3-G4,
G4 G3 G4=G3-G4-G4^2.                                    (R6)
```

They give all four signs in candidate equation (3). An operator-domain
qualification is essential: H(G3-G4-G4^2)H^dagger means the COMBINED
order-minus-six scalar resolvent. Its full tensor order is minus two.
The three separately written pieces H G3 H^dagger, H G4 H^dagger, and
H G4^2 H^dagger are not three independently bounded order-minus-two maps.
Likewise retain the combined order-minus-four G3-G4 in the cross terms.

For tau=tr J and sigma=div div J=H^dagger J, distributionally,

```text
B^dagger J=tau-G4 sigma,       tr B=4(1-G4),
(1-G4)G3=G4,
tr[-2kappa B G3 B^dagger J]=-8kappa G4 tau+8kappa G4^2 sigma,
tr[2kappa R A_v^-2 R^dagger J]=-8kappa G4^2 sigma.
```

The double divergences cancel, leaving

```text
tr D_H=-8kappa G4 tr,
F D_H=2kappa A^-1 R^dagger=4kappa A_v^-1 div.             (R7)
```

The second identity follows directly from F P=0, and has the accepted
positive sign when expressed with A_v. The response R_H=D_H/2 consequently
obeys E_H R_H=kappa I and F R_H=2kappa A_v^-1 div. The vector-square source
slot vanishes for complete conserved sources; it does not vanish for a
windowed source merely because its unwindowed ancestor was conserved.

## 4. Accept the scalar-square cancellation, with a projector qualification

The complete-H3 scalar gap L0>=1 can be seen directly on compact functions
in upper-half-space coordinates:

```text
<u,L0 u>-||u||^2
 =integral [z |partial_z(u/z)|^2+z^-1 |partial_X u|^2] dz d^2X >=0.
```

Thus G0 is bounded. With Q=d L0^-1/2 an isometry onto the closed exact
one-form subspace,

```text
P_L=Q Q^dagger=d G0 delta,       P_T=1-P_L                (R8)
```

are genuine bounded orthogonal L2 projections. Their distributional formulas
do not assume delta v is in L2. They concern H3 one-forms, not an independent
choice of initial-slice harmonic forms.

Using R d=2H and delta R^dagger=2H^dagger gives exactly

```text
2kappa R A_v^-2 P_L R^dagger=8kappa H G0 G4^2 H^dagger,
G0 G4^2=(G0-G4)/16-G4^2/4.
```

The G4^2 term cancels its opposite in (R5). Set S_s=H-g Box/3 and
Z_s=-G3+G0/4+3G4/4. The resulting full identity is

```text
Z_s=3G0 G3 G4,
D_H=4kappa U_TT+2kappa R A_v^-2 P_T R^dagger
           +6kappa S_s G0 G3 G4 S_s^dagger
           -(8kappa/3)g G4 tr.                          (R9)
```

No source conservation is used. A coefficient check with scalar spectral
variable l is particularly transparent:

```text
(-G3+4G0)G4^2=Z_s,
l Z_s/3=G3 G4,
-4G4/3+l^2 Z_s/9=-G3.
```

These are respectively the Hessian--Hessian, cross, and pure metric
coefficients. All were checked by exact rational simplification.
For L2 operator bounds keep Z_s as the combined order-minus-six expression;
S_s G0 S_s^dagger alone is not a bounded L2 summand of this decomposition.

The normalized scalar-sector check also passes. Bochner gives
H^dagger H=L0^2+2L0, and trace removal subtracts L0^2/3, so

```text
S_s^dagger S_s=(2/3)L0(L0+3),
L_tf S_s=S_s(L0+4).                                    (R10)
```

The second identity follows by commuting Box through the Hessian at Ric=-2g.
It fixes the coefficient 6kappa in (R9). Similarly on transverse vectors,
R^dagger R=2A_v and L_tf R=R A_v; the normalized vector-derived tensor
projection is (1/2)R A_v^-1 P_T R^dagger, giving exactly the coefficient
2kappa of its inverse block. Both derived blocks have zero trace.

As an independent Ward check, F S_s=-(2/3)d(L0+3). In (R9) the pure-trace
and scalar-derived contributions combine to -4kappa d G0 G4 sigma, which
is 4kappa A_v^-1 P_L div J. The transverse vector contribution is
4kappa A_v^-1 P_T div J. Thus the simplification preserves (R7).

**Continuation qualification.** Write a=mu+2 and M_a=delta d+a, the Proca
operator. The complete-space identities, on their common domains, are

```text
V_mu=(-Box_vector+mu)^-1=(Delta_1+a)^-1,
M_a^-1=V_mu+a^-1 d G_a delta,
V_mu P_T=M_a^-1-a^-1 d G0 delta,
V_mu^2 P_T=M_a^-2-a^-2 d G0 delta.                       (R11)
```

Consequently the transverse square in (R9) is not simply the square of a
Proca inverse on arbitrary sources. If C_M,a is the normalized causal Proca
kernel, the continued transverse resolvent and its differentiated kernel are

```text
C_T,mu=C_M,a-a^-1 d C0 delta,
-partial_mu C_T,mu=-partial_a C_M,a-a^-2 d C0 delta.       (R12)
```

The same statement holds for consistently continued W boundary values. The
second term is indispensable if one builds the first from the two Proca
polarizations. At a=4 its metric image is -(kappa/2)H C0 H^dagger. This
cancels the +(kappa/2)S_s C0 S_s^dagger in the scalar sector, because
Box C0=0 distributionally and hence S_s C0=H C0. This cancellation is a
useful check on a complete causal assembly. For Euclidean or individually
retarded inverses Box G0=-I; their contact terms must first be retained.
One may instead keep (R9) intact and differentiate V_mu P_T directly.

Thus only the transverse vector mass derivative is needed in (R9), exactly
as the supplement says. This does not authorize dropping the projector part
of that transverse inverse. No massless physical sector has been added.

## 5. A bounded full-vector Euclidean parameter family

The October 4 review and its protocol use Bessel orders 2 and sqrt(5),
Gram weights (1,4,-4), and the operator -Box_vector+2. These are mass2
statements. They are not an analytic-family proof and cannot be cited as one.
There is, however, a direct complete-H3 construction requiring no new scan.

Let a=mu+2 and keep Delta_1, its domain, and the projections (R8) fixed.
For complex |mu-2|<1, define

```text
V_mu=(Delta_1+a)^-1,
||V_mu|| <= 1/(4-|mu-2|),
V_mu=V_2 sum_(j>=0)[-(mu-2)V_2]^j,
partial_mu V_mu=-V_mu^2.                               (R13)
```

The series converges in bounded L2 operator norm, and elliptic regularity
gives local bounds into H2 and on the Sobolev scales used in (R2). The
underlying operator domain is the same complete-space H2 domain: the
parameter changes a bounded zeroth-order term. This is a genuine holomorphic
resolvent family, stronger than differentiating a separated-point formula.

Its bounded parameter-dependent decomposition is

```text
V_mu=(Delta_1|ker(delta)+a)^-1 P_T + Q G_a Q^dagger,
V_mu P_L=d G_a G0 delta,
-partial_mu V_mu
 =(Delta_1|ker(delta)+a)^-2 P_T + Q G_a^2 Q^dagger.       (R14)
```

Here Q=d L0^-1/2 is independent of mu and has norm one. No inverse divergence
or unbounded polarization extraction is being asserted on arbitrary L2
vectors. Exact and co-closed subspaces reduce Delta_1; possible harmonic
one-forms, if relevant in another geometry, belong to the latter and are not
discarded. On the current complete H3 the shifted operator is invertible
without a separate zero-mode choice.

Equation (R11) follows either from (R14) or by multiplying
V_mu+a^-1 d G_a delta by M_a. It also fixes the longitudinal derivative:

```text
V_mu=M_a^-1-a^-1 d G_a delta,
V_mu^2=M_a^-2-a^-2 d G_a delta-a^-1 d G_a^2 delta.        (R15)
```

Both explicit inverse powers of a and the scalar mass a must be
differentiated. The separate terms in (R15) have cancellations on exact
sources; their combination is the smoothing full square. This explains
precisely why a derivative of a single Proca polarization is insufficient.

## 6. Nearby-mass Poincare vector modes and local distribution bounds

Here is the corresponding bounded extension of the old mode calculation.
It concerns the declared regular normalizable Poincare realization with no
extra horizon data. It is not a proof about every reflecting gravitational
boundary prescription.

For real mu near 2 put a=mu+2, nu=sqrt(a), rho=sqrt(a+1),
omega^2=k^2+lambda^2, and

```text
f=J_nu(lambda z),       h=z J_rho(lambda z),
b1=(k f/lambda,-omega f/lambda,0),
b2=(z omega f'/lambda,-z k f'/lambda,-i z lambda f),
bL=(-i omega h,i k h,h').                               (R16)
```

The full rough-vector component equations are the old equations with 4
replaced by a tangentially and 5 by a+1 radially. Substitution gives

```text
(-Box_vector+mu)b_i=0,
div b1=div b2=0,        div bL=a h.
```

All nine component residuals and all three divergence residuals were checked
as exact symbolic expressions in the free parameter a. The field strengths
used for the Proca normalization are

```text
F_tx[b1]=i lambda f,    F_tz[b1]=-k f'/lambda,
F_tx[b2]=0,             F_tz[b2]=-a omega f/(lambda z).
```

The unequal-radial-parameter Gram calculation works unchanged with
A_nu=-partial_z^2-z^-1 partial_z+a/z^2, since
[A_nu,z partial_z]=2A_nu. It gives

```text
(u_i,u_j')_v=(2omega/lambda)delta(lambda-lambda')
                         diag(1,a,-a)_ij,              (R17)
u_i=exp(-i omega t+i k x)b_i.
```

The three Gram integrands and the radial commutator were also checked
symbolically. The negative longitudinal weight follows from
(d phi,d psi)_v=-a(phi,psi)_scalar; mixed transverse/gradient products
vanish by the same wavepacket integration by parts as at mass2. Thus the
full causal mode weights are (1,1/a,-1/a), not (1,1/4,-1/4) held fixed.

Completeness extends locally in the parameter rather than being inferred
from these residuals alone. For a homogeneous full-vector solution,

```text
phi=div B/a,       (-Box+a)phi=0,
B_T=B-d phi,      div B_T=0.                            (R18)
```

This solution decomposition uses derivatives and is not a bounded
projection on arbitrary spacetime L2 data; the bounded Euclidean statement
is (R14). For transverse Fourier solutions the radial component is
z J_nu(lambda z); subtracting b2 leaves b1. The gradient branch is exactly
h=z J_rho. For mu in a small interval about 2 both orders exceed 1. The
radial Friedrichs forms

```text
integral_0^infinity [z|f'|^2+nu^2 z^-1|f|^2] dz
```

have the same closure and equivalent form norms as nu varies over a compact
positive interval. The singular endpoint remains limit point here; infinity
is limit point. The regular I branch at negative radial spectral parameter
grows at infinity, the K branch fails the zero-endpoint domain, and the
zero-energy powers fail at opposite endpoints. Hence no discrete or zero
mode appears during this variation. The same Bessel transform argument
used in the old review applies to every nearby real parameter.

The resulting full causal kernel is therefore the old antisymmetrized
three-family sum with (R16)–(R17). Its lower-index Cauchy normalization is

```text
C_v,mu|equal-time=0,
partial_t C_v,mu|equal-time
 =eta_ab/z_X delta(z_X-z_Y)delta(x_X-x_Y),                (R19)
```

independent of mu. In particular the equal-time Proca/longitudinal t-z
contacts cancel with coefficients 1/a and -1/a at every nearby mass.
One must retain the complex polarizations in the antisymmetrized sum.

There is also the needed local parameter-uniform distribution estimate.
On a sufficiently small complex mu disk, choose the branches of nu and rho
from their positive real values. Uniformly on smaller compact parameter sets,
the Bessel power series at 0 and large-argument expansion give, for each
fixed number j of order derivatives,

```text
|partial_nu^j J_nu(r)| <= C r^Re(nu)(1+|log r|^j),       0<r<=1,
|partial_nu^j partial_r J_nu(r)|
 <= C r^(Re(nu)-1)(1+|log r|^j),                        0<r<=1,
```

and polynomial bounds for r>=1. On compact interior z sets these give
threshold powers lambda^(Re(nu)-1) for transverse tangential modes and
lambda^Re(rho) for the longitudinal radial mode, multiplied by polynomial
omega,k weights and harmless logarithms. Re(nu)>1 makes the threshold
integrable even after differentiating the parameter. The measure satisfies
lambda/omega<=1. At large frequencies, smearing in compact t,x tests
produces arbitrarily rapid Fourier decay. Any prescribed finite number of
observation derivatives costs only additional polynomial weights.

Thus the full mode sum and its mass derivatives are continuous distributions
on compact interior tests, locally uniformly in the parameter. For complex
mu, analytically extend the real-mass negative-frequency partner by reversing
i and the frequency signs, not by conjugating mu. The same bounds give a
weakly holomorphic family. The positive-frequency sum at t-t'-i epsilon has
exponential damping exp(-omega epsilon), and therefore a polynomial bound
as epsilon decreases to zero. This supplies the local analytic family
missing from the fixed-mass protocol. It does not supply uniform estimates
on the original noncompact source pairing or at a joint RT/boundary limit.

At fixed normalizable reflecting domain, differentiation of the inverse
equation and causal uniqueness give

```text
-partial_mu V_mu^R=(V_mu^R)^2,
-partial_mu C_v,mu=(V_mu^R)^2-(V_mu^A)^2.                (R20)
```

The superscript 2 means composition on the extended causal source domain.
The expression is not C_v,mu composed with itself. In the mode formula the
derivative acts on nu, rho, and 1/a as well as on both mode slots. Derivatives
of normalizable powers produce z^nu log z terms. They remain in the common
nearby radial form domain; demanding the absence of these logarithms would
incorrectly exclude the derivative being constructed.

For the simplified inverse, use (R12), or subtract the exact sector from
this full family before differentiating. This section establishes local
distributional parameter control; a different global analytic continuation
still has to be matched to the declared Euclidean and Lorentzian domains.

## 7. Retarded composition: exact RHS and the actual source domain

For the bare retarded-replacement argument in the original candidate, write

```text
A_R^-1=-V_2^R,
P_R=1-R A_R^-1 F,
P_R,right=1-F^dagger A_R^-1 R^dagger.                    (R21)
```

The right map uses the SAME retarded inverse. It is the algebraic source-side
map, not the adjoint of P_R; that adjoint would contain an advanced inverse.
The identities F P_R=0 and R^dagger P_R,right=0 require two-sided Green
identities and the derivative intertwinings on the actual causal domain.

For J compactly supported and smooth in the interior, P_R,right J usually
has a noncompact future tail. Thus a conserved-source identity for D_L^R
proved only on compact conserved sources does NOT suffice. It must extend
to these past-compact causal images, and further compositions must remain
defined in the common reflecting source/solution spaces. On a finite time
slab these can be phrased as the corresponding boundary-energy/distribution
spaces with vanishing incoming past data. There is no claim of a bounded
retarded inverse on unrestricted spacetime L2 here.

The standard extension and composition framework on globally hyperbolic
spacetimes is spelled out in [Bär, Theorem 3.8, Corollaries 3.11–3.13 and
Lemma 4.1](https://arxiv.org/pdf/1310.0738). Open AdS with a timelike conformal
boundary is not directly covered by that boundaryless theorem: the reflecting
initial-boundary problem and its extended causal domain must be specified.
In particular a causal interval that reaches z=0 need not be compact as a
subset of the open Poincare patch.

Under precisely these hypotheses, the original proof gives

```text
D_H^R=P_R D_L^R P_R,right+2kappa R(V_2^R)^2 R^dagger,
E_H D_H^R=2kappa I_sym delta_g,
supp(D_H^R J) subset J^+_reflecting(supp J).              (R22)
```

Differential operators preserve support, and successive RETARDED Green maps
preserve future support. Mixing a retarded left map with its advanced
adjoint would lose this argument. The right side is the full symmetric
identity delta, not a TT or conserved-source projector. With both source
indices lowered it is g_a(c g_d)b delta_g, with the coincident metric/index
identification understood. The response D_H^R J/2 has RHS kappa J.

Subtract the advanced construction only AFTER all retarded and advanced
compositions have been formed. Then E_H C_H=0, while
F C_H=4kappa C_v,2 div. A fixed-fold causal convolution is homogeneous in
its observation argument; it is not globally a sourced retarded solution.
This preserves the distinction in the cut review's H10 without redoing the
ordered source work.

Equations (R21)–(R22) remain a conditional theorem if D_L^R or U_TT^R is
only an unproved symbol. The explicit full-Euclidean boundary-value route
in the next section can construct a bulk Green pair without assuming that
independent TT causal inverse. These are different proof routes.

## 8. Audit of the concrete vacuum continuation

The vacuum supplement specifies actual functions, not just U_TT^R by name.
The TT generating function read in the old script is

```text
g(x)=3(2x-3)/(32pi x^(5/2)sqrt(x-1))
                       -3 hypergeom(2,4;7/2;1-x)/(10pi),
G_2=4G_5-3G_4.
```

Reusing the qualified Euclidean TT proof with this corrected coefficient is
legitimate. The script's x>1 validation guard is not a claim about analytic
continuation and is not changed or bypassed by a numerical run here. The
parent's path x=(1+Z_epsilon)/2 specifies an analytic extension of the written
functions and complete bitensor. It does not license importing a different
printed TT coefficient from Faizal or from the earlier source.

The branch prescription must be applied to the complete expression, including
the bitensor square roots and parallel propagator. The rational/algebraic
factors and the hypergeometric regular singular points have finite power/log
growth at the direct and reflected fronts. Their finite derivatives have
the same kind of local bound. The vector family in section 6 supplies the
corresponding local polynomial boundary-value control for its mode realization.
These are sufficient local distribution bounds, provided the vector family
is matched to the SAME Euclidean inverse and time-index continuation. No
product of already singular Lorentzian distributions is needed: sum and
differentiate the analytic kernels first, then take their boundary value.

For scalars the derivative is explicitly

```text
-partial_m G_m^E(d)=d exp(-nu d)/(8pi nu sinh d),
nu=sqrt(1+m).                                           (R23)
```

For t>t', d approaches i theta at Z=cos(theta) and u+i pi at
Z=-cosh(u); for the opposite ordering use the opposite imaginary signs.
Thus differentiating retains both the reflected exponential and its
mass-dependent phase. Replacing d with a freshly chosen real distance on
the reflected branch would be wrong. The scalar-square derivative is
unnecessary in (R9), but (R23) checks the original expression.

There are four separate local claims to verify.

1. **Existence as a bidistribution.** Polynomial growth in epsilon on compact
   tests supplies the boundary value of the holomorphic kernel; all indicated
   finite derivatives and sums can be taken distributionally. A separated
   formula at Z=+/-1 is not the definition of a front distribution.
2. **Full homogeneous equation.** E_H D_H^E=0 off the Euclidean diagonal
   continues as an analytic identity for the COMPLETE sum. Passing to the
   boundary value gives E_H W_H=0 distributionally. The individual TT term
   has a nonlocal projector RHS and is not a homogeneous local graviton
   inverse by itself. Cancellation in the full sum is essential.
3. **Causal support.** For spacelike separated interior points Z>1. With all
   Wick index pullbacks included, the Lorentzian tensor structures and scalar
   coefficients are real there and the two orderings have the same boundary
   value. Therefore C_H=i(W_H-W_H^op) vanishes on that open set. Reflected
   fronts Z=-1 and their tails are inside the allowed causal region and
   are retained. W_H itself need not vanish spacelike.
4. **The complete contact.** The local parametrix of the full inverse must
   be continued with its remainder, not reconstructed from a TT oscillator
   count or from individual differentiated scalar singularities.

The fourth claim has a particularly direct check. To avoid confusing the
gauge projection P with a wave operator, call the latter mathcal P:

```text
S=I-g tr/2,           S^-1=I-g tr,
mathcal P=-Box_tensor-2+2g tr,
E_H=(1/2)S mathcal P,
D_H^E=4kappa mathcal P_E^-1 S^-1.                        (R24)
```

The tracefree and trace eigen-operators of mathcal P are exactly L_tf and
L0+4, so (R24) follows from (R4) with no new gauge choice. Its local leading
singularity is 4kappa S^-1/(4pi r), with the coincident bundle identity and
parallel transport understood. The controlled analytic local parametrix
then gives, with future unit normal and the causal convention of (R22),

```text
C_H|_(Sigma x Sigma)=0,
nabla_n C_H|_(Sigma x Sigma)
 =4kappa (I_sym-g tensor g) delta_Sigma.                 (R25)
```

This is all six symmetric components. Its trace is -8kappa times the scalar
jump. In Poincare t coordinates, with the two source indices raised, the
ordinary time derivative is

```text
partial_t C_H,ab{}^cd|equal-time
 =4kappa z_X[delta_(a^c delta_b)^d-g_ab g^cd]
              delta(z_X-z_Y)delta(x_X-x_Y).             (R26)
```

Here delta_Sigma=z_X^2 delta(z_X-z_Y)delta(x_X-x_Y) and
n=z_X partial_t. With all four indices lowered the bracket becomes
eta_a(c eta_d)b-eta_ab eta_cd and the prefactor is 4kappa z_X^-3.
The vanishing initial value removes connection terms in this conversion.
Equations (R25)–(R26) agree with the candidate's required normalization.

For a homogeneous C_H with causal support and (R25), multiplying by
Theta(t-t') gives a retarded BULK fundamental solution with precisely
2kappa I_sym delta_g; its advanced partner is -Theta(t'-t)C_H. There is no
extra delta-prime source because the initial value vanishes. The opposite
slot equation follows from the same continued symmetric inverse. Thus the
explicit analytic route can yield a free indefinite bulk Green pair without
assuming the missing TT retarded kernel as an input.

**Answer to the parent's sufficiency question:** polynomial boundary values
plus a local elliptic parametrix are not sufficient by themselves. Together
with the continued full homogeneous equation, the causal support check,
the correctly normalized contact, and local wave-equation uniqueness, they
are sufficient for identification on a causally convex globally hyperbolic
INTERIOR region. There is no remaining polarization-counting obstacle there.
The complete Euclidean analytic prescription also specifies a particular W;
the local parametrix alone would not select it among smooth bisolution
additions with the same short-distance behavior.

For the whole Poincare patch after reflection, even compact interior tests
can see the boundary. Local support and initial jumps do not exclude an
incoming homogeneous boundary contribution supported only after a reflected
null front. Such a term can be smooth near the interior diagonal and have
zero interior equal-time data. It is excluded by the prescribed reflecting
trace/domain and no-extra-horizon-data condition, not by the principal
parametrix. This is a concrete limitation of the inference, not a proposal
to add such a term or change the source.

Accordingly the vacuum supplement's CONDITIONAL causal uniqueness statement
is correctly scoped. The remaining global verification is to put the full
continued tensor sum, including parameter derivatives and possible
normalizable logarithms, in that reflecting domain and use its uniqueness
theorem. Do not impose a stricter pure-power condition on separate pieces
whose boundary terms cancel. A Poincare branch prescription is also not by
itself a specification of all winding sheets on global covering AdS.
The canonical normal jump also does not select a finite-region symplectic
potential: an exact current improvement can survive as an RT boundary
integral. The parent's separate current/join work retains that obligation.

## 9. What is established and what remains separate

| Claim | Review result |
| --- | --- |
| Exact unrestricted Euclidean inverse (R3) | Accepted as a bounded L2-to-H2 identity, equal to the full block inverse. |
| G3/G4 expansion, signs, trace, Ward identity | Accepted with combined resolvents and distributional source derivatives. |
| Scalar-square cancellation and sector coefficients | Accepted; no longitudinal vector contribution was omitted. |
| Full-vector mass family near mu=2 | Bounded Euclidean holomorphic family and local Poincare distributional parameter extension supplied here. |
| Remaining transverse derivative | Accepted with its projector subtraction (R11)–(R12), or by differentiating the projected full family. |
| Retarded replacement with an unspecified TT kernel | Conditional on its conserved-source identity on the extended causal domain. |
| Explicit full Euclidean boundary-value continuation | A concrete local bulk construction route; no standalone TT numerical test is required. |
| Same reflecting Green pair throughout Poincare | Requires the full continued boundary-domain verification; local jumps/support alone do not prove it. |
| Noncompact original source, ordered contour, RT/ghost/physical cut | Not established by this review and not duplicated here. |

The parent's restricted Faizal scalar comparison is consistent with the
independently derived (R9)–(R10). The literature note's BRST comparison is
context for (R7), not a substitute for its derivation. No wholesale adoption
of another paper's TT formula or different gauge is involved. The main
Euclidean construction and the explicit resolvent derivatives have prior
literature context; this review makes no originality claim.

Validation was limited to exact small symbolic algebra: nine generic-mass
vector equations, three divergence identities, field strengths, three Gram
integrands, the radial commutator, and scalar rational identities. The listed
residuals all vanished exactly. Markdown fences, equation labels, and local
links were checked as well.
No numerical campaign, parent report replay, TT script execution, agent,
source modification, or other file edit was performed. These exact checks
support the displayed algebra; the functional assertions rely on the domain
and distribution arguments above, not on a passing symbolic test alone.
