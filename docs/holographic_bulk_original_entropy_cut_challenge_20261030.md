# Original entropy cut: challenge of the NG5 transfer

2026-10-30. FINAL SCOPED CHALLENGE. Sole owned file; no agents.
Deadline12:11UTC; original-regulator coefficient/contact gate remains open.
Started12:05:17.222323UTC39%; watcher3948 confirmed live and inspected.

## EC1. A local contact estimate DOES transfer, with a precise scope

Use the ORIGINAL G5 normalized Gaussian family and NS5, retaining the
minimal scalar action, fixed C0 and the complete reflected source.
On a fixed compact neighborhood of the entangling surface separated
from the preparation and physical boundary, NS5 gives
 ||Delta W_lambda||_Ck<=C_k|lambda|,
 ||partial_lambda Delta W_lambda||_Ck<=C_k,
 ||Delta W_lambda/lambda-Wdot_0||_Ck<=C_k|lambda|.
The constants are uniform for small two-sided lambda, by the bounded
source-space resolvent and the actual source-Hilbert kernel jets.

For canonical continuum point splitting, Wick's connected TT difference
contains vacuum times Delta W and Delta W squared. Two differentiated
vacuum fields in three dimensions give at worst distance^-3; all jets
of Delta W are smooth. Therefore, off the diagonal,
 |Delta <TT>_conn|<=C|lambda|(d^-3+1),
 |partial_lambda Delta <TT>_conn|<=C(d^-3+1),
with the corresponding O(|lambda|) difference-quotient error bound.
Compact smooth coordinate pullbacks with bounded derivatives preserve
this local estimate uniformly in a small shape neighborhood.

The Oct4 near-cut integral is then bounded by
 C|lambda| epsilon int_0^L rho/(epsilon+rho)^2 d rho
 <=C|lambda| epsilon(1+|log epsilon|).
Its first state derivative has the same bound without |lambda|; the
state-difference-quotient error has an extra |lambda|. Thus the LOCAL
excised canonical TT contribution has a uniform state derivative and
vanishes as epsilon->0. This is a real transfer of the actual-source
estimate, not merely a formal first-law assertion. It concerns the
unmodified continuum covariance and its geometric excision, not a
boundary-conditioned covariance at a shrinking physical wall.

It does not by itself bound the entire half modular integral: its
separated part and any contour-crossing terms must be retained in the
original modular/pullback identity. NS controls the half-horizon stress
tails; it is not automatically a bound for arbitrary modular-resolvent
correlation functions. No phi^2 cut term or improved stress is introduced.

## EC2. The missing mixed entropy estimate is explicit

Distinguish three assertions. (i) Differentiate the state first at each
fixed region, obtaining the first-law functional, then differentiate that
functional in shape. (ii) Differentiate the entropy SHAPE force in the
state and pass to the original continuum. (iii) Realize either through
the original common gravitational replica/cut regulator. NG5 gives a
canonical interpretation of (i); neither its local estimate nor HF/NS
establishes (ii) or (iii). At a faithful finite regulator (i) and (ii)
agree if its state/shape family is smooth; this is not a uniform limit.

For a compact profile chi, let D_e(lambda,theta) be relative entropy of
the actual state and vacuum on the SAME theta-deformed region at cutoff
e. The needed sufficient remainder estimate is, for small lambda,
 |partial_theta D_e(lambda,theta)|<=C_chi lambda^2,
uniform in e and theta near0, with compatible convergence. More weakly,
uniform o(lambda) would suffice for this first-state derivative. A
concrete stronger gate is a uniform bound on
partial_theta partial_lambda^2 D_e(u,theta) for small u, together with
the normalized zero/first-order identities. Taylor's integral remainder
then proves the displayed estimate. Pointwise D=O(lambda^2) in each
region, or a uniform C0(shape) estimate, does not imply it in C1(shape).

At lambda=0 the second state derivative is the BKM form. For a finite
density rho=rho_0,theta, state tangent v=partial_lambda rho|0 and
R_t=(rho+t)^-1, this is
 B_theta(v,v)=int_0^infinity Tr(v R_t v R_t)dt.
Its shape derivative involves the explicit integrand
 2 Tr(v_theta R_t v R_t)
 -Tr(v R_t rho_theta R_t v R_t)
 -Tr(v R_t v R_t rho_theta R_t).
A uniform integrable bound for these terms (and the corresponding nearby
lambda terms in the full second derivative) is a SPECIFIC missing
operator/correlation estimate. G5's source-space trace-class resolvent
does not bound these reduced-density modular resolvents near t=0.
G5 explicitly disclaims a uniform nonzero-lambda BKM bound; its fixed-
region tangent theorem supplies no shape derivative of that norm.

Smooth Delta W controls local Wick correlations, not inverse powers of
the entanglement spectrum. The full metric/shape Gaussian covariance
also requires the actual moving subregion realization. This identifies
the gap without claiming a divergent force or an alternative state.
For the selected lambda^2 G calculation one may retain the coefficient
defined by first-state differentiation at the common regulator; equating
it with the continuum physical shape force needs the above exchange.

## EC3. The original cut cannot be replaced by continuum point splitting

Primary1605.08072v1 Appendix A explicitly separates its fictitious
excision from a physical boundary-conditioned regulator. Eq104 contains
epsilon int_boundary zeta_mu n_nu <T^munu K_A>_connected. Eqs106--109
warn that the HALF modular quantity can retain a state-dependent cut
term, even when the full modular Hamiltonian's corresponding term
cancels. The text following102 requires uniform integrand convergence;
convergence of local observables away from the wall is not sufficient.

For the ORIGINAL common cut a sufficient concrete test is the EC1
bound for its ACTUAL regulated connected TT state derivative, uniformly
down to distances of order epsilon from the cut, plus control of any
boundary-supported contribution in its stress/precision variation.
Equivalently evaluate the state derivative of104 including those terms
and prove it tends to the canonical answer. Uniform integrability of
the102 bulk term with its r exp(-|s|) weight is also needed. HF/NS use
the unconditioned whole-space kernel, so do not supply this estimate
for the gravitational replica's conditional/interface covariance.
No brick wall is adopted and no finite phi^2 cut interaction is added;
the original action and transmission must determine the term, including
its absence if that is the answer. The conformal mass is not permission
to replace the minimal metric stress by improved stress.

## EC4. Reflection corollary and final disposition

For a real original source leg A_c(-t)=conjugate A_c(t), hence the past
B_c is conjugate to the future B_c. The full reflected J makes int J B_c^2
real. With NG's already-fixed conventions, q_-=-q_+, k_n=0 and
k_m=-sqrt(2)q_+. ACCEPT for the full matched G5 state at first order;
not for an independently selected bank, and no force sign follows.

PROVED in this challenge: uniform small-state local canonical TT/excision
estimate, including its first state derivative and difference-quotient
error; the reflection corollary; and the explicit sufficient modular/cut
tests EC2--3. PENDING: their verification on the actual reduced state
and original gravitational replica regulator. NG5 is acceptable ONLY
as its stated canonical, ordered first-law interpretation; it cannot be
promoted to the mixed continuum entropy-shape or physical QES assertion.
No divergence, changed source, entropy fit or completed goal is claimed.

## Receipts

Requested Oct4 entropy_shape_argument path was absent. Located and read
the actual entropy_shape_protocol_20261004.md instead, SHA256
f8ef03dc7cdd6e3172ab35a109d2d99bc7c991bf8e84855079cb1594c5e0d184.
Oct4 entropy_shape_review, local bound9--10 and cut/improvement scope:
50e08cd6289bd8b1ab726956727f6ef7a16712714956859f55cf955b1dbff377.
Primary1605.08072v1 Appendix A99--109, local archived text:
3c6915d3431035165c3d07eda7c7a06af672efb565f43d10a5a7452fafd7d4e4.
NS3--6, especially exact-state NS5 and its entropy limitation:
41209fbe30ee9612e40acc90872410c79489814b089f49fb7bd232808d6a732d.
NG4--5 challenged transfer and receipts:
9df62de2e6dcf25b8a88dbeaeb66e37a7dc17e0b351d7f10cee81795d3663673.
G5/state and BKM scope:
a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114.
No agents, new literature, numerical campaign or frozen-file edits.

## Final scope correction: perturbative order of limits

EC2's C1(shape) nonzero-state remainder is sufficient for the STRONGER
claim about derivatives of unregulated nonlinear entropy. It is NOT
required for the requested renormalized O(lambda^2 G) coefficient.
At EACH original common smooth regulator, differentiate state and shape
FIRST: the relative-entropy linear-state coefficient is identically
zero, including its shape derivative. Then remove the regulator. If
the actual regulated stress/shape coefficient INCLUDING its contacts
converges to canonical q, this defines the requested perturbative
coefficient without a uniform finite-lambda C1 remainder theorem.
Accordingly EC3's original coefficient/contact convergence is the
mandatory unresolved gate on this route. EC2 describes an optional
stronger route, not an all-orders prerequisite. Read earlier statements
of a missing mixed-entropy bound with this qualification.

Direct guards UTC:12:05:17.222323,12:06:05.146983,12:07:59.174899
(39%);12:09:04.886263,12:10:18.389240 (38%). Maximum direct interval
114.027916s; no interval exceeded120s, although the45s target was missed.
Watcher3948 confirmed live and inspected; last report12:09:54.589757UTC
38%, stopped with confirmed exit130. A failed closeout patch changed
nothing; this correction preserves the intended perturbative goal.
No new derivation during closeout. File now frozen.
