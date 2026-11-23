# Null half-horizon force: affine geometry and state-first-law scope

2026-10-30. FINAL SCOPED REVIEW. Sole owned file, no agents.
Deadline12:00UTC. Direct start11:51:06.809246UTC40%; watcher57242 live.

## NG1. Exact affine parametrization and invariant measure

Use Lorentzian Poincare g=z^-2(-dt^2+dx^2+dz^2), AdS radius one,
s=sech(ell), c=tanh(ell). On RT, (t,x,z)=(0,a c,a s),
e=partial_ell, n=z partial_t, m=z(x partial_x+z partial_z)/a outward.
These form a parallel orthonormal frame along the RT geodesic;
g(n,n)=-1 and g(m,m)=g(e,e)=1. Put
k_+=(n-m)/sqrt(2), k_-=(n+m)/sqrt(2), so k_+.k_-=-1.

For lambda>=0 define u=1+lambda s/sqrt(2) and
 X_+(lambda,ell)=(a(1-1/u),a c/u,a s/u),
 X_p(lambda,ell)=(-a(1-1/u),a c/u,a s/u).
Their initial velocities are k_+ and -k_- respectively. Both are NULL
AFFINE geodesics: X''=-2(u'/u)X', z'/z=-u'/u, and the conformal null
geodesic equation is X''-2(z'/z)X'=0. Thus lambda is normalized by the
stated unit null frame, not the boundary time or a freely scaled x+.
The tangent k(lambda)=X'(lambda) is parallel transported along its ray.

The horizon tangent E=partial_ell X at fixed affine lambda obeys
g(E,E)=1 and g(E,X')=0. To see the first equality, write the spatial
radius rho=a/u: the rho-derivative term cancels -dt^2, leaving
rho^2(d(c,s)/dell)^2/z^2=s^2/s^2=1. Consequently the transported
transverse measure is exactly d ell, and the flux measure is
d lambda d ell. No extra a, z, lapse or sqrt(2) multiplies this measure.
The entire half-generator has lambda in[0,infinity); its boundary tip
t=+a or -a is at infinite AFFINE parameter, although finite t.

## NG2. Future/past signs and parallel-normal components

Near RT use inward spatial normal -m and null shape coordinates with
partial_(X+)=k_+, partial_(X-)=k_-. The retained wedge has X+>0,X-<0.
The future half-horizon runs X+ from0 toinfinity; the past runs X- from
-infinity to0. Increasing the entangling X+ removes a future lower
segment, while increasing X- adds a past upper segment. In the paper's
canonical half-horizon convention this gives the covector components

 q_+(ell)=-2pi int_0^infinity delta_state<T(k_+,k_+)> d lambda,
 q_-(ell)=+2pi int_0^infinity delta_state<T(k_p,k_p)> d lambda,
 k_p=X_p'=-parallel_transport(k_-).                     (NG1)

The past tangent sign squares inside T; the PLUS outside the second
integral follows from the shape orientation, not from squaring a vector.
Equivalently its oriented integral is int_-infinity^0 T_-- dX-.
For a normal displacement chi=chi_n n+chi_m m,
zeta+=(chi_n-chi_m)/sqrt(2), zeta-=(chi_n+chi_m)/sqrt(2), hence

 delta_shape S=int d ell [k_n chi_n+k_m chi_m],
 k_n=(q_++q_-)/sqrt(2), k_m=(-q_++q_-)/sqrt(2).            (NG2)

These are LOWER normal-force components. Raising the normal index gives
k^n=-k_n, k^m=k_m. A Euclidean positive normal pairing must not silently
replace this Lorentzian convention. Time-reflection of the actual state,
if separately established, would imply q_-=-q_+ and k_n=0; it is not
assumed here for an individual original prepared-source label.

Rescaling a generator k to c(ell)k changes its affine coordinate to
lambda/c and its flux integral to c times the old integral; the shape
coordinate changes inversely. Their pairing is invariant. In the old
Oct4 convention p=T+X_in, m_old=X_in-T, one has p=sqrt(2)X+ and
m_old=-sqrt(2)X-. Thus q_+=sqrt(2)s_p and q_-=-sqrt(2)s_m, reconciling
its two MINUS horizon signs with NG1. No factor may be transferred from
this null-coordinate change into the original scalar source.

## NG3. The SAME prepared state and the joint first-law statement

Use the actual G5 scalar family, not a primary or affine mixture:
the ket is the negative-Euclidean-time preparation exp(-epsilon Q_J,ket),
with the reflected bra and its normalized positive scalar state. Here
epsilon is the STATE parameter, distinct from affine lambda above.
The full covariance derivative at zero is
G'_0=-sqrt(2) G L^* L G, where L contains the original radial tau,
cap mask, heat density and original center measure. The fixed C0 term
has zero state-dependent stress insertion after normalization. Both
banks are already included; an extra bra factor two would be wrong.
G5 supplies an analytic prepared vector and smooth normalized state on
the free scalar algebra. It does not by itself supply a shape derivative
of that algebra's reduced entropy or identify an interacting state.

At a common faithful density-matrix regulator, let rho_(epsilon,zeta)
and rho_(0,zeta) be the ACTUAL state and vacuum restricted to the SAME
deformed region, both pulled back by the same cut identification. For
each zeta, normalization gives
 partial_epsilon Srel(rho_(epsilon,zeta)||rho_(0,zeta))|0=0.
If this family is jointly differentiable to the mixed order in question,
 partial_epsilon delta_zeta Srel|0=0.                    (NG3)
For finitely many Gaussian modes this is justified on a smooth fixed
cut realization whose reduced symplectic eigenvalues stay strictly
above1/2; entropy is then smooth in the covariance. Finite mode number
alone does not supply the cut identification or this nondegeneracy.

Equation2.8 then gives delta_zeta partial_epsilon S_bulk
=delta_zeta partial_epsilon<K_vac,zeta>. Applying its2.12 half-horizon
formula gives NG1, subject to the SAME canonical shape/pullback
prescription. The modular-operator pullback commutator cancels its state
pullback counterpart; holding the pulled-back state fixed would change
the variation. No differentiation of the Connes-flow infimum is needed
for NG3, and no finite-state relative entropy term is set to zero.
These statements are fixed-background and first STATE order only.

## NG4. HF3 receipt and the actual endpoint/domain bound

Read frozen HF1--4 at SHA256
974aeab399f046a7ba9fd59e282d24802764b4b421875415847f6c30975f5130.
For p=1/u and c_aff=sech(ell)/sqrt(2), dp/dlambda=-c_aff p^2.
Writing L=z0^(3/2)p^(3/2)A(p) gives exactly
 int_0^infinity (partial_lambda L)^2 d lambda
 =c_aff z0^3 int_0^1 p^3[(3/2)A+p A']^2 dp.              (NG4)
Combining the ORIGINAL Wick coefficient -sqrt(2) with -2pi in NG1
gives the HF3 coefficient +2pi a^3 sech(ell)^4. ACCEPT this factor,
affine normalization and d ell measure. On the past curve use instead
A_past(p)=A(-a(1-p),x0 p,z0 p); the q_- coefficient is
-2pi a^3 sech(ell)^4 with the same p-integrand structure. The square
is a bilinear square, not an absolute square; reflected banks give a
real result without an extra multiplicity or positivity assertion.

HF1's image difference and source gap give bounded finite observation
derivatives of A on the closed wedge. NG4 therefore yields an absolute
flux majorant C sech(ell)^4 after the unchanged source-center integral.
Derivatives in ell at fixed p preserve this power: all derivatives of
x0,z0 are bounded, z0'/z0 is bounded, and HF1 differentiates only the
kernel, not the nonsmooth radial joins. Thus q_+,q_- and each prescribed
finite ell derivative belong to weighted L2 for cosh(ell)^delta,
delta<4, and to L1. This establishes in particular an H^-1 normal-force
functional on anchored H1 displacements, and stronger weighted L2
control for Jacobi inversion. It proves no sign or fitted force value.

The p^3 endpoint factor handles infinite affine distance. The explicit
sech^4 factor handles ell->both infinities; treating either endpoint
only at fixed value of the other would be insufficient. No boundary
term is obtained merely by identifying the finite Poincare tip time
with a finite affine endpoint. Whole-heat or other regulator limits
must converge to this same canonical stress pairing; their joint
continuation/source limit is not automatic from the continuum formula.

## NG5. Precise entropy interpretation and remaining limit test

One can define S_linear(zeta)=partial_epsilon S(rho_(epsilon,zeta))|0
by the first law wherever its vacuum modular expectation is admitted,
and then take its shape derivative. This ORDERED operation uses no
unproved interchange with a nonlinear continuum entropy derivative.
For compact normal profiles the canonical continuum modular-shape
prescription underlying primary2.12 includes the operator/state
pullback cancellation. The older Oct4 proof's local cutoff estimate
uses only smooth state-dependent two-point jets near the cut: its
state-dependent connected canonical T-T singularity is O(distance^-3),
giving O(epsilon log(1/epsilon)) for the excised half-sided term.
HF1 supplies those finite local jets for the actual G5 tangent as well.
Accordingly that LOCAL estimate is applicable with these actual rows;
it is not restricted to a point-primary source. Its unchanged canonical
minimal stress and reflecting-boundary prescription remain essential.

With this inherited canonical prescription, NG1 is the admitted shape
derivative of the first-law linearized entropy on compact profiles, and
the proved stress bound gives its continuous H1-profile extension.
This does not prove differentiability of the full continuum entropy
in both state and shape, or that another cut regulator has the same
finite part. For that stronger assertion one must control the mixed
state/shape limit, its local contact/counterterm prescription, and
uniform horizon/RT-end exhaustion. An actual reflecting brick wall or
an added phi^2 cut term is not justified by the local estimate above.
The minimal scalar is not replaced by improved stress merely because
its mass has the conformal value. Metric/reference variations, QES
matter force beyond this order, and gravitational cut matching remain
separate. No n=2 auxiliary mean has been substituted for the n=1 state.

## Receipts and disposition

ACCEPT HF3 affine curve, invariant measure, future coefficient and the
past/parallel-frame dictionary NG1--2. ACCEPT the stated actual-source
stress domain conditional only on its explicitly read HF1 kernel/state
dictionary, independently corroborated by complementary NS1--2. The
canonical shape-of-linearized-entropy scope is NG5; stronger entropy
and physical-cut conclusions are not accepted or claimed.

Primary2512.11754v2,2.8--2.14 (local archived text):
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7.
Primary1605.08072v1,eq14 future/past and pullback convention:
3c6915d3431035165c3d07eda7c7a06af672efb565f43d10a5a7452fafd7d4e4.
Actual Gaussian G1--5/state scope:
a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114.
WS5 first-law qualification:
aa04d9df32e7fd89ba1d8c84d12dd6e6ce08c309370f96ec2fd9aec7879625af.
Oct4 entropy-shape state/normalization/canonical cutoff argument1--11:
50e08cd6289bd8b1ab726956727f6ef7a16712714956859f55cf955b1dbff377.
No new literature, numerical campaign, agents or frozen edits. Parent's
symbolic controls were not rerun and are not substituted for this proof.

Direct quota times:11:51:06.809246,11:51:37.093724,11:52:42.277352,
11:53:24.797859,11:54:33.654611,11:54:40.785461 (all40%),
11:57:07.775233 (39%). Last interval146.989772s was a definite cadence
LAPSE despite the live inspected45s watcher. All preceding intervals
listed above were<=120s. No claim that the watcher excuses this lapse.
Further direct guards11:57:53.858894 and11:58:15.121800UTC both39%,
decision continue. Watcher57242 last inspected report11:58:03.260587UTC
39%, then stopped with confirmed exit130. A failed closeout patch made
no change and was corrected. Mathematical work stopped before12:00.

Complementary NS1--2 and NS3 through its weighted-domain display read at
working SHA2ecdcadbe962e2daeb6eb20e1cd10d69f75dfe972da6733a1a01986067b463de;
this receipt does not cover subsequently appended interpretation text.
This review is now frozen.
