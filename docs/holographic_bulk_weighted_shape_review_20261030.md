# Weighted classical shape and the quantum-force ledger

Independent bounded review, 2026-10-30. Sole owned file; no agents or
source changes. Started11:36:07UTC,42%; deadline11:45UTC. Actual input is
the fixed-n=2 auxiliary Euclidean mean M=D_H K/2, not a physical QES mean.
SH1--3 read fully at SHA256
9b1757bb5c45317cecadafb13674e8b9ace4ce48f072efe4bddd3281780cf0b0.
Partial disposition: ACCEPT classical statement with the normalization
and domain qualifications below. Quantum-force applicability is separate.

## WS1. Force, parallel frame and factor

In a parallel Euclidean normal frame along the geodesic, varying its
normal acceleration gives chi''-chi+delta Gamma_ee. Hence
J chi=f[M], J=-partial_ell^2+1,
f_A=n_A^a[(nabla_e M)_ea-(1/2)(nabla_a M)_ee].
The connection sign agrees with E14. Background acceleration is zero,
so first-order normal-frame renormalization adds no force term. This
does not determine the moving-frame terms in a separate edge current.
Both normal components are retained.

For a normal displacement chi, variation of (1/2)int M_ee is
int M_eA chi'_A+(1/2)chi_A(nabla_A M)_ee. Fixed-anchor integration by
parts gives -<f,chi>. The curvature-minus-one index form is <chi,Jchi>.
The epsilon^2 length coefficient is therefore
 A2_shape(chi;M)=1/2<chi,Jchi>-<f,chi>,
 A2_shape(M)=-1/2<f,J^-1 f>.
The mixed metric Hessian is -<f1,J^-1 f2>; for identical directions
the second derivative is twice the diagonal epsilon^2 coefficient.
No direct metric quadratic term or second-order metric response is here.

## WS2. Weighted inverse and simultaneous limits

On RT, w=C cosh(ell)^delta, delta=1/4, with bounded normalized
derivatives and |(log w)'|<=delta. The inherited weighted-mean theorem
gives wf in L2 and w(f_t-f)->0 in L2 for the SAME whole-cover heat.
The kernel (1/2)exp(-|ell-v|), and its first derivative in ell, are
bounded after conjugation by (1/2)exp(-(1-delta)|ell-v|). Young's
inequality bounds w chi and w chi' in L2. Since chi''=chi-f,
w chi belongs to H2. Weight derivatives are included in this assertion.
Also chi,chi' belong to L1 because w^-1 belongs to L2.

For u=J_T^-1 f on [-T,T] with zero endpoints, test the equation with
w^2 u. Exactly,
 int |(wu)'|^2+(1-|(log w)'|^2)|wu|^2=int (wf)(wu).
This gives a T-independent weighted H1 bound for delta<1. Its zero
extension is H1; its derivative may jump, so global H2 is NOT claimed.
For fixed f, chi-u inside the interval is the homogeneous sinh
interpolation of chi(-T),chi(T). Its weighted H1 norm is bounded by
C_delta sum_+- w(+-T)|chi(+-T)|. These endpoint values tend to zero
since w chi is H1. The exterior weighted H1 tails tend to zero too.
Thus Ext(J_T^-1 f)->J^-1 f in weighted H1.

Finally the norm of Ext J_T^-1(f_t-f) is uniformly bounded by
C_delta||w(f_t-f)||_2. Adding the fixed-f exhaustion error proves
joint convergence for ANY t->0,T->infinity sequence. The bilinear
<f_t,Ext J_T^-1 g_t> converges by these strong bounds. No uniform
spatial Gaussian regulator or moving-source limit is inferred.

## WS3. Actual Taylor coefficient and the gauge control

The weighted collar bootstrap gives bounded sufficiently high derivatives
of M on a smaller uniform tube around RT. Weighted H2 gives bounded chi
and chi', so its small normal graph stays in that tube. Subtract the
unchanged vacuum length before expanding. The first variation is L1 by
WM6; quadratic terms are integrable by the L2 bounds on M's jets and
chi,chi'. Higher Taylor remainders are bounded by a small uniform factor
times these integrable products, using the higher collar regularity.
Thus SH's quadratic coefficient is a genuine local classical area
variation, not only a finite-interval formal identity. No regularity of M
at its separated compact caustics is needed for this tubular calculation.

Independently checking the saved pure-coordinate-change control gives
h_xr=u', partial_r h_xx=2u, f=u''-u=-Ju and chi=-u. The exact pulled-back
metric has the SECOND-order fixed-curve length term (u^2+u'^2)/2.
Adding the integrated-by-parts stationary shape density u(u''-u)/2
gives (uu')'/2, with zero integral for compact u. Before integrations
by parts the exact inverse-image curve has unchanged length pointwise.
The second-order metric term is essential: a straight family
g+epsilon Lie_V g alone is not the full diffeomorphism orbit at this order.
This verifies the parent's sign/factor, not a new physical gauge identity.

Normalization: here M is STRIPPED O(G), and g_lambda=g+lambda M+... .
The actual displacement is lambda chi with chi=J^-1 f[M]=O(G).
The classical shape contribution to length/(4G) is
 -lambda^2/(8G)<f[M],J^-1 f[M]>=O(lambda^2 G).
The candidate's sentence M=O(lambda G) must mean lambda M. Its other
classical formulas are accepted with that correction. They do not include
the direct fixed-embedding metric term, second metric response, prescribed
nonzero anchor variations or the original reference subtraction twice.

## WS4. Quantum order ledger: reuse, not a new Schur identity

The provisional bulk ledger in state_argument_20261001 already contains
x=-4G lambda H^-1 f_total and -2G lambda^2<f_total,H^-1 f_total>.
Its f_total is a generalized-entropy gradient, NOT SH's connection force.
Use different names to avoid a sign or factor-of-4G error.

Conditionally let the ORIGINAL regulated generalized entropy be
S_gen=A/(4G)+S_bulk+the prescribed additional terms, about a stationary
reference surface. Write g_lambda=g+lambda M+..., x_lambda=lambda chi.
Define k by the mixed variation at fixed reference embedding:
 partial_lambda delta_X S_bulk|0[eta]=<k,eta>.
It includes the state/region identification appropriate to that functional;
metric, reference, source/anchor and counterterm variations cannot be reset.
Any other prescribed entropy force must be added separately to k.
No such actual force is computed by the auxiliary n=2 mean theorem.

Let B_bulk be the reference bulk-entropy shape Hessian. At quadratic
order in lambda the shape-dependent coefficient is
 Q(chi)=<chi,Jchi>/(8G)-<f_metric,chi>/(4G)
                   +<k,chi>+(1/2)<chi,B_bulk chi>,
where f_metric=f[M]. Thus
 (J+4G B_bulk)chi=f_metric-4G k.
If B_bulk is O(1) and relatively bounded in the Jacobi form, and the
same anchored inverse exists, f_metric=O(G) gives
 chi=J^-1(f_metric-4G k)+O(G^2),
 Q_stationary=-1/(8G)<f_metric-4G k,J^-1(f_metric-4G k)>+O(G^2).
Equivalently, at order G this is
 -<f_metric,J^-1 f_metric>/(8G)
 +<f_metric,J^-1 k>-2G<k,J^-1 k>.
Here f_total=k-f_metric/(4G), exactly the old ledger's convention.
The mixed Hessian in two source directions is the polarization
-<F1,J^-1 F2>/(4G), F_i=f_metric,i-4G k_i, at this order.

A bulk shape gradient lambda k with k=O(1) therefore changes the actual
displacement at O(lambda G) and its stationary entropy at O(lambda^2 G).
It is NOT required to be O(lambda G) itself. This is allowed order
counting, not proof that this source's k is nonzero or has that domain.
At minimum k in H^-1 of the anchored normal line makes the Jacobi-form
pairing finite; weighted L2 would give the stronger WS2 estimates.
Neither follows from weighted metric traces. If the reference has a
nonzero zeroth-order entropy force, retain its reference displacement
instead of calling the classical RT curve quantum stationary.

The Schur expression already includes the displacement area and mixed
entropy/metric terms; do not add them again. Euclidean nonpositivity
does not establish a Lorentzian or physical entropy sign. Actual physical
metric identification, entropy force, renormalization and the original
state/observation prescription remain open. No numerical force is fitted.

The B_bulk power counting is at a FIXED common regulator. Removing it
requires the original finite renormalized shape Hessian and its relative
form bounds; no uniform ultraviolet limit or new counterterm is implicit
in the O(G^2) remainder. The same qualification applies to first-law
differentiation and its exchange with the shape derivative.

## WS5. Concrete next force, not an unexplained unknown

Read the archived primary paper2512.11754v2, text lines346--410,
equations2.8--2.14. It writes the bulk shape derivative as the vacuum
modular shape expectation minus the relative-entropy shape derivative.
In its x+ convention,
 delta_(X+) <K_vac>=-<P_+;r>,
 P_+;r(y)=2pi int_0^infinity T_++(x+,0,y) dx+.
Thus at a common regulator with jointly differentiable first-law data,
the fixed-background first state-order force is
 k_+(y)=-2pi int_0^infinity partial_lambda<T_++>_0 dx+,
since partial_lambda delta_X S_rel|0=0. This identifies an explicit
route using the original prepared state's Gaussian stress. It does NOT
replace its actual source by a different state or prove its null-integral
domain. The opposite horizon, reference/metric terms, and conversion
from these null shape coordinates/density to the parallel normal-frame
pairing in WS4 must retain their original orientations and normalization.
The auxiliary n=2 Euclidean force is not that identification. Evaluating
and bounding this actual half-horizon stress functional is a next target,
not a calculation performed here. No infimum or finite-state relative
entropy term has been deleted beyond the stated linearized hypothesis.

## Receipts and disposition

ACCEPT SH1--3 at the opening hash for fixed-anchor classical Euclidean
area, with M stripped O(G), zero extensions only H1, and actual-mean
common-heat convergence. No QES or physical entropy conclusion follows.
Read weighted-mean review in full, SHA256
98946550dfe9b207cb2be1ec276f6e520e540e10e45c96a703b8b957ee812b5e;
original E14--E16 targeted, SHA256
512dece9e45230caecaf4a44de338c85b64dbc8561e6895fdfe02ff7abd5bdf8;
combined_shape_results in full, SHA256
e15440d37d60a9ab6b29dde8b1887d72438c2c29e74405baed1a1fce0ef55a45;
original provisional state ledger targeted, SHA256
28ae929d360f9eb256338828d2711306d694cdff78253e10a2f1aede16de73ae;
archived primary text, SHA256
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7.
The Oct24 mixed-state QES results were inspected only to distinguish
that different source and its already known Schur algebra; none of its
numerical forces is imported into this original preparation.

## Operational record

Direct guards UTC:11:36:07.972561,11:36:22.487243,11:37:17.021239,
11:38:46.396555,11:40:22.156052,11:40:50.596162,11:41:51.082311,
11:43:14.765210,11:44:03.686429. Maximum interval95.760seconds;
no120second cadence lapse. Weekly meter42% at start,40% at close,
decision continue throughout; reserve30%, stop35%/unknown respected.
Own45second watcher75447 confirmed live, repeatedly inspected, then
stopped with terminal exit130 at11:44:03UTC. Physics stopped then,
before11:45 deadline. Only this owned file changed; no agents, new
scripts, numerical campaign, source changes or frozen-file edits.
