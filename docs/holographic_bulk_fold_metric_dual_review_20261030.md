# Metric source dual at the actual normal-geodesic fold

Independent review,2026-10-30. Only this new file owned; no agents.
Started08:27:35UTC at60%; watcher2514 live. Deadline08:39UTC.
Partial derivation; no actual-source no-go inferred from dot mu alone.

## FM1. Forward linearized geodesic row, with affine parameter

Set t=log r and gamma_X(t)=E(r,X), T=dot gamma, |T|=1. For compact
smooth metric h, its boundary anchor is unaffected. The forward variation
b_h=delta gamma solves the inhomogeneous Jacobi initial-value equation
D_t^2 b_h+R(b_h,T)T=-C_h(T,T),
C_h^a_bc=(1/2)g^ad(nabla_b h_cd+nabla_c h_bd-nabla_d h_bc),
with b_h,D_t b_h zero before the path reaches the support of h.
The original unit-speed normalization gives
2<T,D_t b_h>+h(T,T)=0. No inverse congruence or inverse Jacobi matrix
is used, so this row stays meaningful at focal points.

On H3, in a parallel frame along each path, the retarded Jacobi Green
matrix is G(t,s)=(t-s)Pi_parallel+sinh(t-s)Pi_perp for t>=s.
Thus b_h(t)=-integral_-infty^t G(t,s)C_h(T,T)(gamma(s))ds.
The parallel row equivalently gives b_parallel=-(1/2)integral h(T,T)ds.

Write a_t(X)=sqrt(2pi) tau(e^t)e^(t/2)f_c(X); this is the original
source density after dr=r dt, not a new radial weight. With L=G_scalar mu,
the TWO scalar endpoint rows of Q=(O^2-C0)/sqrt(2) give
delta W_prep[h]=sqrt(2) integral dt dX a_t <grad L(gamma(t)),b_h(t)>.
Define the endpoint-integrated adjoint coefficient
B(s,X)=sqrt(2) integral_s^logR a_t G(t,s)^* grad L(gamma(t))dt.
Then exactly, on smooth tests where the original integrals converge,
delta W_prep[h]=-integral ds dX <B(s,X),C_h(T,T)(gamma(s))>. (FM1)
The original convention is delta W_prep=-(1/2)<P,h>. Fixed C0 has
zero derivative. Each path placement, both endpoints and the mixed-index
tensor contraction are retained. There is no second P to add.

## FM2. Which fold coefficient would obstruct the H1 dual

At a fold, range(DE) is a plane containing T; let N be its unit normal.
The covariant principal part is
<B,C_h(T,T)>=B^a T^b T^c nabla_b h_ca-(1/2)B^a T^b T^c nabla_a h_bc.
For tests polarized as h=H T^flat tensor T^flat in a smooth local frame,
the potentially singular normal-derivative coefficient is
-(1/2)B_N partial_N H, because <N,T>=0 at the fold. Tangential derivative
terms and connection terms must still be kept, but cannot be relabelled
as that normal principal coefficient without calculation.

The two fold preimages approach the SAME label. Their smooth coefficient
limits add with positive coarea weights, not with signed determinants.
If B_N is continuous and nonzero there, its pushforward coefficient has
a nonzero v_+^-1/2 leading term multiplying partial_N H. This is the
specific candidate obstruction. B_N is not the original scalar density;
radial accumulation and grad L enter its value through FM1.

## FM3. Exact reduction of the normal coefficient to actual scalar moments

At a critical label (s0,X0), take the horizontal null vector
V=(a^2-x^2+y^2)partial_x-2xy partial_y from the frozen CF fold proof.
Hold this label vector fixed along its normal geodesic and let J_V(t)
be its target Jacobi field. J_V(s0)=0. Orthogonality to T and the
Wronskian symmetry of a boundary-normal congruence imply J'_V(s0) is
orthogonal to the OTHER horizontal Jacobi field as well. Therefore
J'_V(s0)=kappa_V N, kappa_V!=0, and constant curvature gives exactly
J_V(t)=kappa_V sinh(t-s0) PT_(s0->t)N.

Substituting this identity in FM1 yields the exact actual coefficient
B_N(s0,X0)=(sqrt(2)/kappa_V) integral_s0^logR
                a_t(X0) V[L_c(E(t,X))]|_(X=X0) dt.       (FM2)
The derivative acts on the scalar leg, not on the original f_c factor;
s0 is held fixed in this expression. In particular the retarded factor
vanishes at t=s0, but the remaining endpoint interval s0<t<logR
does NOT vanish. This is the precise radial-accumulation test.

After the original center integration, write
H_J(X,X')=integral dc J(c) f_c(X)f_c(X'), with the declared reflected
banks included, and beta(t)=sqrt(2pi)e^(t/2)tau(e^t). Then (FM2) is
(sqrt(2)/kappa_V) integral_(t>s0)dt integral dt' dX'
 beta(t)beta(t') H_J(X0,X')
 V_X G(E(t,X),E(t',X'))|_(X=X0).                       (FM3)
This formula retains both same-center scalar endpoints and the original
center measure. It is not an independently chosen test source. Positivity
of H_J does not fix the sign of the differentiated Green function.
Neither its vanishing nor its nonvanishing has been established here.

For a proper gauge test h=Lie_w g, compact w and fixed boundary data,
the exact forward solution is b_h=-w(E). The full normalized observable
is invariant under the joint metric/scalar change; the minimal covariance
variation cancels the corresponding preparation variation. Thus gauge
tests by themselves cannot witness failure of the COMPLETE source dual.
This is consistent with FM1 and its sign, rather than permission to omit P.

## FM4. A genuine conditional H1 test, and why scalar stress cannot cancel it

The frozen fold density gives a uniform local mass bound
|mu|(B(Y,r))<=C r^(5/2). The Green-gradient kernel has order d^-2.
On compact target sets this bound persists for finitely many smooth fold
branches, including their intersections, by summing the positive bounds.
Splitting near/far balls bounds its gradient difference by C|dY|^(1/2);
thus grad L is locally Holder1/2 there, up to smooth remote terms.
This also makes the endpoint-integrated B Holder with a
positive exponent on compact label neighborhoods. Its pushed normal
coefficient is therefore A(y)v_+^-1/2 plus an L2 remainder. All actual
branches, banks and centers contributing the SAME critical image must
be included in A before claiming it is nonzero.

IF the resulting normal coefficient tensor has nonzero contraction with
a smooth polarization q on a tangential patch, choose a smooth tangential
cutoff there and a normal profile H_e with
H'_e(v)=v^-1/2/sqrt(log(1/e)) for2e<v<delta,
smoothly cut off below e and above2delta, with a compact primitive.
Subtracting a smooth O(1/sqrt(log(1/e))) bump makes that primitive compact.
Then h_e=q chi(y)H_e(v) are smooth compact proper metric tests,
||h_e||_H1=O(1), ||h_e||_infinity=O(1/sqrt(log(1/e))).
The nonzero leading normal coefficient pairs as c sqrt(log(1/e)),
c!=0. The L2 derivative remainder is bounded; the tangent-derivative
and zeroth-order terms tend to zero using their local L1 coefficients.
Thus a verified nonzero summed coefficient gives an actual H1-unbounded
sequence, not merely the statement dot mu is outside H^-1. This remains
CONDITIONAL because FM3's actual summed coefficient is not evaluated.
Use smooth tubular target coordinates and a smooth adapted polarization:
curvature, frame and coarea factors multiply the same leading normal
tensor smoothly. Their deviations enter the stated lower-order terms.
For overlapping distinct fold surfaces the displayed test requires an
isolated contributing patch or an analysis of their combined leading
tensor; it does not silently discard another critical-image contribution.

The minimal scalar stress is locally harmless for THIS dual question:
mu in L^(3/2) gives L in W^(2,3/2), grad L in L3, and hence S(L,L)
in L^(3/2) on compact interior patches. It acts continuously on H1,
indeed its pairing with these uniformly small h_e tends to zero.
It cannot cancel a nonzero sqrt(log(1/e)) preparation-row divergence.
This is a local claim; no new global tail estimate is inferred.

Even such H1 failure would NOT prove divergence of the bilinear full
graviton self-pairing. The harmonic inverse has principal tensor factor
I-g tr, and for unit T, (T T):(I-g tr):(T T)=1-1=0.
An isolated rank-one leading conormal term can cancel between trace and
tensor sectors in that indefinite pairing. For another unit direction W
the corresponding factor is (T.W)^2-1, so overlapping distinct caustic
directions require separate analysis. No physical covariance or edge
conclusion is derived from either the positive H1 dual or this symbol test.

## FM5. Parent receipt and exact disposition

Read all JF1--3 at SHA256
5f5cc74c20b8fc3ed2cd9a2a3d756ca412c6397c2b5a093e10816c633121fdfc.
ACCEPT its signs, affine density, retarded parallel/sinh propagator and
factor2 for I. Its B equals this review's B/sqrt(2); dividing delta I by
sqrt(2) gives FM1. Its Q=B^a T^b T^c-2T^a B^(b T^c) and normal slot
(N.B)T^b T^c are exact. The qualification that grad[h(T,T)] differentiates
the h slot only is necessary and correctly stated. No inverse Jacobi
matrix, dropped endpoint row or delta C0 is present.

The actual center-integrated coefficient FM3 remains UNPROVED nonzero
and UNPROVED zero. Therefore this review establishes neither a continuous
complete K dual on proper H1 nor an actual-source counterexample. It
does isolate the exact coefficient and a realizable high-frequency test
that would decide a negative result once that coefficient is controlled.
Original n=1 weighted-H2 source bounds cannot be applied through this
fold without a new argument. No source profile or cut prescription changed.

Read the full trace-cancellation supplement at SHA256
6f5d052b05329e2fd6e052765114235f42cf59a0ed790bdf11ff68c2bb8697ac.
ACCEPT its rank-one principal-symbol cancellation and distinct-direction
cross factor, with its explicit absence of a full-kernel convergence claim.
No parent finite controls were rerun. Next substantive test is evaluation
or rigorous control of the actual n=2 center-integrated coefficient FM3,
including its critical-image branch sum, not another generic norm model.

Targeted input receipts: original normal definition/row
89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a;
prepared-domain D1--8
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377;
harmonic inverse scope/previous principal factor
0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39;
frozen forward fold review CF1--6
8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
No fresh full resolvent or actual prepared-domain audit is claimed.

Operational qualification: the direct interval08:29:18--08:31:22 was
124.128s, exceeding120s; the live45s monitor does not cure this lapse.
Physics stopped08:38:42UTC with final direct quota59%. Watcher2514 was
inspected through08:38:20 and stopped with confirmed exit130. No agents,
other-file edits, numerical source campaign or remaining calculation.
