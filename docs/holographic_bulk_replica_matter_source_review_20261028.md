# Moving scalar source for the assembled replica matter vertex

Independent bounded review, 2026-10-28. Only this new file owned; no agents.
Started21:24:55UTC, quota44%; own45s watcher35098 confirmed live/inspected.
Core due21:29:55; physics stop21:33. Read454 checkpoint and sources below.

## MS1. Exact fixed normalized optical density

Let p=(z,x,y), q0(p)=(theta,v,u), N(v)=csch(v),
domega=dtheta cosh(v)dvdu, and Q0=C(N(v)z)^(5/2)F(p), C=sqrt(2pi).
F=tau(z)f_c(x,y) is the ORIGINAL capped Gaussian, with each bank/center
label retained. Let chi_n=q_(a/n) o Psi_n o q0^-1 followed by subtraction
of delta_n=pi(1-1/n) from its angle. This is NC2's ACTUAL bulk map, with
angle alpha=theta_rep/n relative to the transported cut. It is not the
substitution theta_old/n. Use NC6--9's source-supported extension.

Write J_n^opt d omega=chi_n^*d omega and v_n=(chi_n)^v. Directly from
C integral F(p)phi(Psi_n(p))/sqrt(z) d3p, phi=N(v_n)^(-1/2)u, obtain
Q_n(chi_n q)=Q0(q) a_n(q)/J_n^opt(q),
a_n(q)=[N(v)/N(v_n)]^(1/2)=[sinh(v_n)/sinh(v)]^(1/2).       (MS1)
This agrees with CR1/SF1's sqrt(U/z)/Jac(Psi_n) after the optical change
of variables. No extra beta_n^-1, n or second scalar endpoint factor is
inserted. Changing theta_rep to alpha already puts its Jacobian into MS1.
Real normalized time is tau=t_rep/n; this same choice fixes the universal
scalar h and period2pi. Its geometric metric pullback is a separate slot.

For V=partial_n chi_n|1, differentiation relative to d omega gives
dot Q=-div_omega(V Q0)+(1/2)coth(v)V^v Q0,
div_omega V=partial_theta V^theta+partial_v V^v
                         +tanh(v)V^v+partial_u V^u.        (MS2)
NC4 gives V^theta=-theta-xi.partial theta, on the original unwrapped lift.
The lapse term is essential; MS2 includes angular advection and density.
V^v=O(v), so its coth(v) coefficient extends boundedly to v=0.

## MS2. Two weak source derivatives suffice

The implemented quintic radial cutoff has tau in W^(2,infinity) on z>=0,
tau,tau' continuous at R/2,R, tau(R)=tau'(R)=0. Tau'' is bounded with
jumps; no third radial derivative is used. Tau(0) is nonzero. All spaces
below are ordinary half-domain spaces, not a false zero extension at z=0.

The FULL optical product metric is dtheta^2+dv^2+cosh(v)^2du^2
=(4a^2/P)(dx^2+dy^2+dz^2), P=(a^2-x^2-y^2-z^2)^2+4a^2y^2.
On the support P>=4a^2g^2. Its derivatives and inverse conformal factors
therefore have polynomial bounds in(x,y,z), with z<=R. Differentiating
Q0=C(2a)^(-5/2)P^(5/4)tau f at most twice, and using
domega=(2a)^3 P^(-3/2)d3p, gives an upper bound by finitely many
polynomially weighted integrals of |partial_p^beta F|^2, |beta|<=2.
They are finite by the Gaussian and the actual bounded tau''.
Hence Q0 belongs to ordinary H2 on the closed optical source region,
including its angular variable, uniformly for the compact center set.
The same Gaussian/polynomial calculation bounds the two weak derivatives
pointwise, so Q0 is W2,infinity there. At the optical infinity point the
Gaussian absorbs every finite polynomial inverse-chart factor; extend by
zero. This assertion does not require tau to be C2 across its joins.

NC6--9 supply a common compact optical support/inverse neighborhood,
C2 maps with first-n C2 bounds and a positive normal ratio v_n/v with
C1 spatial/parameter bounds. The actual analytic map and fixed smooth
extension give continuous parameter dependence in these finite norms.
Thus a_n/J_n^opt and its n derivative are bounded C1 multipliers, and
composition with chi_n^-1 is bounded on ordinary H1. Its n derivative
is a bounded operator H2 -> H1: use the differentiated composition
formula, requiring at most two source derivatives and two map derivatives.
Approximate Q0 in half-domain H2 and use the uniform generator bound;
for smooth approximants the chain rule is classical. This proves
n -> Q_n is a strong C1 curve in ordinary H1(theta,v,u).       (MS3)
It proves continuity of the first derivative, not a second derivative or
a strong C1 curve in H2. Bounded piecewise tau'' suffices by Sobolev density.

There is no moving-bottom delta: chi_n preserves v=0, and V^v=O(v).
There is no join delta at R/2 or R because tau,tau' match. The original
bank filters vanish flatly at their lateral support edges.
The half-domain H1 -> odd Dirichlet H_D^s bound of CS1 applies for
each0<s<1/2. Integrating over the fixed angular interval yields
n -> Q_n in C1(L2_alpha H_D^s), with derivative MS2.          (MS4)
The nonzero boundary trace forbids an upgrade to s>=1/2 in general.
All estimates hold for center differences and finite-variation center
integration with the same original paired labels; no cross-center square
replaces the same-center contraction.

## MS3. Seam, ordering and what is actually differentiated

The compact source image has a common positive distance from alpha=0,2pi
for sufficiently small |n-1|. NC9 sends its infinity point to alpha=pi/n,
which stays inside this interval. The old Poincare exterior y=0 crossing
at alpha near pi is NOT a seam crossing. Original ket/bra labels remain
attached even when their transported supports cross an old half-angle
division; do not truncate them again at alpha=pi.

In the fixed alpha reference, the two ordered angular triangles are fixed.
Keep the universal kernel on each triangle and move Q_n, including BOTH
scalar endpoints. For a bounded assembled bilinear form B_H this gives
d_n B_H(Q_n,Q_n)|1=B_H(dot Q,Q0)+B_H(Q0,dot Q).              (MS5)
This statement need not identify the two terms or discard either Wick
assignment. It does not differentiate a sharp ordering indicator at fixed
original labels, nor integrate MS2 by parts through an ordering boundary.
Those alternative operations require the original diagonal/contact terms.
Fixed C0 has zero derivative; its original normal-contact prescription
is not removed by MS1--5.

## MS4. Bounded assembled bilinear extension, not an angular-kernel derivative

Put X_s=L2_alpha H_D^s with fixed common compact source support and angular
margin. Polarize CS5--6 before applying the angular Cauchy--Schwarz bound.
For independently supplied source rows A,B it gives
|B_H,compact(A,B)|<=C M_(1/s)(H)||A||_Xs||B||_Xs.
The finite-fold circle bounds FD17/FF13 give the analogous tail bound
with L2 source norms, hence with X_s. Both retain the two ordered triangles,
same source-center label, both Wick assignments and full minimal stress.
Thus the SAME assembled form extends continuously and bilinearly with
|B_H(A,B)|<=C [M_(1/s)(H)+N_tail(H)]||A||_Xs||B||_Xs.       (MS6)
The partition is fixed outside a slightly enlarged common source compact.
One must not replace this assembled form by an absolute bare-trunk limit.

Identification uses the old common Fourier/spectral regulator first.
The compact proof keeps one covariance1/(2h) on EACH leg and at most one
Bose factor, with its low band controlled by the O(p^2) odd local kernel.
The finite-tail contour identity is identified with the actual-source cut
limit using the HP/FF first-jet boundary-value proof. Q_n is C1 at each n,
with uniformly bounded first derivatives; its difference quotients are
also C1 with uniform W1,infinity bounds, by Q0 in W2,infinity and NC's
parameter bounds. Their limit dot Q need only be H1/W1,infinity. MS6
defines that limit uniquely by these original regulated forms; it does
not postulate a new product of pointwise on-cut distributions for dot Q.

MS3--4 and MS6 prove that n -> B_.(Q_n,Q_n) is strongly C1 in the dual
of M_(1/s)+N_tail, with derivative MS5. The bilinear difference-quotient
identity bounds its remainder by o(1) times the metric norm. Center
integration is justified by uniform constants and finite total variation.
This closes the MOVING-c source factor for this assembled Gaussian
matter vertex in the declared fixed normalized reference.

No derivative of W_alpha, B_d(h), C_d(h) or an ordering step is required
in this Eulerian calculation. Directly differentiating a one-sided
thermal factor instead would produce h B_d at d=0, which is not bounded
on the available H_D^s source class; the old bounds do NOT justify that
alternative step. If angles are pulled back to original labels and then
integrated by parts, keep the jump/contact terms of BOTH ordered pieces
at alpha_A=alpha_B, including the original continuous divided difference
and covariance/normal contacts. Cancellation must follow from the common
regulated identity, not an assumed pointwise thermal-kernel derivative.
Seam terms are absent here because of the actual common angular gap.

This is a source-slot result with the fixed h, normalized-time kernel and
reference metric word. It does not add a second period variation, alter
the metric slot, establish the physical constrained cut, or combine the
minimal-action vertex with endpoint/state/EH/GHY/RT/surface entries.

## MS5. Targeted OA1 receipt

Read OA1 at e52f93bb8fc0e927e3f5037080fc58affd8856787314d7b37d060996a77e26af.
ACCEPT its fixed-c implication from the admitted454 finite-data strong
secants, conditional on that completed input topology and same reflecting
realization. Choose1/2-sigma/3<s<1/2, q=1/s. CS8--9 send the weak
H^sigma error continuously into Mq; the explicit good pieces' uniform
frame bound controls Mq by integration against exp(-|t|). The retained
integer/scalar/remainder estimates separately give TD8's N_tail and
EM7--8's N_EP for differences. Thus their sum is a continuous cap norm;
fixed-source CS6 plus the matched tail functional gives F_c[dot H_b].
No inference of Mq or N_EP from an abstract tail norm is made.
This receipt does not audit OA2--3 or their normalized ordered attachment.

## MS6. Input hashes, scope and reproducibility

Normalized chart NC1--9:
4a4d3c335414dc215432436da3c6c2e083fbc6ba3837b8f4a062699b728bc76a.
Compact Sobolev argument CS1--6/equations throughCS9:
3a9f2d4b01b265d32da8314d0c98db51db7a66ef3daaadc66d910e8d9ef38637.
Finite scalar source-family SF1--6:
0832142164ab2d654e1cf82254ea7796dea5d114c765c9b11336e7c95acd1003.
Conserved source CR1 and chart dictionary:
dacfa4387dc3b9f75bd32419abbea872d421cfa52c019d133c1dc8b6358296c9.
Actual tau weak-derivative proof MD1:
bd60263ec05888cf90fea54266c77de420159ff82e194ea3db5107766bb8b810.
Optical source OS1--7:
22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df.
Compact action, divided difference and normalization:
4ac1fe76fc97d8f68ae0ddb0f632466ab6f5dbeb612416335a2de8662bea7baf.
Finite-fold full action/circle and actual coincident-cut identification:
ec015d24dae934bb832a77f6a96b85fa30faf6cbc2e27b77af573237172a8230.
Targeted supporting reads: compact-domain IR16--17, causal-domain CA11--13,
finite-domain FD17--20 and horizon-domain HP1--2/first-jet boundary scope.
These read scopes do not claim a fresh audit of the physical cut or all
old action identities. No numerical campaign or parent controls rerun.

The conclusion is C1 in a fixed normalized optical SOURCE space and the
dual metric norm for the SAME assembled Gaussian matter vertex. The
geometric source/normalizable covariance identification is the inherited
finite-family assumption of SF1; no new global scalar sewing is invented.
Retain original angle lifts, labels, two Wick assignments, minimal stress,
1/(2h) on each scalar leg, one Bose factor, C0 and normal contacts.
No standalone differentiated thermal boundary value or bare-trunk limit,
full physical E/L coefficient, entropy value or novel physical result is
asserted. The moving-b cap and physical constrained-cut gap were not
re-solved by this source review.

## MS7. Three-slot composition with the cap derivative

ACCEPT the proposed composition in the SAME fixed normalized reference,
under OA1's admitted cap secants, SF1's scalar identification and the
unaltered ordered assembled kernel. With the ORIGINAL fixed measure dJ(c),
A_min(n)=integral dJ(c) B_(H_b,n)(Q_c,n,Q_c,n) has derivative
integral dJ(c) [B_(dot H_b)(Q_c,Q_c)
 +B_(H_b)(dot Q_c,Q_c)+B_(H_b)(Q_c,dot Q_c)].              (MS7)
MS6 is a bounded trilinear estimate in metric/source/source slots.
Strong secants in these three fixed spaces, uniform in c as above, prove
MS7 by expanding their product and bounding every remainder. It is not
a derivative of an unregulated imaginary-time product. No new center
label, extra n factor, beta_n normalization or source contraction is added.

One may then add checkpoint454's separately identified TWO-TERM direct-row
derivative, once, with its own inherited word/branch tags. This is the
derivative of the sum of those specified minimal-action and direct-row
components; it does not identify their separate contour attachments or
replace a tagged kernel by Euclidean reciprocity. No extra preparation P
is appended: the completed b cap and the direct c row retain their own
already assigned occurrences. Normal/reference contacts remain in their
original entries. Full state/action/constrained sewing and selected
physical E/L equality are outside this composed conclusion.

Final receipt: core saved21:28:05, within five minutes. Physics stopped
21:31:57UTC, before21:33; direct guard42%. Own watcher35098 inspected and
stopped (exit130), latest sample21:31:50 also42%. All direct-guard intervals
in this batch were below120seconds (largest approximately95seconds).
OA input hash rechecked unchanged. No agents or calculation sessions remain;
only this new review file was edited, apart from quota tools' meter state.
