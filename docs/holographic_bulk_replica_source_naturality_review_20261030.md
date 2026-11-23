# Original finite geodesic source under the smooth-cover isometry

Independent review,2026-10-30. Only this new file owned; no agents.
Started07:54:52UTC, direct quota63%; watcher40357 confirmed live.
Deadline08:04UTC. Partial core saved before further source-domain review.

## SN1. Exact data-dependent naturality, including metric variation

Let D contain the original boundary representative gamma, boundary labels,
radial weight w, tangential density nu_c, center measure J(c)dc, bank labels
and the fixed reference C0. Let E_(g,gamma)(r,X) denote the declared normal
geodesic embedding: |dr|_g^2=r^2, orthogonal transported labels, prescribed
boundary representative. Work on its actual support where this embedding
exists and is unique. This is the declared interior-normal completion,
not a proof of equivalence to a point-primary boundary operator.

For a fixed smooth bulk diffeomorphism F with boundary map f, write
g_hat=(F^-1)^*g, phi_hat=(F^-1)^*phi and gamma_hat=(f^-1)^*gamma.
Uniqueness of the defining-function/normal-flow problem gives exactly
F E_(g,gamma)(r,X)=E_(g_hat,gamma_hat)(r,fX).             (SN1)
The radial label is UNCHANGED here because the representative was pushed.
Push nu_c, all bank/center labels and other smearing operators as data;
keep w at the same r and keep the numerical reference C0. Thus
O_c[g,phi;D]=O_c[g_hat,phi_hat;F_*D],
Q_c=(O_c^2-C0_cc)/sqrt(2) has the same identity.          (SN2)
There are two transported scalar endpoints of the SAME center c.

F is held fixed when differentiating in a local metric direction h.
It need only be an isometry at the base background: SN1 is a covariance
identity for nearby metrics g+epsilon h and their pushforwards, not a
claim that they remain in the special replica ansatz. Consequently
delta_h Q[g,phi;D]=delta_(F_*h) Q[g_hat,phi_hat;F_*D].    (SN3)
This differentiates the inverse embedding at every metric point along
each normal path. It includes the complete two G1/G3 rows. One must not
differentiate an additionally metric-dependent choice of F without its
chain-rule terms, or hold target defining labels fixed inconsistently.

Equivalently, after the admitted endpoint integration by parts, let
mu_c[g]=E_(g,gamma)*[sqrt(2pi) tau(r)r^(-1/2)dr nu_c(X)], tau=-w'.
Then mu_hat=F_*mu and D_g mu_hat[F_*h]=F_*D_g mu[h]. These are density
identities; no separate extra volume variation is added to the fixed-label
row. The original lower endpoint is Dirichlet, w(0) need not vanish,
and the normal covariance contact remains part of the prescription.

## SN2. The constant cylinder Weyl factor is computable exactly

For F_n:(rho,Theta,u)->(n rho,Theta/n,u/n), f_n(X)=X/n,
F_n^*gamma0,1=gamma0,n/n^2. At fixed cylinder representative,
r_(g,gamma0,n)=n F_n^*r_(g_hat,gamma0,1) throughout the common collar.
Indeed constant rescaling preserves the eikonal equation and changes
the induced boundary representative by n^2. The normal paths agree,
with F_n E_n(r,X)=E_hat(r/n,X/n). This holds off background as in SN3.

Substitute r=n s in the ORIGINAL derivative-defined operator. Exactly,
O_(n,w)(X)=n^(-1/2) sqrt(2pi) integral ds w(n s)
                    partial_s[s^(-1/2)phi_hat(E_hat(s,X/n))]
             =n^(-3/2) O_(1,w_n)(X/n), w_n(s)=n w(n s). (SN4)
The normalization integral w_n ds equals integral w dr. Equivalently
tau_n(s)=n^2 tau(n s), and the physical source density is
sqrt(2pi) n^(1/2) tau(n s)s^(-1/2)ds (f_n*nu_c)(X_hat).
For nu_c=f_c(X)d2X, f_n*nu_c=n^2 f_c(n X_hat)d2X_hat.
No extra n is to be appended to these already transformed measures.

Thus the familiar n^(-3/2) coefficient is accompanied by a CHANGED
radial profile, tangential density, centers and cut labels. It does not
license a point-primary replacement of the finite regulated operator.
With no tangential smear, Q_n=[n^-3 O_(1,w_n)^2-C0]/sqrt(2),
NOT n^-3 times a Q with the old subtraction. C0 has zero metric and
replica variation in its original labels; recentering would change Q.

## SN3. Original plane representative: preserve the nonconstant Weyl data

AT2 gives gamma_plane=Omega_R(u,Theta)^2 gamma0,n,
Omega_R=R/(cosh u+cos Theta), sheet by sheet. Its pushforward to the
unit-period cylinder is
gamma_hat_plane=n^2 Omega_R(n U,n phi)^2(dU^2+dphi^2).    (SN5)
It is generally NOT the usual uniformizing-plane representative
Omega_R(U,phi)^2(dU^2+dphi^2). The original point at infinity is handled
by its proper chart; no claim of a bounded global Weyl factor is made.
SN1--3 remain exact with SN5 and the pushed original labels/densities.
Replacing SN5 by the standard target plane or cylinder representative
requires the corresponding finite geodesic change, including path bending
for position-dependent Weyl factors. The constant formula SN4 alone
does not calculate that change. Equality of near-boundary leading powers
does not make finite normal paths equal.

For a heat operator genuinely defined using the flat cylinder Laplacian,
coordinate rescaling gives t_hat=t/n^2. The original plane heat/cap
operator instead must be conjugated with its measure, representative and
labels; the cylinder scaling is not a replacement for that conjugation.
The radial scaling proof uses substitution/weak differentiation only;
it does not promote the original finite radial joins to smooth functions.

## SN4. Source dual and preparation stress: the complete chain rule

Use the same transported proper scalar covariance and original common
regulator. Its normalized expectation is
W_c[g,D]=(mu_c[g] G_g mu_c[g]-C0_cc)/sqrt(2).
For two explicit slots, its first variation is
sqrt(2) delta W_c=(delta mu_1)G mu_2+mu_1 G(delta mu_2)
                                  +mu_1(delta G)mu_2. (SN6)
Each mu is the SAME original row; the slots are kept distinct until the
inherited ordering/contact prescription is applied. There is no delta C0.
Covariance naturality and SN1 imply W_c[g,D]=W_c[F_*g,F_*D].
At fixed n choose F=F_n and apply SN3. Define K by the original convention
delta_h W_c=(1/2) integral dV_g K_c^{ab} h_ab.
Changing variables for every compact metric test proves, as a dual,
K_hat_c[g_hat,F_*D]=F_*K_c[g,D].                         (SN7)
In particular K_c[g_n,D_n]=F_n^*K_c[g_1,F_(n*)D_n],
NOT F_n^*K_c[g_1,D_1] with an unchanged source array.

The covariance-variation slot in SN6 is the original minimal Wick stress
sqrt(2)S(L_c,L_c), L_c=G_g mu_c. The two embedding-variation slots define
-P_c through <delta_g Q_c>=-(1/2) integral dV_g P_c^{ab}h_ab.
Thus K_c=sqrt(2)S(L_c,L_c)-P_c=-T_c with the original sign. Scalar
naturality gives L_hat=F_*L; stress naturality and SN7 then give
P_hat=F_*P. Equivalently this follows directly from the two row terms.
P_hat is the actual transformed metric-dependent preparation, not the
old P formula with only its scalar background density replaced.

For explicit coordinates write k^{ab}=(sqrt(g)/2)K^{ab}. Then
k_hat^{AB}(Y)=[|det DF|^-1 (DF)^A_a(DF)^B_b k^{ab}](F^-1Y).
This accounts for the Jacobian and BOTH tensor slots. The mixed-slot
coefficient is split between zi and iz before this tensor transport.
Every path point in G1/G3 is carried by F, not just its scalar endpoint.

If the source dual is bounded on the admitted metric form domain, SN7
extends from compact tests by density and the isometric domain map.
Then the auxiliary half-vertex response transports as +D_n K_n/2.
This is an actual source-dual identity for the declared finite-geodesic
completion with its fully transported data. It adds no second P, and it
does not imply that K_n is independent of n in target coordinates.

## SN5. Exact scope: proper gauge Ward identity versus background transport

For a proper boundary-trivial diffeomorphism, D is unchanged at the
boundary. Differentiating joint covariance gives
delta_g O[Lie_v g]+delta_phi O[Lie_v phi]=0.
This is the original compact Ward identity underlying the preparation
stress. The replica F_n changes boundary coordinates/representative and
angular identification; it is not such a proper gauge transformation.
Its naturality is SN1--7 WITH transformed D, not a Ward assertion with
the physical source held fixed. Sharp windows still carry their original
root/lateral/contact terms. No nonlinear BRST cut theorem follows here.

The exact remaining analytic condition is existence/uniqueness of the
normal-geodesic embedding on the WHOLE finite source support, and
admissibility of its differentiated dual in the transported proper domain.
Geodesic defining functions are initially collar objects. Naturality
transports any domain where the declared embedding already exists; it
does not by itself exclude finite-depth caustics for every integer n.
The earlier near-one finite-family source estimates are not a proof for
all integer saddles. Nor does the scalar background row alone fix its
off-background completion: SN3 uses the DECLARED normal-geodesic one.

At a common finite regulator the change-of-variables identities retain
normal contacts, centering and normalized covariance derivatives. A
continuum exhaustion inherits them only on the admitted dual topology;
this review supplies no new RT trace or unregulated determinant limit.
Boundary CFT point-primary equivalence, physical constrained sewing,
noninteger state continuation and entropy remain outside this result.

## SN6. Exact receipts

Read AT1--5 at SHA256
eebc33b22f254c0809fcb39f9a5876b710f9ada735ca3cf6e4acfd3166775d4d.
ACCEPT AT2's boundary representative and AT5's constant defining-function
rescaling on the corresponding collar. Equation(SN4) is its finite-row
test. Equation(SN5) is the original-plane qualification; it is already
consistent with AT2/AT5's warning. No fresh full atlas/domain audit is
claimed. This review proves the data-dependent source chain rule, not
identification with an unchanged target regulator or a point primary.

Original interior-normal definition/variation, read in full:
89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a.
RS5--9/9a targeted read:
9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933.
Ordered source G1--3 and source conventions:
1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a.
Modular source density/both-endpoint definition:
98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0.
Original sign equation(5), radial-contact candidate:
d7e55c07bf51309d877104dfd0e1483a29d8be9a0cc15905dd3888356d97db09.
Conserved source CR1--3 targeted read:
dacfa4387dc3b9f75bd32419abbea872d421cfa52c019d133c1dc8b6358296c9.
Prior matter-source MS1--6 scope inspected, not a new spectral proof:
9f191882d76260578d8068534d63c30e6331a6992cd7bced24a3d303493f3cbd.

Disposition: source-dual naturality PROVED for the declared operator on
its existing finite geodesic domain, with transported data and proper
scalar covariance. Global admissibility for every integer n is not proved
by this review. No numerical tests or new spectral estimates were needed.

Operational record: direct checks07:54:52,07:55:47,07:57:26,07:59:13,
08:02:14,08:02:45,08:03:27. The07:59:13--08:02:14 interval was181.224s and
violated the120s direct cadence. Watcher40357 remained live at62%, but
does not cure the lapse. Physics finished08:02:45UTC; final guard62% at
08:03:27. Watcher inspected through08:03:19 and stopped08:03:27UTC with
confirmed exit130. Only this owned file was edited; no agents launched.
