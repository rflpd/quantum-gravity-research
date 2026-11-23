# Original ordered source: gauge Ward identity and the initial interface

2026-10-25. Completed bounded sidecar. W1–W33 and their qualifications were
read and accepted by the parent, which retained the finite-jump corrections
in its I9/I10 addendum. Only this file was written; the completed ordered-row
review and all earlier files are preserved. No numerical campaign, agents,
change of source, or physical-cut vanishing claim.

**Disposition.** The completed interior evolution tree leaves the signed
initial source `div T_eff|root=-q delta_Sigma`, with q given by the actual
two-angle Wick tensor W12. The rows and imaginary branches cancel the
final fold face; they do not erase the initial charge, lateral flux or
cut/gluing variation. W21–W28 give the source-dependent interface and
regulator functionals. The parent's I1–I8 root-to-constraint linkage is
accepted with the explicit finite-jump correction W32 (or with that
correction included in its declared F_rem). No physical full-cut Ward
vanishing follows without the remaining matching.

## 1. Conventions and the finite identity that fixes the problem

Use the original same-c source, both finite endpoint densities, fixed C0,
and the geodesic rows G1–G14 of the
[ordered-row review](holographic_bulk_ordered_geodesic_row_review_20261025.md).
Write `R v=Lie_v g`, `F h=div h-d tr(h)/2`, `A=F R=Box-2` and
`R^dagger=-2 div`, with kappa=8piG. The parent's full inverse has

```text
F D_H=2kappa A^-1 R^dagger.                                  (W1)
```

This is the complete-domain kernel identity in the
[resolvent candidate, lines 106–119](holographic_bulk_harmonic_resolvent_candidate_20261025.md).
It does not set the right side to zero on a windowed or open-cut source.
Continuation, ghosts and finite regulators must obey the same identity
or retain their defect.

On a common finite scalar contour space let `K_C` include the measures,
oriented action, and declared cut realization; `G_C=K_C^-1`. A row
`ell_c` includes the full normal/cap/heat source. Let `B_v` be the scalar
coordinate transformation matrix, including the variation of its basis.
Define its two *computable defects*

```text
e_c[v]=ell_c'[R v]+ell_c B_v,
J_v=K_C'[R v]+B_v^T K_C+K_C B_v.
```

Here K_C is the actual invertible finite Gaussian precision, including
its regulator. If a separate filter changes G_C, its derivative must be
included or its effective inverse used; see section 3. Then the exact
original mean-source Ward derivative is

```text
Gamma_c[v]:=(1/sqrt(2)) partial_(R v)(ell_c G_C ell_c^T-C0_cc)
 =(1/sqrt(2)) {e_c G_C ell_c^T+ell_c G_C e_c^T
                         -ell_c G_C J_v G_C ell_c^T}.       (W2)
```

This is a bilinear transpose, not a new Hermitian pairing. It follows by
substitution in the accepted full contour covariance derivative, and
includes both rows. It is not an assertion that e_c or J_v vanish at a
cut. Their source-path, projection and interface content is made explicit
below. A fixed C0 has zero derivative; scalar conditional normalization
must not remove the h-dependent preparation mean before the metric is
integrated.

## 2. Concrete endpoint cancellation and the open initial-cut term

For a smooth vector v with the declared trivial boundary anchor and
convergent radial integrals, the explicit xi of G1 gives
`xi[R v](p)=v(p)`. Thus, before any source limit,

```text
delta_g O_c[R v]=-integral dmu_c(p) v^mu(p) partial_mu phi(p),
delta_g Q_c[R v]=-(1/sqrt(2)) integral dmu_c(1)dmu_c(2)
 {v_1.grad phi_1 phi_2+phi_1 v_2.grad phi_2}.               (W3)
```

All products have the three-slot/angular prescription of G3 and
G11–G12. This cancels the scalar Lie variation of the SAME two endpoints.
It does not justify moving the path metric to an endpoint angle.

The transfer identity exposes what remains at an open cut. If
`[G_v(z),Phi]=Lie_v Phi` and the purely covariant Hamiltonian change on a
segment is `delta H=partial_z G_v+[H,G_v]`, then

```text
delta U(b,a)=-G_v(b) U(b,a)+U(b,a) G_v(a).
```

At an internal scalar insertion the adjacent segment terms give
`+[G_v,Phi]`, which cancels its row (W3). A transported operator based at
an unintegrated root therefore retains

```text
delta Q_12,s|covariant,open =-[G_v(0),Q_12,s].               (W4)
```

For the original two-angle source, the two imaginary branches from the
midpoint and the real modular trunk are precisely the oriented Duhamel
segments in the [internal preparation note, lines 16–53](holographic_bulk_internal_preparation_derivative_20261025.md).
The bulk fold by itself does not produce (W4); its missing endpoint
terms are supplied by those imaginary segments and both source rows.
Cut, lateral-face and regulator terms have not been set to zero in this
statement. The rest of this review fixes their signs and specifies the
actual source-dependent initial interface rather than invoking sQ=0.

## 3. What the kernel Ward identity does, including its regulator

The saved primary [Moga--Skenderis text, lines 83–122 and 158–169](../data/derived/holographic-bulk-harmonic-literature-20261025/2512.20725v2.txt)
gives their gauge action, ghost equation and equation (13). Their coupling
squared is our kappa. The project's Euclidean `+F^2/(4kappa)` is therefore
their alpha=4, beta=1/2; their ghost equation becomes
`A G_gh=kappa identity`. Equation (13) becomes

```text
F_X D_H(X,Y)=2 R_Y G_gh(Y,X),   G_gh=kappa A^-1.              (W5)
```

Integration by parts on the source slot gives W1 **with the corresponding
faces**. The paper's other simple gauge is not substituted. This checks
the kernel normalization and sign; it is not a proof of a BRST-compatible
cut, measure, projector or source. This agrees with the
[parent's explicit comparison, lines 31–51](holographic_bulk_harmonic_literature_check_20261025.md).

At a finite regulator define the actual defect, rather than declaring it
zero,

```text
Delta_H,Lambda=F_Lambda D_H,C,Lambda
                 -2kappa (A_C^-1)_Lambda R_Lambda^T.        (W6)
```

The transpose includes the common contour bilinear form. Its boundary
terms must either be in the finite matrices or retained explicitly.
For the real causal difference, the vector kernel in W6 is the matched
`C_v=A_R^-1-A_A^-1`; for imaginary insertions it is the corresponding
continued contour combination. A spectral truncation does not inherit
these identities by fiat. Differentiating at the initial slice also
requires the matched Cauchy jets of this same kernel.

There is a precise scalar example of the missing regulator derivative.
For positive Euclidean K on its transported scalar domain and fixed a>0,

```text
G_a=exp(-aK) K^-1=integral_a^infinity dt exp(-tK),
delta G_a=-integral_(u,v>=0, u+v>=a) du dv
                   exp(-uK) delta K exp(-vK).              (W7)
```

It follows by differentiating the heat semigroup and setting t=u+v.
The expression `-G_a delta K G_a` instead integrates u>=a AND v>=a.
It omits the rest of the domain in W7. Even this Euclidean example needs
the scalar Hilbert measure/domain and any basis transport to be varied
consistently. Use either the actual effective precision `G_a^-1` in W2
or W7 directly. Do not mix the unfiltered precision with a filtered
covariance in the inverse-derivative identity. This is an analytic
illustration only; no additional heat time, source or regulator program
is introduced into the original w/heat/cap/C0 prescription.

## 4. The real trunk, imaginary branches, and their lateral flux

Write `z` for complex angular evolution time in this section only, not
the Poincare radial coordinate. The two endpoints have arguments
`z_+=i s+d`, `z_-=i s-d`, where
`d=(theta_>-theta_<)/2`. The evolution tree consists of the trunk
`0 -> i s` and the two oriented branches `i s -> i s+d` and
`i s -> i s-d`. This is precisely the parent's internal and fold
Duhamel decomposition. All point labels, original source weights and
geodesic paths remain at their original real Euclidean values before
these operator evolutions.

For a prescribed vector continued on each segment let
`D_z G_v=partial_z G_v+[H0,G_v]`. Direct differentiation gives

```text
integral_a^b dz U(b,z) D_z G_v(z) U(z,a)
                    =G_v(b)U(b,a)-U(b,a)G_v(a).
```

The insertion in delta U has its preceding minus sign. At each joined
endpoint, this identity cancels W3. At the common midpoint the two
branches combine into a commutator with their PRODUCT, so the trunk
cancels that midpoint contribution. The sole root term is W4 if the
same vector/generator is matched at each join. It is not legitimate to
keep the trunk integral and discard the two imaginary branches as if
their variation were zero.

For example, the exact first-order variation of `U(z,0)^-1 Phi U(z,0)`
is `-[G_v(0),Phi_z]` when its row is `-[G_v(z),Phi]`. Apply this to
both endpoints with coefficient 1/sqrt(2). This proves the sign of W4
without guessing a canonical-current convention. Equal-angle crossings
carry G11–G12 of the ordered-row review; a finite representation which
does not preserve the free configuration commutators keeps those terms.

There is a concrete reason the right-hand Hamiltonian need not have
delta H=D_z G_v by itself. On a regulated Lorentzian right slice use

```text
Q_v^m(lambda)=integral_(r_lambda) dSigma n_a T_m^ab v_b,
G_v=i Q_v^m,      i[Q_v^m,phi]=v.grad phi,
P_v(lambda)=integral_(partial r_lambda) N dA m_a T_m^ab v_b. (W8)
```

Here n is future directed, m is outward spatial, and N is the lapse.
With the accepted interaction `V_m=-integral N dSigma h.T/2`, conservation
in an open patch and Stokes' theorem give

```text
V_m[R v]=d_lambda Q_v^m-P_v,
delta H_m[R v]=D_z G_v-P_v,       z=i lambda.               (W9)
```

The second equality includes explicit vector time dependence. For the
sign check, `n_a j^a=-N j^lambda`, where `j^a=T^ab v_b`. Hence the
spacetime integral of div j is `-Q_v(b)+Q_v(a)+integral P_v`; multiplying
the metric variation by -1 gives W9. Matter equation-of-motion/ordered
contacts restore the scalar transformations at insertions; they cannot
be dropped from a quantum stress Ward identity. The normal/shift and
boundary terms of the full constrained Hamiltonian are additional to
this matter-sector statement.

Let A=Phi_E(d,Y_>), B=Phi_E(-d,Y_<),
`A_s=alpha_s(A)`, `B_s=alpha_s(B)`, `Q_s=A_s B_s/sqrt(2)`.
The lateral-flux remainder of this matter evolution tree is consequently
the following explicit operator expectation:

```text
Gamma_lat[v]=
 -1/sqrt(2) { integral_0^d du <[P_v,E(u;s),A_s] B_s>
             +integral_0^-d du <A_s [P_v,E(u;s),B_s]> }
 -i integral_0^s dlambda <[P_v,L(lambda),Q_s]>.              (W10)
```

The negative upper limit is oriented. P on the imaginary branches is
the continuation of the SAME oriented face term, including tensor and
contour factors, not an independently positive Euclidean flux. This
formula follows by substituting delta H=-P into the parent's two
Duhamel formulas. It preserves each endpoint commutator separately.
It is generally incorrect to replace either imaginary integrand by
`[P,Q_s]`. There is no extra matter interaction half in W8–W10 after
`h=R v` has been contracted.

The lateral face includes a regulated RT tube and any outer face of r.
One must not set its flux to zero just because the Rindler lapse vanishes
at the unregulated horizon. The tube limit, normal derivatives and
canonical edge completion are part of the join problem. With a fully
differentiable completed Hamiltonian its boundary term may cancel W10;
the required term and orientation are now specified rather than assumed.

## 5. Explicit original-source initial interface

The initial matter contribution left by W4 is

```text
Gamma_0,12,s[v]=-<[G_v(0),Q_s]>
 =-integral_r dSigma n_a v_b K_C,12^ab(sigma;s),
K_C,12^ab=i<[T_m^ab(sigma),Q_s]>.                          (W11)
```

This is a concrete functional of the original two-angle source. To
specify it without an unspecified commutator symbol, at the common
Gaussian cutoff set

```text
W_>,+(sigma)=<phi(sigma) A_s>,  W_<,+(sigma)=<phi(sigma) B_s>,
W_>,-(sigma)=<A_s phi(sigma)>,  W_<,-(sigma)=<B_s phi(sigma)>,
S_ab(f,g)=partial_(a f partial_b) g
          -g_ab[(grad f).(grad g)+m^2 f g]/2,
K_C,12,ab=i sqrt(2) {S_ab(W_>,+,W_<,+)-S_ab(W_>,-,W_<,-)}.  (W12)
```

The plus/minus labels denote operator orders, not independent sources.
Both endpoint labels have the same c and the same finite density
`dmu_c=N[-w'(r)] f_c(X) dr d2X/sqrt(r)`. No product of scalar
commutators replaces W12. Insert W11 and W12 into

```text
Gamma_0,c,s[v]=integral dmu_c(1)dmu_c(2) Gamma_0,12,s[v],
Gamma_0,J,mod[v]=-integral dJ(c) integral dmu_c(1)dmu_c(2)
                         integral ds W_m(s) Gamma_0,12,s[v],
m=(theta1+theta2)/2.                                      (W13)
```

The last minus is the accepted action-source modular window, not a
change to W11. If using the cosh/resolvent representation instead, keep
its centered finite insertion. Unit Q supplies the single 1/sqrt(2)
already present in W12; fixed C0 contributes no commutator or local
source derivative. Reflected source weights are included once.

In particular this functional is not inferred zero because an endpoint
is at Euclidean angle pi or because its Poincare position is outside the
initial disk. Angular transfer represents those points in the same
right-hand cut algebra. The actual source's gap does imply

```text
rho(p)^2-1=[(a^2-x^2-y^2-r^2)^2+4a^2 y^2]/(4a^2 r^2)
           >=d_cap^2/R^2,
d_cap=tanh(.25)/2,    0<r<=R,
```

and the same bound along its geodesic path, since 0<s<=r<=R. It excludes
a direct Euclidean source endpoint on RT, but neither the nonlocal
initial charge W11 nor the lateral response W10. It also gives no
standalone continuum limit for the displaced products in W12.

The distinction between full and one-sided modular generators is exact
here. Extending the charge over r and its complement, and matching their
opposite interface normals and edge traces, is an additional operation.
The source represented by the right transfer is evolved with H_R, not
silently with H_R-H_complement. Replacing its initial charge by a full-slice
constraint or tracing out the complementary charge before gluing would
remove precisely the interface that W11 retains. It must be canceled by
the actual cut prescription if that prescription makes it proper gauge.

## 6. Exact distributional orientation of the fixed fold

The effective tensor convention used from here onward is

```text
Gamma[h]=-(1/2) <h,T_eff>_C,
Gamma[R v]=<v,div_C T_eff>,
Upsilon:=div_C T_eff.                                     (W14)
```

The second line uses distributional extension of the windows and includes
their interfaces; if a face is instead left outside that extension, retain
the explicit integration-by-parts face. Do not count it twice. For the
Euclidean mean, W14 agrees with `T_eff=T_cc` and W2. For the real fold,
`T_eff,fold=w_s chi_r K_C,12`. The same convention is used on imaginary
segments with their original contour weights. It is not a relabeling of
the bare stress commutator as the completed Euclidean tensor.

Take n future directed and lambda the real angular time. Set

```text
w_s(lambda)=integral_0^s dt delta(lambda-t),
partial_lambda w_s=delta(lambda)-delta(lambda-s),
q_lambda^b=n_a K_C,12^ab|_(Sigma_lambda),
K_C,12^(lambda b)=-q_lambda^b/N,
delta_(Sigma_t)=delta(lambda-t)/N,
grad_a chi_r=-m_a delta_T,
```

where m points out of the right tube T and delta_T is normalized by its
induced volume. For the stationary tube this is `N d lambda dA`. These
definitions fix **both signs** of the time faces, including negative s:

```text
div_bare^b := nabla_a(w_s chi_r K_C,12^ab)
 =-chi_r q_0^b delta_(Sigma_0)
   +chi_r q_s^b delta_(Sigma_s)
   -w_s m_a K_C,12^ab delta_T
   +w_s chi_r nabla_a K_C,12^ab.                           (W15)
```

For a test vector v this says, with all normals already oriented,

```text
Gamma_fold[R v]
 =-integral_(r_0) dSigma v_b q_0^b
  +integral_(r_s) dSigma v_b q_s^b
  -integral_0^s dlambda integral_(partial r_lambda) N dA
                                      v_b m_a K_C,12^ab
  +<v,w_s chi_r div K_C,12>.                              (W16)
```

There is no endpoint half-delta in this weak identity. It is obtained
from the oriented integral, not from independently choosing values for
step functions at their jumps. For s<0, the lateral integral reverses
orientation automatically; the two explicit time-face coefficients stay
as written. The final term retains the ordered stress contacts and any
finite-regulator failure of local conservation. They are not presumed
absent between displaced complex-time insertions.

Equations W9 and W16 are the same sign statement. The real-trunk
Duhamel contribution is `+[G_v(s),Q_s]-[G_v(0),Q_s]` before the lateral
term. The two internal imaginary branches plus BOTH geodesic rows cancel
the final `+[G_v(s),Q_s]`, including the original endpoint Lie derivatives
and their ordering contacts when the regulator implements that Ward
identity. They leave W11, which is exactly the **negative initial face**
of W15. They also leave the imaginary lateral terms of W10 and any
regulator/join defect. They do not separately cancel the initial charge.

Consequently, for matched interior gauge transformations and with all
contour contacts still at a common cutoff, the explicit source Ward
remainder BEFORE the initial cut/edge completion is the functional

```text
<v,Upsilon_bulk+internal+rows>
 =-integral_r dSigma v_b q_0^b
   +Gamma_lat[v]+Gamma_reg[v]+Gamma_mismatch[v].           (W17)
```

Here q_0 is the actual W12, integrated only with the unchanged same-c
densities and source measure as in W13. Gamma_lat is the fully specified
three integrals in W10. The regulator and interface mismatch terms have
the finite definitions below; they are not adjustable source terms.
In a fully glued, covariant contour they can combine with the cut term
to vanish. No such cancellation has been established for the present
finite angular/spectral construction.

The kernel identity now fixes the bare harmonic gauge functional with
no sign ambiguity:

```text
R_0=-(1/2) C_H(w_s chi_r K_C,12),
F R_0=2kappa C_A div(w_s chi_r K_C,12),
C_A=A_R^-1-A_A^-1,                 A=Box-2.                (W18)
```

This agrees with the accepted [causal-difference review, lines 201–245](holographic_bulk_cut_reduction_review_20261025.md).
It does not replace C_A by a single advanced inverse globally. In
particular the initial-face term has sign

```text
(F R)_root(X)=-2kappa integral_r dSigma_Y C_A(X,Y) q_0(Y).
```

For a genuinely matched local causal inverse, `C_A|_(Sigma_0 x Sigma_0)=0`,
but its first normal Cauchy jet is nonzero. Thus

```text
(F R)_root|_(Sigma_0)=0,
n_X.grad (F R)_root|_(Sigma_0)
 =-2kappa integral_r dSigma_Y [n_X.grad C_A(X,Y)]_0 q_0(Y). (W19)
```

For the usual normalization `A G^R=identity`, signature (-++), and
retarded-minus-advanced order, the principal part `-partial_t^2` gives
`n_X.grad C_A|_0=-delta_Sigma Id` in a parallel bundle frame. In that
normalization the root contribution to the second line is `+2kappa q_0`
on the open r. If a finite regulated kernel is used, retain its actual
equal-time kernel and jet instead of imposing these local identities.
Neither W19 nor its local specialization is a claim that the complete
F R, its normal derivative, or the sourced gravitational constraints
vanish. The internal, lateral, cut and regulator terms remain.

## 7. Explicit initial trace and gluing functional for this Q

There is an exact finite answer for what must accompany the open-root
commutator. For a matched change of cut basis,

```text
delta rho0=-[G_v(0),rho0],
Tr(delta rho0 Q_s)=+<[G_v(0),Q_s]>.                        (W20)
```

It cancels W11 **only when this is the actual state/trace variation**.
One cannot hold the right reference trace fixed in the bulk calculation
and then invoke the cancellation as if it had also been varied. A
partial gravitational trace needs its transmitted constraints and edge
variables to support the same basis transformation.

For a general interface with transfer U_1 before it and U_2 after it,
let I_Gamma be its actual gluing kernel. The exact interface insertion is

```text
B_Gamma[v]=delta_v I_Gamma
            +G_(v,after) I_Gamma-I_Gamma G_(v,before),
delta(U_2 I_Gamma U_1)|interface=U_2 B_Gamma[v] U_1.         (W21)
```

This follows by the two endpoint terms in W4's transfer derivation. An
identity transmission and the same generator on both sides give zero.
With no gluing variation, a mismatch gives the displayed difference,
not its negative. A closed finite trace also requires the root generators
to match; otherwise its leftover is
`Tr[(G_start-G_end) A_c]`, centered with the corresponding reference
trace. Cyclicity of a full finite trace is not cyclicity of an unconstructed
physical right/edge trace.

The source factor multiplying W21 is explicit. On each finite Gaussian
cut split scalar coordinates into interior x and retained cut coordinates
y, with precision blocks K_II, K_IGamma, K_GammaGamma. Define

```text
G_D=K_II^-1,
ell_I,c=integral dmu_c(p) E_I(p),
ell_Gamma,c=integral dmu_c(p) E_Gamma(p),
ell_eff,c=ell_Gamma,c-ell_I,c G_D K_IGamma,
C_D,c=ell_I,c G_D ell_I,c^T,
P_c(y)=[(ell_eff,c y)^2+C_D,c-C0_cc]/sqrt(2).               (W22)
```

E_I and E_Gamma are the actual scalar interpolation/field rows of the
same contour discretization. Every occurrence of dmu_c is the fixed
original radial/heat/cap integral in G3. Even if ell_Gamma,c=0 for a
source separated from the cut, ell_eff,c is generally nonzero. Conditional
integration of the interior gives precisely the insertion P_c(y) times
the cut Gaussian kernel. It would be wrong to keep only the conditional
covariance C_D,c and omit the squared conditional mean.

Thus the actual source-dependent gluing remainder is the normalized,
centered sewing with ONE replacement I_Gamma -> B_Gamma[v] and insertion
P_c(y), integrated with the SAME dJ(c). In scalar configuration notation
it is the distributional pairing

```text
Gamma_Gamma,c[v]
 =Z^-1 integral dy [P_c(y)-<Q_c>] U_2 B_Gamma[v] U_1,        (W23)
```

with all unshown shared/edge/ghost variables also integrated according
to that cut prescription. For an ordered endpoint/fold observable, the
same rule uses its contour blocks and the two appropriate orderings;
it does not replace W12 by a Euclidean covariance. Derivatives in the
gluing kernel act distributionally on their neighboring kernels INCLUDING
P_c. This is the explicit source functional of the missing interface,
not a freely chosen constant or a new bilocal source.

For a kernel containing the interface measure and action,
`I_Gamma=mu_Gamma exp(-I_joint) delta_matching`, its varied factor is

```text
delta I_Gamma=(delta log mu_Gamma-delta I_joint) I_Gamma
             +mu_Gamma exp(-I_joint) delta(delta_matching). (W24)
```

The matching delta includes metric/scalar/ghost traces and any moving
edge embedding. Source rows and basis variations must use that same
matching. The negative sign of delta I_joint in W24 is fixed by the
contour exponent; ghost or measure contributions must not be deleted
merely because the scalar has no elementary ghost vertex.

The already derived Lorentzian future RT joint is
`S_J=integral A eta/kappa`; see the
[join review, lines 40–84](holographic_bulk_harmonic_join_review_20261025.md).
Its contribution here is therefore
`delta I_joint=(c_Gamma/kappa) integral(eta delta A+A delta eta)`,
with the same oriented contour weight as the adjoining action. For a
future forward Lorentzian segment c_Gamma=-i and for a backward segment
c_Gamma=+i; a past joint has the opposite joint sign. Its Euclidean
continuation and the face terms are part of the matched join construction.
At the orthogonal background, fixed coordinate faces give
`delta_v A=partial_u v_parallel` and
`delta_v eta=-(n^a m^b+m^a n^b) nabla_a v_b`.
Moving the embedding and normal frame changes these variations as
specified in that review. The full EH/GHY faces must accompany the joint;
varying the isolated A eta term is not a complete gauge generator.
No new joint coefficient or edge state is inferred here.

## 8. Finite basis and source-path defects are explicit, not assumed zero

Here are finite definitions of the remaining terms in W17. For a scalar
field basis E_Lambda orthonormal in a fixed auxiliary reference pairing,
write `P_Lambda=E_Lambda E_Lambda^T`, `phi=E_Lambda x`, and let B_v be
the full scalar Lie-variation operator in that common coordinate space.
Measures are included in K and the endpoint rows; if half densities are
used instead, transport B_v and the basis accordingly. Put

```text
E_v=partial_(R v) E_Lambda,
B_v,Lambda=E_Lambda^T(B_v E_Lambda-E_v),
L_v=(1-P_Lambda)(B_v E_Lambda-E_v),
K_Lambda=E_Lambda^T K E_Lambda,   ell_c,Lambda=ell_c E_Lambda.
```

For proper anchor-preserving variations the exact projection pieces are

```text
e_c,proj=-ell_c L_v,
J_v,Lambda=E_Lambda^T J_v,full E_Lambda
                   -L_v^T K E_Lambda-E_Lambda^T K L_v.      (W25)
```

Indeed `E_v+E_Lambda B_v,Lambda=B_v E_Lambda-L_v`; substitution in
W2 proves W25. The full J_v,full contains the actual face/gluing action
variation. The last two terms are its projection defect. Substituting
those terms and e_c,proj in W2 gives Gamma_reg for that particular finite
precision. An additional heat/filter prescription uses W7 or its actual
effective inverse. Basis, measure and regulator variation are therefore
required inputs, not a claim that a fixed projector is covariant.
For the mixed commutator, apply this finite identity on the two ordered
contours and take their stated i-times difference. For an unintegrated
cut also retain the conditional-mean term in W22. A scalar field-space
Jacobian independent of the scalar variables cancels from a normalized
connected scalar expectation; this does not remove the joint/ghost
measure variation in W24.

There is also an explicit path test for a branch restriction. If a smooth
window chi multiplies the metric variation without varying the window,

```text
chi R v=R(chi v)-t_Gamma,
(t_Gamma)_ab=2 v_(a partial_b) chi,
xi[chi R v](p)=chi(p) v(p)-xi[t_Gamma](p).                  (W26)
```

The last equality assumes chi v has the same trivial physical boundary
anchor; otherwise retain that anchor variation as well. In Poincare
components the compensating path integral is completely fixed:

```text
xi^z[t_Gamma](r,X)=r integral_0^r ds [partial_s chi] v^z/s,
xi^i[t_Gamma](r,X)=integral_0^r ds {
  [partial_s chi] v^i+[partial_i chi] v^z
  -(r^2-s^2)/(2s) partial_i([partial_s chi] v^z) }.          (W27)
```

Every factor in the integrand is evaluated at (s,X). These formulas
follow directly from G1, using `v_z=v^z/s^2`, `v_i=v^i/s^2`. Therefore
the row defect from dropping the interface metric is **plus**

```text
(1/sqrt(2)) integral dmu_c(1)dmu_c(2) sum_(j=1,2)
       xi^mu[t_Gamma](p_j) partial_(p_j^mu)
                         [ordered phi_1 phi_2].           (W28)
```

Use the original three-slot ordering before replacing the metric by
t_Gamma, and keep its derivative contacts. This is not a new source.
It specifies what would be missed by windowing its geodesic path before
the Ward variation. No such window is added to the original rows here.
Sharp windows are limits of this distributional identity; their delta
and derivative-delta path contacts cannot be discarded independently.

Gamma_mismatch in W17 consists of the actual unequal-generator terms
`G_after I_Gamma-I_Gamma G_before` in W21, and W28 if a representation
has made that path restriction. Once the complete B_Gamma of W21 is
inserted, do not add its generator mismatch a second time. Likewise W2
with a fully sewn precision and source already contains the corresponding
interface terms; W21–W24 are their explicit open-cut decomposition, not
an extra interaction to append to that full inverse.

For a weak initial vector test eta, the conditional kernel Ward reduction
is now precise. Set `v_eta=(C_A,C)^T eta` on each matched contour branch.
The bulk response with convention W14 obeys

```text
<eta,F R_eff> =2kappa Gamma_eff[v_eta]
                         -(1/2)<eta,Delta_H,Lambda T_eff>. (W29)
```

Use the corresponding continued vector kernel for the imaginary branches,
not a real causal kernel at a fabricated real insertion point. For the
uncompleted bulk/internal/row part, Gamma_eff is W17. For a fully sewn
calculation include its actual state/trace variation W20 and gluing
insertion W23, with the single-counting prescription just stated. If
the supplied kernel acts only on bulk variables, this statement applies
only to that bulk contraction; a separate physical cut/edge response
retains its own F until its kernel and source have been matched. W29 does
not construct a physical gravitational trace or extend a Euclidean
domain theorem to it.

## 9. Challenge of the parent's initial-constraint candidate I1–I8

Read the complete
[initial Ward/constraint candidate, lines 9–165](holographic_bulk_initial_ward_constraint_match_20261025.md).
Its isolated-root sign and coefficient are accepted. With the same
future n and mixed-vector-index jump convention, I1–I4 agree exactly
with W14–W19. In particular the root contains `-q delta_Sigma`, not its
negative, and yields `dot F_root=+2kappa q` when the local causal jump
is the identity. The candidate correctly declines to construct a
globally admissible tensor having this divergence alone.

There is no additional derivative-delta in this **telescoped scalar
root**: W11 depends only on v restricted to Sigma and contains no normal
derivative of v. Before telescoping, the G3 path and ordered contacts
must be retained. A regulator defect, an omitted window derivative, or
the joint variation W24 can depend on derivatives of v and can therefore
supply additional distributional derivatives. Those belong to the
explicit remainder; they are not ruled out for the completed physical
leg by the scalar-root calculation.

The local tensor calculation behind I5–I6 is independent of a mode
normalization. Put `p_b=n^a nabla_a F_b`. If `F|_Sigma=0` as a covector
field on the slice, all its tangential covariant derivatives vanish and

```text
nabla_a F_b=-n_a p_b,
div F=-n^b p_b,
n^a(D F)_ab=p_b/2,
D F=nabla_(a F_b)-g_ab div F/2.                            (W30)
```

The two terms proportional to `n_b n.p` cancel. Thus the isolated root
indeed contributes `n^a D F_root,ab=kappa q_b`; normal and tangential
projections give the actual density and momentum sources in W12, with
no extra 1/2. If `H=E_H R_eff` is retained, the continuum/root-reference
identity is the candidate's

```text
n^a(E R_eff)_ab-kappa q_b=n^a H_ab+n^a(D F_rem)_ab.         (W31)
```

It is not the spacetime equation `E R_eff=kappa K_C,12`. Nor does it prove
the initial constraints until the right side is controlled. The candidate
explicitly preserves these distinctions, which are essential.

**Finite-jump qualification of I7.** If F_root is defined using the
ACTUAL finite kernel rather than an ideal root reference, retain

```text
B_Lambda=C_A,Lambda|_(Sigma x Sigma),
J_Lambda=-nabla_n C_A,Lambda|_(Sigma x Sigma),
F_root|_Sigma=-2kappa B_Lambda q,
dot F_root|_Sigma=+2kappa J_Lambda q.
```

J_Lambda is the actual jump operator, often a projector. There is no
automatic reason the original quadratic source q lies in its range.
For a nonzero initial covector f define the tangential operator

```text
T_Sigma[f]_b=(1/2)[n^a gamma_b^c nabla_c f_a
                            -n_b gamma^ac nabla_c f_a],
n^a(D F)_ab=dot F_b/2+T_Sigma[F|_Sigma]_b.
```

Then the exact finite counterpart of W31 is

```text
n^a(E R_eff)_ab-kappa q_b
 =n^a H_ab+n^a(D F_rem)_ab
   +kappa (J_Lambda-I)q_b-2kappa T_Sigma[B_Lambda q]_b.      (W32)
```

Thus I7 is correct with its ideal local jump, or with ALL finite-jump
differences explicitly included in F_rem. If the root itself uses the
projected finite jump, I7 needs the two displayed correction terms
(only the first survives when B_Lambda=0). Alternatively compare to
the projected source consistently, but do not silently identify it with
the original unprojected q. The candidate's lines 79–83 already flag
the projection issue; W32 makes its consequence for the claimed exact
remaining constraint test explicit.

The I8 current sign is also accepted. With the saved ordered current
`omega_P=delta_2 theta[delta_1]-delta_1 theta[delta_2]`, the future
slice pullback is `epsilon_a=-n_a dSigma`. Consequently the saved
gauge-fixing current yields

```text
Omega_gf,r(M,R)=(1/(2kappa)) integral_r dSigma n_a
                  [F_b(R) bar M^ab-F_b(M) bar R^ab].        (W33)
```

This is the parent's I8 convention, not a reversal of the earlier
epsilon_a formula. If the cap Cauchy data actually satisfy F(M)=0 and
the chosen root has F_root|_Sigma=0, only F_rem occurs. If using a finite
root with B_Lambda!=0, keep its `-2kappa B_Lambda q` in F(R), or include
that difference in F_rem by the declared root-reference convention.
The cap condition itself still needs the matched original cap Cauchy
data; this review does not infer it from the Euclidean inverse.

## 10. Closeout and limits

The concrete advance is the linkage of the original two-angle ordered
source to a **signed initial density-and-momentum charge**, plus explicit
finite source-weighted interface and regulator functionals. Fold flux,
imaginary preparation, both interlaced rows, initial trace and joint
variation now have distinct expressions and a common sign dictionary.
The kernel normalization agrees with the saved primary BRST relation.

No finite angular/spectral cutoff was assumed covariant. W2, W6–W7,
W21–W28 and W32 state the defects that such an assumption would have
discarded. The global sewing defect, complementary-slice contribution,
RT current, and joint conversion of the physical residual remain. A
proper-gauge full-contour cancellation is conditional on actual matching;
neither `sQ=0` alone nor the root constraint match proves F R=0.

Verification in this sidecar was analytic: inverse differentiation and
finite basis substitution, segment endpoint telescoping, oriented Stokes
and delta distributions, and the local tensor contraction W30/W32. Three
exact in-memory symbolic checks passed: the general normal contraction,
its zero-initial-F specialization, and W2 with nonzero finite defects.
The accepted G-review's twenty checks were not rerun. No numerical campaign
or production artifact was created. Only this review was written.
