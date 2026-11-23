# TT inverse domain and boundary pairing review

2026-10-04. Independent bounded sidecar for the
[active bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
Only this document is in the sidecar's write scope. No goal was changed.
The final addendum below sharpens the initial assessment using the parent's
subsequently frozen inverse protocol and newly archived primary source.
The last section qualifies the Euclidean bulk-only convolution for the
trace-reconstructed fastest kernel and the declared minimal source scheme;
it supersedes the earlier pending-endpoint assessment, not its retained
failed literal-formula evidence or its interacting/SK limitations.

## Verdict

The apparent zero-versus-nonzero contradiction is not established.
The proposed `t_zz=O(z^2)` falloff is too restrictive to represent all
normalizable TT test tensors. An explicit smooth, finite-norm, finite
first-derivative-norm TT tensor below has `t_zz=z c(x)` and pairs nontrivially
with the actual compact-source `H[F_J]`. Thus neither annihilation by every
normalizable TT test nor `Pi_TT H=0` follows from the proposed boundary
estimate. Conversely, the pointwise TT identities do not prove
`Pi_TT H=H`: the source is outside the tensor L2 space, and the extension
of the projector to its boundary behavior must be demonstrated.

The useful next discriminator is the **radial coefficient of the actual
TT covariance**, not a source-free metric boundary condition imposed on
that covariance. In the canonical normalization, a particular coefficient
`lim_(z->0) G_E,ab zz(X;z,b)/z = 64 G H_ab[f(X|b)]` would reproduce the
candidate mixed leg through the retained boundary pairing, subject to the
other endpoint and distributional gates below. This coefficient is a
derived criterion, NOT a result for a propagator evaluated in this review.

## Evidence and scope

Read the [current state](RESEARCH_STATE.md),
[metric boundary review](holographic_bulk_metric_boundary_review_20261004.md),
and active goal. The source expansion, source normalization and canonical
Einstein conventions below are those of the boundary review. Its equation
(6) explicitly assumes the projector identity that is under examination;
it cannot be used to establish that identity.

A primary-source cross-check is D'Hoker, Freedman, Mathur, Matusis and
Rastelli, [hep-th/9902042, section 5.1](https://arxiv.org/pdf/hep-th/9902042).
Equations (5.3)-(5.7) construct the tensor projector using scalar and vector
inverses with specified boundary behavior; (5.13) has the projector, not
an unconstrained tensor delta function, as the TT propagator source.
This supports retaining a nonlocal right-hand side away from coincidence.
It does not determine the present composite-source extension. Retrieved
2026-10-04; no PDF was written by this sidecar. The calculations below are
independent deductions, not claims that this paper treats our source.

The parent supplied the refinement about a possible `t_zz=O(z)` tail while
this review was checking the same distinction. The counterexample and
coefficient criterion below independently scrutinize that refinement.
Parent Fourier/Bessel calculations and parent numerical suites were not
duplicated.

## Conventions and domain distinction

Work in Euclidean AdS3 with unit radius, coordinates `(z,x,y)`,
`g_ab=delta_ab/z^2`, and `Ric=-2g`. Set

\[
 A(x)=\frac\pi2 J(x),\qquad
 F_J=\frac{A(x)}z+\frac z4\Delta A(x)+O(z^3\log z),\qquad
 H_{ab}[F]=(\nabla_a\nabla_b-g_{ab})F.
\]

Here `(Box-3)F_J=0` in the interior. Hence `H` is TT and
`E H=H/2`, for `E=-(Box+2)/2` on TT tensors. Its tangential leading
coefficient is

\[
 H_{ij}=\frac1z(\partial_i\partial_j-
 \tfrac12\delta_{ij}\Delta)A+O(z\log z).
\]

For a nonzero smooth compact J this has a nonzero coefficient, and
`integral sqrt(g) H_ab H^ab` diverges logarithmically at `z=0`.
The issue is an extension to a non-L2 source, not an ordinary orthogonal
projection within its Hilbert space.

Three notions must remain distinct:

1. Pointwise TT tensors, without a boundary domain.
2. Normalizable off-shell TT tensors and the domain of a gauge-fixed
   quadratic form or inverse.
3. Source-free solutions of the homogeneous linearized Einstein equation,
   with a specified asymptotic gauge and boundary state.

The covariance belongs to an inverse problem of type 2. Its TT equation
is `E_X G_E(X,Y)=16 pi G Pi_TT(X,Y)`; the right-hand side has nonlocal
tails. It is not justified to apply type-3 homogeneous metric falloffs
to its integrated index merely because `X!=Y`.

## Boundary pairing

For smooth TT t, integration by parts on `M_epsilon={z>=epsilon}` gives

\[
 \langle t,H[F]\rangle_{M_\epsilon}
 =\int_{\partial M_\epsilon}\sqrt\gamma\,
 n_a t^{ab}\partial_b F.
 \tag{1}
\]

At its lower boundary `n_z=-1/z`, so that integrand, with ordinary
boundary coordinate measure, is exactly

\[
 -z\,[t_{zz}\partial_zF+t_{zi}\partial_iF].
 \tag{2}
\]

The original falloffs `t_zz=O(z^2), t_zi=O(z)` make (2) vanish, with
the assumed regularity and tangential integrability. But if instead

\[
 t_{zz}=z c(x)+o(z),\qquad t_{zi}=o(1),
 \tag{3}
\]

and the remainders allow the boundary limit under integration, it gives

\[
 \lim_{\epsilon\to0}\langle t,H[F_J]\rangle
 =\int d^2x\,A(x)c(x),
 \tag{4}
\]

provided all other boundary terms vanish. The sign is positive.
This is a finite boundary pairing, not a divergent tensor norm.

The local scalar branch mentioned by the parent is consistent with (3):
if `(Box-3)g=0` and `g=z^3 c_0(x)+O(z^5)`, then

\[
 H_{zz}[g]=8z c_0+O(z^3),\quad
 H_{ij}[g]=-4z\delta_{ij}c_0+O(z^3),\quad
 H_{zi}[g]=4z^2\partial_i c_0+O(z^4).
\]

This is TT, normalizable at that endpoint, and not Einstein-homogeneous:
`E H[g]=H[g]/2`. It is a possible projector-driven tail, not a proof of
a globally regular, nonzero normalizable scalar homogeneous solution.
Indeed the latter would conflict with the ordinary positive Euclidean
scalar quadratic form. An interior source or a local collar is essential
to that interpretation.

## Explicit off shell TT discriminator

Here is a test not requiring the graviton propagator. First use one real
boundary Fourier mode with nonzero k, along x. Let chi(z) be smooth, one
near zero, and zero above some finite radial cutoff. Define

\[
\begin{aligned}
 t_{zz}&=z\chi\cos(kx),\\
 t_{zx}&=-\frac{z\chi'}k\sin(kx),\qquad t_{zy}=t_{xy}=0,\\
 t_{xx}&=-\frac{z\chi''}{k^2}\cos(kx),\\
 t_{yy}&=\left(-z\chi+\frac{z\chi''}{k^2}\right)\cos(kx).
\end{aligned}
\tag{5}
\]

Its flat trace vanishes. For tracefree tensors in these coordinates,

\[
 \nabla^a t_{ab}=z^2(\partial_z t_{zb}+\partial_i t_{ib})-z t_{zb},
\]

which is zero for (5), for arbitrary chi. In the lower collar,
`t_zz=z cos(kx)`, `t_yy=-z cos(kx)` and the other components vanish.
Consequently both its tensor norm density and its first-covariant-
derivative norm density are integrable, of order `z^3` there. It changes
no leading conformal boundary metric. It is explicitly off shell, not a
vacuum Einstein solution or a claim about physical boundary gravitons.

On a periodic boundary patch of area V, take
`F=f_k(z) cos(kx)` with `f_k=A_k/z+O(z)` solving the scalar equation.
No explicit Bessel solution is needed. Equation (1) then gives exactly

\[
 \langle t,H[F]\rangle_{z\ge\epsilon}
 =-\frac V2\epsilon^2 f_k'(\epsilon)
 \longrightarrow \frac V2 A_k,
 \tag{6}
\]

when epsilon is inside the collar. The upper boundary vanishes because
t vanishes there. This disproves a universal zero based on normalizability.

The example is not restricted to a different torus-source problem.
Rotate (5) with the direction of each two-dimensional Fourier vector
and superpose smooth Fourier amplitudes supported in an annulus
`0<k_min<=|k|<=k_max`. Take the reality-related opposite modes and the
same chi. All inverse powers of k are then bounded, the boundary tensor
is rapidly decreasing, and the resulting tensor is smooth, globally L2,
TT, radially supported above, with `t_zz=z c(x,y)` near zero. For any
nonzero compact smooth J, an amplitude can be chosen with
`integral J c != 0`. Equation (4) is thus nonzero for an admissible
finite-norm TT test against the actual compact source class.

This does NOT establish membership in every possible self-adjoint
graviton domain. A domain imposing additional boundary restrictions may
exclude the test. It establishes that such exclusion is an extra
assumption, not a consequence of TT plus normalizability.

Compactly supported interior TT tests do annihilate H by (1). That is
compatible with (4): since H is not L2, this pairing has no automatic
continuous extension in the L2 norm. One cannot pass from compact test
identities to the boundary-sensitive pairing by an unjustified density
argument.

An in-memory SymPy check constructed the complex version of (5) with
arbitrary symbolic chi, the exact Poincare Christoffel symbols, and
computed the trace and all three divergences. Output:
`trace: 0 divergence: [0, 0, 0]`. No code file or numerical report was
created. The finite flux and norm statements above were derived analytically.

## Exact projector issue

Write the scalar tracefree Hessian as

\[
 D_{ab}=\nabla_a\nabla_b-\tfrac13g_{ab}\Box.
\]

On scalars its formal interior adjoint composition is

\[
 D^\dagger D=\frac23\Box(\Box-3).
 \tag{7}
\]

For F_J, `D F_J=H[F_J]` and `D^dagger H=0` in the interior.
This is precisely a boundary-induced degeneracy of a naive scalar/TT
split: the field looks scalar-longitudinal as well as TT. Equation (7)
does not make it a null vector of an invertible scalar operator on its
specified domain, because `F_J~1/z` is not in that homogeneous domain.
Neither replacing the inverse applied to zero by F_J nor discarding F_J
as an admissible zero mode is justified.

For a concrete contrasting cutoff domain, let `P_epsilon` be the
orthogonal projection onto the closed subspace of TT tensors with zero
normal traction `n_a t^ab=0` on all boundaries of a finite regulated
domain. Then (1) proves `P_epsilon H=0` exactly. H itself generally fails
that traction condition; `E H=H/2` remains valid without contradiction.
This is a model projector, not an assertion that it is the gravitational
Dirichlet projector. The different outcome from (6) demonstrates why a
cutoff prescription has to specify its constrained boundary subspace.

Accordingly a vanishing *rough-operator Green boundary form* is not a
sufficient discriminator. Before an identity such as the previous
review's (6), the operator identity contains `Pi_TT h_part`, not
automatically `h_part`. If the projector is retained, zero boundary form
and either of the preceding domain outcomes need not conflict with the
local eigenvalue equation. Conversely, the finite flux in (4) is a
single integration by parts of the scalar Hessian; it is not identical
to the two-field rough-operator boundary form. Conflating those two
forms would produce another false contradiction.

## Normalization sensitive Green kernel test

Fix an interior observation point X and its covariant tensor indices ab.
For the integrated argument Y=(z,b), suppose the actual canonical
covariance has a uniform enough expansion

\[
 G_{E,ab\,zz}(X;z,b)=z C_{ab}(X;b)+o(z),\qquad
 G_{E,ab\,zi}(X;z,b)=o(1).
 \tag{8}
\]

Assume distributional TT in Y, controlled coincidence, and vanishing
other endpoint contributions. Applying (1)-(4) to its Y indices gives

\[
 \int_M\!\sqrt g\,G_{E,ab}{}^{cd}H_{cd}[F_J]
 =\frac\pi2\int d^2b\,J(b)C_{ab}(X;b).
 \tag{9}
\]

For `Q=:OO:`, `K^Q=3H/(16pi)` and the canonical half-vertex is
`h_Q^mix=(1/2) integral G_E K^Q`, as in the prior review. Therefore a
bulk-only convolution reproduces `3G H[F_J]` for all compact sources
in this class if and only if, as the tested boundary distribution,

\[
 C_{ab}(X;b)=64G H_{ab}[f(X|b)].
 \tag{10}
\]

The unit `T2=Q/sqrt(2)` and negative preparation derivative then give
`h_1=-3G H[F_J]/sqrt(2)`, with no additional adjustment. Equation (10)
is a coefficient test, not permission to choose that coefficient.
It must be obtained from the actual normalized inverse. If extra boundary
vertices are present, (10) tests the bulk-only component and the total
must instead include those independently specified terms.

One can first inspect the projector itself: if taking E_X commutes with
the boundary limit, equations (8)-(10) require

\[
 \lim_{z\to0}\frac{\Pi_{TT,ab\,zz}(X;z,b)}z
 =\frac2\pi H_{ab}[f(X|b)].
 \tag{11}
\]

Here `E H=H/2` and `E G_E=16pi G Pi_TT` fix every factor. Neither (10)
nor (11) has been checked on a full propagator in this review. They
sharply distinguish an actual scalar-projector tail from a presumed
FG-like zero, and distinguish a factor-of-two normalization error.

## Bounded next action and stop rule

1. Determine the actual inverse's scalar/vector projector boundary
   domain, rather than impose on-shell FG component bounds. Extract the
   radial coefficient (8), or first the necessary projector coefficient
   (11), retaining distributions and auxiliary inverse boundary data.
2. Check (9) at a common finite cutoff with its required boundary
   vertices or counterterms. A zero-traction projector and a boundary-
   sensitive inverse are different tests, not contradictory answers.
3. Only after that calculation identify a bulk-only leg or its completed
   replacement. If (10) fails, carry the independently derived mismatch;
   do not renormalize its value to the entropy target. If the inverse is
   unable to carry the required source, solve the full constrained
   variational problem, including boundary data, rather than declare
   an unspecified missing scalar propagating degree of freedom.

The explicit test (5) refutes the broad annihilation premise and confirms
the parent's normalizable-tail concern. It does not yet establish the
actual projector extension, the full mixed response, SK joining, a surface
charge, or the selected entropy diagram. No physical extra scalar mode,
new physics or full order-G control has been demonstrated. All commands
used here are terminal; only this review was written.

## Independent challenge of the proposed resolution

This addendum follows the parent's prospective
[inverse protocol](holographic_bulk_inverse_protocol_20261004.md) and
[primary text archive](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt).
The parent proposes the scalar-projector coefficient in (11), a complete
five-bitensor numerical test, and separate Fourier/norm/coercivity checks.
None of those numerical checks is duplicated or claimed as passed here.

### Scalar sign and normalization

Use positive scalar kernels `G_m=(-Box+m^2)^(-1)`. Direct resolvent
algebra, with the SAME scalar boundary prescription in both factors,
gives

\[
 (\Box-3)^{-1}\Box^{-1}=\frac{G_0-G_3}{3}.
\]

Consequently the scalar contribution to the TT projector is
`(1/2) D_X D_Y(G_3-G_0)`. This sign follows by multiplication with
the operators; it should not be chosen by matching a desired metric.
For fixed interior X=(Z,X_vec), put

\[
 a(X,b)=\frac{Z^2+|X_{vec}-b|^2}{2Z},\qquad
 u(X|b)=\frac1{2a},\qquad
 w=\cosh\mu=\frac a z+\frac z{2Z}.
\]

The normalized scalar Green function has
`G_3=z^3 u^3/(2pi)+O(z^5)`. In its source radial indices,
`D_Y,zz G_3=8z u^3/(2pi)+O(z^3)`. Since `Box_X u^3=3u^3`,
`D_X u^3=H_X[u^3]`. This gives precisely
`(2/pi) z H_X[u^3]`, with positive sign.

### Vector and mass zero sectors

There is a refinement to the parent's proposed vector argument. The
auxiliary vector inverse itself also has a transverse-projector source.
Its radial component need not have just the homogeneous Proca falloff
`O(z^3)`; it can be `O(z)`. The desired conclusion about its contribution
to the tensor projector nonetheless follows explicitly, as follows.

For n=3 the source paper's (5.30) gives `gamma=G_0`. In terms of w,

\[
 \gamma(w)=\frac1{4\pi}\left(\frac{w}{\sqrt{w^2-1}}-1\right),\qquad
 \alpha=\frac{w^2-1}{2}\gamma'+w\gamma,\qquad
 b_v=\frac w2\gamma'+\gamma.
\]

Writing the covariant vector kernel using derivatives of w eliminates
the parallel propagator and geodesic vectors:

\[
 Q_{a c'}=-\alpha\,\partial_a\partial_{c'}w
       +b_v\,\partial_a w\partial_{c'}w.
 \tag{12}
\]

This follows from transversality and the standard parallel-propagator
identity; `alpha-beta=gamma`. Its large-w series are

\[
 \gamma=\frac1{8\pi w^2}+\frac3{32\pi w^4}+O(w^{-6}),\quad
 \alpha=\frac1{32\pi w^3}+O(w^{-5}),\quad
 b_v=-\frac3{32\pi w^4}+O(w^{-6}).
\]

Substitution into (12) gives

\[
 Q_{a z}=\frac{z}{8\pi}\frac{\partial_a a}{a^3}+O(z^3).
 \tag{13}
\]

It has odd powers of z. Taking its source covariant derivative gives
`nabla_Y,z Q_a z=2(8pi)^(-1)(partial_a a)/a^3+O(z^2)`.
Thus the vector contribution
`-2 nabla_X,(a nabla_Y,z Q_b),z` is even in z and has NO linear-z term.
Its constant term is

\[
 +\frac1{4\pi}\nabla_a\nabla_b a^{-2}.
\]

Meanwhile `G_0=z^2/(8pi a^2)+O(z^4)` and `Box_X a^(-2)=0`.
The `-(1/2) D_X D_Y G_0` part of the scalar projector has the opposite
constant term, `-(1/(4pi)) nabla_a nabla_b a^(-2)`. They cancel exactly.
Their subsequent even powers cannot cancel or alter the linear-z term
of the mass-three scalar branch. Therefore, away from the interior
coincidence point, this calculation independently establishes

\[
 P^{(2)}_{ab,zz}(X;z,b)=\frac2\pi z H_{ab}[u^3]+O(z^2).
 \tag{14}
\]

For b in the compact source support and X fixed interior, the distance
denominators have a positive lower bound, so these boundary expansions
are uniform on that support. Coincidence and other endpoints remain
separate when this is used in a full integral. No appeal to a false
homogeneous equation for Q or to pointwise TT alone is needed.

An additional in-memory SymPy check returned
`alpha(1/v)=v^3/(32pi)+v^5/(32pi)+O(v^6)` and
`b_v(1/v)=-3v^4/(32pi)+O(v^6)`. This checks the series entering (13),
not the full numerical bitensor or a completed convolution.

### Independent aligned bitensor check

There is a compact analytic check on the parent's complete propagator
test. On the vertical geodesic X=(Z,0,0), Y=(z,0,0), z<Z, the paper's
five bitensors give

\[
 G^{(2)}_{xx,zz}=\frac{G_1+G_4}{Z^2z^2}.
\]

Its equations (5.47),(5.50), specialized to n=3, give exactly
`G_1+G_4=g/3`, for an arbitrary differentiable g. SymPy independently
returned zero for `G_1+G_4-g/3`.

The mass-three particular branch of g, from (5.40),(5.42), is

\[
 g_{part}^{1}=-\frac{3(2w^2+1)}{2\pi(w^2-1)^{5/2}}
             =-\frac3{\pi w^3}+O(w^{-5}).
\]

The mass-zero source and homogeneous radial equation have the even
large-w branches `w^(-2)` and `w^(-4)`, with the possible resonant
logarithm. They have no `w^(-3)` term. The prescribed fastest solution
cancels the `w^(-2)` branch. The leading odd term above is therefore
retained, giving

\[
 \lim_{z\to0}\frac{G^{(2)}_{xx,zz}}z=-\frac8{\pi Z^5}
 =\frac2\pi H_{xx}[u^3].
 \tag{15}
\]

For a trace-consistent reconstruction, the zz observation component is
minus twice this by the trace relation. The literal printed coefficients
do NOT obey that relation, as the subsequent check below establishes.
Equation (15) independently confirms the sign and normalization of the
xx observation component at an aligned point; it uses only G1 and G4.
It is not a substitute for the parent's general-position full
bitensor test or all component falloffs. It also explains why a generic
printed asymptotic shorthand cannot be substituted for the explicit
n=3 expression; no claim about a paper-wide error is made here.

### Global branch and action domain

The remaining global qualifications are substantive, but finite:

1. Use the specified fastest scalar/vector inverses and the complete
   regular TT Green kernel on the vacuum Euclidean filling. Do not add
   a homogeneous kernel to match the desired coefficient. The candidate
   canonical conversion is `G_E=32pi G G^(2)`, since `L=2E` and
   `L G^(2)=P^(2)`. Combining (15), the proposed general coefficient
   and (9) then gives `3G H` with the canonical half-vertex.
2. Prove convergence and differentiation for the extended source, not
   just for interior compact tests. Near interior coincidence the Green
   singularity is integrable against the smooth source, but identities
   involving differentiated kernels must be distributional. Compact
   boundary support controls the lower-boundary expansion locally;
   the upper and tangential endpoints and other index components still
   have to be controlled in the convolution.
3. A uniqueness argument must apply to the DIFFERENCE of candidate
   solutions in a specified finite-action domain. It cannot apply an
   L2 inverse theorem directly to H. For a smooth TT difference k with
   vanishing boundary forms, the constant-curvature commutator gives
   `integral nabla_a k_bc nabla^b k^ac=3 integral |k|^2`. Consequently
   `integral |nabla k|^2 >= 3 integral |k|^2` and
   `integral k L k >= integral |k|^2`. A finite-action homogeneous
   difference in this domain is zero. The source-dependent leading
   terms must cancel before invoking this inequality. This does not
   eliminate Lorentzian boundary gravitons by fiat, or identify their
   symplectic norm with a globally regular Euclidean L2 norm.
4. The parent's minimal Euclidean source scheme declares no extra finite
   metric-source vertex. A convolution qualified under that declaration
   is not by itself a derivation of the full interacting composite
   variational principle or its counterterms. Preserve that qualification
   when proceeding to SK joins, HW charge and the entropy ledger.

The proposed resolution is therefore supported analytically at the
projector-coefficient level, with an aligned tangential-component check.
The original zero-pairing objection is rejected. The vector-sector
falloff argument requires the correction (13), but the corrected argument
supports, rather than obstructs, the proposed nonzero answer. General
propagator limits, full integral endpoints and action-domain membership
must be supplied by the parent's remaining checks before the complete
Euclidean inverse claim is accepted. No SK, entropy or unification claim
is upgraded by this sidecar.

## Printed coefficient inconsistency and prospective correction

After the preceding derivation the parent reported failure of the literal
full-bitensor test, despite a successful scalar-ODE control. The parent
identified a conflict between printed equation (5.48) and the exact trace
relation (5.18), and proposed retaining that failed branch before testing
the trace-derived reconstruction at the SAME cutoffs and tolerances.
Those parent numerical failures are reported, not rerun here.

Independent primary verification: `pdftotext -f 23 -l 23 -layout` applied
directly to the archived PDF, not merely the earlier extracted text,
returns the coefficient of g' inside the bracket of (5.48) as
`2(n+2)x/[n(n+1)]`. This agrees with the primary web text extraction.
The web screenshot tool returned no viewable image in this session;
this is direct PDF text verification, not a claimed visual inspection.

An independent symbolic calculation for GENERAL n and arbitrary g,
using (5.50),(5.51), gives

\[
 \widehat G_2:=4G_5-nG_4
 =-4(x-1)^2\left[
 \frac{x^2}{n(n+1)}g''+\frac{2x}{n}g'+g\right].
 \tag{16}
\]

In contrast the literal printed expression gives

\[
 G_2^{printed}-\widehat G_2
 =-\frac{8x(x-1)^2}{n(n+1)}g'.
 \tag{17}
\]

SymPy returned both expressions exactly and the difference assertion
passed. For n=3 this changes the bracket coefficient from `5x/6` to
`2x/3`; the mismatch is `-(2/3)x(x-1)^2 g'`. It is not generally zero
on the scalar-ODE solution. This is an algebraic consistency finding,
independent of any entropy observable, cutoff fit, or numerical target.

The correction (16) is necessary if (5.50),(5.51) and (5.18) are retained.
It does NOT by itself prove all transverse equations, normalization or
short-distance distributional conditions. Those remain checks on the
prospectively reconstructed branch. In particular, a scalar ODE alone
cannot rescue a trace-violating five-bitensor expression.

The aligned xx check (15) is unaffected, since it depends on G1+G4 only.
The other aligned component must use (16) before invoking the trace
relation. Claims elsewhere in this review about the actual TT inverse
are conditional on that trace-consistent reconstruction and its remaining
gates, not an endorsement of the failed literal formula. Preserve the
literal branch and its failed output; label the new branch explicitly
as reconstructed from the stated trace equation. No novelty claim or
invalidation of the paper's overall result follows from this finding.

## Final global endpoint challenge

The parent reports that the prospectively trace-reconstructed full
bitensor passes all three original observation-point tests: final relative
errors `7.81e-5`, `8.32e-5`, `5.20e-5`, decreasing with cutoff; 60 versus
90 digit differences of order `1e-50`; scalar-branch omission errors near
`1.00008`; and six norm checks at about `1e-48`. These are parent-reported
outcomes, not numerical reruns by this sidecar. The following independent
analysis supplies the endpoint reasoning rather than inferring it from
those three points.

### Spherical source and compactification

Put the fixed interior observation point at the center of the hyperbolic
ball by an AdS isometry. Write

\[
 ds^2=dr^2+\sinh^2r\,d\Omega_2^2
 =\frac{dz^2+(1-z^2/4)^2d\Omega_2^2}{z^2},\qquad z=2e^{-r}.
 \tag{18}
\]

A compact smooth plane source for the leading dimension-three primary
has round-sphere representative `J_sphere=Omega J_plane`, since its
source Weyl weight is `Delta-d=1`. It is zero near the original
stereographic infinity and extends smoothly there. The subsequent
isometry is a smooth conformal diffeomorphism of the whole sphere with
a smooth positive conformal factor, so the transformed source remains
smooth globally. It need not be zero near the NEW stereographic infinity;
the compact sphere proof does not require that. No separate Poincare
large-z or tangential-infinity boundary is left in this compactification.

The original support is disjoint from the preparation cut. Its image
is still disjoint from the image cut, with a positive separation by
compactness. This does not retain the numerical Poincare time-gap value
or keep the cut at the same coordinate circle. Neither is required for
this Euclidean convolution. The leading primary Weyl weight is used;
finite-G anomalous dimensions and composite mixing remain outside this
argument.

For `A=pi J_sphere/2`, the spherical geodesic expansion is

\[
 F=\frac A z+\frac z4(\Delta_{S^2}+1)A+O(z^3\log z).
 \tag{19}
\]

The additional `+1` relative to the flat-boundary expansion is required
by the curvature of the sphere. With the metric (18), the leading
Hessian cancellations still give

\[
 H_{zz}=O(z\log z),\qquad H_{zi}=O(1),\qquad H_{ij}=O(z^{-1}).
 \tag{20}
\]

In particular `H_ij=z^(-1)(nabla_i nabla_j-
gamma_ij Delta/2)A+O(z log z)`. The bounds are uniform in a finite
collection of regular sphere charts, or equivalently in tangential
orthonormal frames. No singular polar-coordinate component is used to
infer a geometric divergence.

### Bounds from the complete bitensor

In the orthonormal source frame let n' be the outward radial unit vector
and t' any tangential unit vector. Let n be the observation geodesic unit
vector and tau the parallel transport of t' to the observation point;
parallel transport sends n' to -n. The trace-reconstructed bitensor gives
exactly

\[
 G^{(2)}_{ab,n'n'}=g\left(\frac13 g_{ab}-n_an_b\right),\qquad
 G^{(2)}_{ab,n' t'}=f(n_a\tau_b+\tau_a n_b),\quad f=G_5-G_3.
 \tag{21}
\]

This radial identity fails for the retained trace-violating printed G2.
The scalar branch is, away from coincidence,
`G_scalar^(2)=(1/2) H_X H_Y G_3`. Its radial generating function is

\[
 g_{scalar}=-\frac34(\partial_r^2-1)^2G_3
           =-\frac{24}{\pi}e^{-3r}+O(e^{-5r})
           =-\frac3\pi z^3+O(z^5).
 \tag{22}
\]

For an independent exact check, setting q=`exp(-r)` and
`G_3=q^3/[2pi(1-q^2)]`, symbolic differentiation gives

\[
 -\frac34(\partial_r^2-1)^2G_3
 =-\frac{24q^3(1+4q^2+q^4)}{\pi(1-q^2)^5},
\]

in agreement with the particular branch from (5.42). The difference
between these expressions simplified to zero. The two traces plus the
two transverse bitensor identities determine the remaining coefficients
from g, so this radial check identifies the scalar bitensor off
coincidence, not merely its contracted leading number.

The mass-zero source and homogeneous Frobenius branches are even at
large `w=cosh r`; the prescribed fastest combination cancels its
`e^(-2r)` term. Their remainder has
`g_even=O(r e^(-4r))=O(z^4 |log z|)`, with corresponding differentiated
asymptotics. The transverse identity is

\[
 f=\frac{g_r+3\coth r\,g}{6\operatorname{csch}r}
   =\frac{x(x-1)}3 g_x+\frac{2x-1}{2}g.
 \tag{23}
\]

The second expression was checked independently from G5-G3 and simplified
to zero against the printed G3,G5 formulas. The leading scalar terms
cancel in its numerator, so `f_scalar=O(z^4)`; the even remainder gives
`f_even=O(z^3 |log z|)`.

For two source tangential indices the bitensor uses G1, G3 and G4.
Their differential formulas bound the even remainder by
`O(z^2 |log z|)`. For the scalar branch these coefficients are `O(z^3)`:
the potentially larger term vanishes. For example, for a term `g~w^(-p)`
the leading coefficient of `w^(2-p)` in G1 is
`(p-3)(p-4)/12`; G4 has its negative and `G3=G4-g/2`.
Putting p=3 gives the claimed cancellation, with the next odd power
two orders smaller. This is why a naive bound on each differentiated g
term separately would be insufficient.

Finally each radial or tangential coordinate source index contributes
a factor of order `1/z` relative to its unit frame. More exactly,
`partial_z=-n'/z` and a tangential coordinate vector has length
`sinh r=(1-z^2/4)/z`. The coordinate mixed component consequently has
a minus sign relative to the orthonormal mixed component in (21),
which does not affect its vanishing bound. Equations (21)-(23) give

\[
\begin{aligned}
 G^{(2)}_{ab,zz}
 &=\frac3\pi z\left(n_an_b-\tfrac13g_{ab}\right)
   +O(z^2|\log z|),\\
 G^{(2)}_{ab,zi}&=O(z|\log z|),\\
 G^{(2)}_{ab,ij}&=O(|\log z|).
\end{aligned}
\tag{24}
\]

At the ball center the boundary-normalized scalar kernel is `K_3=1/8`
and `H_X[K_3]=4K_3(3nn-g)`. Thus the first coefficient in (24) is
exactly `(2/pi) H_X[K_3]`. Isotropy makes these estimates uniform over
the entire boundary sphere. Pulling the source and tensors back by the
isometry gives the general observation-point coefficient. The powers
and constants are analytic consequences of the corrected bitensor,
not fits to the three reported observations.

### Convergence and both boundaries

Combining (20),(24), the contraction measure near the conformal boundary
has the schematic size `z sum G_ab H_ab dz dOmega`. Its leading
tangential piece is `O(|log z|) dz`, hence absolutely integrable.
The mixed and radial pieces decay faster. Smoothness of J on the compact
sphere makes this estimate integrable globally in the boundary variables.

Integrate the TT Hessian identity on the ball with `z>=epsilon` and a
small geodesic sphere of radius eta about X excised. At the conformal
boundary its outward contribution is

\[
 -z\sqrt{\gamma_z}\left[
 G^{(2)}_{ab,zz}\partial_z F
 +\gamma_z^{ij}G^{(2)}_{ab,zi}\partial_j F\right].
\]

Since `partial_z F=-pi J/(2z^2)+O(1)` and
`partial_i F=O(1/z)`, (24) leaves
`J H_ab[K_3]` from the radial term. The mixed term vanishes as
`O(z |log z|)`. Uniformity on the sphere justifies the integrated limit.

At the excision sphere one must use the COMPLETE corrected kernel.
It has the regular short-distance inverse singularity `O(1/eta)`
in smooth orthonormal frames, while F and its derivatives are smooth.
The original volume contraction is bounded by a constant times
`eta d eta`, and the once-integrated boundary flux is `O(eta)`.
Both are controlled and the excision flux vanishes. After this
excision there is no additional ball-center boundary.

IMPORTANT: the isolated scalar branch in (22) involves four derivatives
of a scalar Green function and is more singular at coincidence. Its
short-distance terms cancel against the rest of the full bitensor.
The proof splits branches only for large-r boundary asymptotics; it
must NOT integrate them separately as ordinary convergent bulk kernels
or discard their distributional contact terms.

Consequently the regulated integral of the full kernel has the exact
limit

\[
 \int_{H^3}\sqrt g\,
 G^{(2)}_{ab}{}^{cd}(X,Y)H_{cd}[F_J]\!(Y)
 =H_{ab}[F_J]\!(X).
 \tag{25}
\]

This direct calculation avoids needing to place the non-L2 source in
the homogeneous TT operator domain, or invoking uniqueness of an
unproved finite-action difference. It still uses the specified globally
regular fastest kernel and its distributional transversality.

The previous review's two-field rough-operator Green boundary form is
different: in the same bounds its leading contribution is
`O(z |log z|)` and vanishes. That fact is fully compatible with the
finite once-integrated flux just used, and was not used as a substitute
for the projector argument.

### Final bounded acceptance

The endpoint argument is sound with the corrections and distinctions
above. The Euclidean BULK-ONLY convolution is qualified for the
trace-reconstructed fastest TT kernel and the declared leading-primary,
no-extra-finite-source-metric-vertex prescription. Restoring the canonical
normalization gives

\[
 \frac12\frac{3}{16\pi}(32\pi G)
 \int G^{(2)}H[F_J]=3G H[F_J].
\]

The unit-composite preparation derivative is therefore
`h_1=-3G H[F_J]/sqrt(2)` in this declared Euclidean prescription.
This is no longer justified merely as a local particular solution;
the specified Euclidean convolution now has an independent domain and
boundary calculation. The literal printed branch remains rejected and
retained. Its correction is algebraic, not entropy fitting.

This acceptance does not establish a unique fully renormalized interacting
source functional, all finite-G composite/counterterm variations, a
Lorentzian/SK composition, a surface charge, or the selected modular
diagram and full entropy ledger. These remain separate active-goal gates.
The parent-reported numerical results are not relabelled as sidecar runs.
Only this review was changed by the sidecar; no goals were updated.

### Final parent argument check

Read the completed
[parent Euclidean inverse argument](holographic_bulk_inverse_argument_20261004.md)
after writing the endpoint derivation above. **YES: its Euclidean
bulk-convolution conclusion is accepted within its explicitly declared
domain and source scheme.** This is not acceptance of a full interacting
counterterm prescription or the causal/modular calculation.

The additional short-distance check is consistent: `x=1+r^2/4+O(r^4)`
in the complete g expression gives `g=-3/(16pi r)+O(1)`, hence its
radial orthonormal contraction is `1/(8pi r)+O(1)`. The flat TT Fourier
projector gives the same radial-axis singularity; the inverse kernels
`1/(4pi r)`, `-r/(8pi)`, `r^3/(96pi)` with the stated longitudinal
derivatives reproduce that coefficient away from coincidence.

The parent's phrase about center regularity is understood as absence of
an additional coordinate boundary, apart from the observation-point
coincidence already excised; the full kernel is not pointwise regular
at that observation point. Retain the full-kernel requirement at that
excision and the distinction between the original and transformed
stereographic infinity documented above.

The parent reports 16 new focused tests and 378 passing distinct tests
(`301 holographic + 67 entropy + 10 citation`), including both
transverse identities and mixed-leg decay. None was rerun here. The
sidecar performed only the independently described symbolic identities,
primary-PDF extraction and local-link validation. An initial link check
misread adjacent LaTeX brackets and argument parentheses as Markdown
links; adding a LaTeX spacing command removes that rendering ambiguity.
The final link check passes. All sidecar commands are terminal and only
the assigned review has been edited.
