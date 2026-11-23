# Actual n=2 exterior metric source: independent review

2026-10-30. Sole owned file; no agents. Started09:56:38UTC,52%.
Deadline10:10UTC. FINAL PARTIAL: global stress proved; preparation conditional.
All statements concern the full Euclidean source, not physical cut traces.

## GT1. Retained forward source and scalar stress

Keep the original tau=-w', Gaussian/cap, centers, both endpoints and C0.
For one normalized cell the flat scalar density is
nu=E_*[sqrt(2pi)tau(r)f_c(X)sqrt(U/r) dr dX].
The physical forcing is mu=U^(5/2)nu relative to hyperbolic volume.
CF4 supplies Gaussian horizontal tails, bounded target height, regular
bottom coordinates, and compact ordinary-fold singularities. Remove a
compact target cutoff equal to one around ALL critical images. The regular
forcing is L2(H3): near U=0 its squared volume density is O(U^2)dU,
and Gaussian plane tails are integrable. Each other cell is handled by its
actual isometry; a finite sum preserves this invariant L2 statement.

The proper scalar operator P_phi=-Delta-3/4 has positive gap and maps L2
to H2. Thus its regular-source potential has gradient in L2 intersect L6.
The compact fold potential has bounded gradient on compact sets by T2--4;
outside a fixed compact set its Green formula and derivatives are bounded
by C exp(-3d/2), since its compact forcing is L1. Hence its gradient and
itself are in L4 globally. The regular potential is also in L4, as is its
gradient, by H2 and interpolation. Therefore the ACTUAL entire scalar
stress S(L,L) is L2(H3), including cross terms between finite cells.
This proof uses neither an inverse normal chart at the fold nor n=1 H2
regularity of the complete preparation tensor.

## GT2. Exact bottom cancellation in the preparation row

Put s=log r, T=partial_s E, and use a radial parallel orthonormal frame.
The exact two-endpoint Jacobi coefficient is
B(s,X)=sqrt(2) integral_s^logR a_t G(t,s)^* grad L(E_t)dt,
a_t=sqrt(2pi)e^(t/2)tau(e^t)f_c(X),
G=(t-s)Pi_parallel+sinh(t-s)Pi_perp (parallel transport understood).
The row is deltaW_prep=-integral B.C_h(T,T) ds dX=-<P,h>/2.
For compact proper h, radial integration by parts gives its integrand
B_perp' h_Tperp +(1/2)B_parallel' h_TT
 +(1/2) B_perp^i (nabla_ei h)(T,T).
There are no incoming endpoint terms for such h; G(s,s)=0 at the upper
endpoint. This retains w(0), rather than imposing a fictitious zero trace.

On a fixed sufficiently small original-r collar the exact n=2 FG metric
is r^-2[dr^2+(I-r^2 M(X)/2)^2 dX^2], with M and its needed derivatives
bounded on the original gapped banks. Its shape operator obeys
nabla_ei T=-e_i+O(r^2), e_i=r[delta_i^j+O(r^2)]partial_Xj.
Therefore (nabla_ei h)(T,T)=e_i(h_TT)+2h_Ti+O(r^2)|h|.
The transverse undifferentiated coefficient is B_perp'+B_perp.
For B_perp=r^-1 C(X)-r D(X)+E(r,X), its r^-1 term cancels EXACTLY.
The surviving horizontal term is integrated by parts in ORIGINAL labels:
(1/2)r B_perp^i[delta_i^j+O(r^2)]partial_Xj h_TT.
Its coefficient is thus -(1/2)partial_Xj[r B_perp^i(...)] before
converting ds dX to dV. That conversion contributes r^2 times a smooth
bounded determinant inverse. The leading tensor coefficient is O(r^2)
times the weak horizontal derivative of C, not a borderline r nabla h.

Merely bounding B=O(r^-1) and retaining every derivative on h fails:
the resulting first-order coefficient has logarithmically divergent L2
norm. GT2 is the necessary geometric cancellation, not a source cutoff.

## GT3. Precise sufficient endpoint-moment estimate

If the actual moments C,D and B_parallel' and the displayed remainder
after the cancellation have plane L^(6/5) bounds giving
||P_frame(r,.)||_(L^(6/5)(dX)) <= C r^2(1+|log r|)^m,
then the bottom P is L^(6/5)(H3): the remaining radial integral is
integral_0^rb r^(-3/5)(1+|log r|)^(6m/5)dr < infinity.
This embeds in proper metric H^-1. T6 supplies W1,3/2 control of the
positive-r compact portions of these endpoint moments. The bottom and
infinity portions still require the actual scalar/kernel estimates;
generic H1 scalar energy alone does not imply this moment bound.

## GT4. A more economical sufficient moment lemma (application not closed)

The following weighted energy argument was derived before the deadline;
its hypotheses still require a complete global cell-by-cell audit.
Write F(u,X)=grad L(E(u,X)) in the radial parallel frame. Suppose on a
uniform bottom collar the actual pullback obeys
G>=|F|+u|partial_X F| and
H(X)^2=integral_0^rb u^-3 G(u,X)^2 du, H in L2(dX).
Ignore fixed harmless constants and include f and its derivatives by
product rule. The exact transverse moments are
C_r=integral_r^R tau(u)u^(1/2)F_perp(u)du,
D_r=integral_r^R tau(u)u^(-3/2)F_perp(u)du,
B_perp=r^-1 C_r-r D_r.
Lower-limit terms cancel in the exact identity B_perp'+B_perp=-2rD_r.
The longitudinal derivative is a constant times
integral_r^R tau(u)u^(-1/2)F_parallel(u)du.

For the u<=rb portions, Cauchy--Schwarz with weight u^-3 proves
|C_r|+|partial_X C_r|+|D_r|+|B_parallel'| <= C H(X),
|partial_X D_r| <= C r^-1/2 H(X).
For example the last squared complementary integral is
integral_r^rb u^-2 du <=1/r; the other three relevant complementary
integrals are integral u^4 du, integral u^2 du, and integral 1 du.
Consequently the coefficients after GT2 are controlled by
r^2 partial_X C_r, r^4 partial_X D_r, r^3 D_r, r^2 B_parallel',
plus the smooth O(r^2) shape/frame corrections. All have at least the
integrable r^2 order after multiplying by f and its derivatives.
Gaussian Holder converts fH and (partial_X f)H from L2 to L6/5 in X.
T6 controls the remaining positive-u compact moment pieces in W1,3/2.

This avoids needing a pointwise normalizable boundary expansion. To APPLY
it one must prove the displayed pullback energy uniformly on the entire
bottom bank, including horizontal infinity and every actual cell frame,
and bound the noncompact positive-u endpoint pieces and the differentiated
frame coefficients in the same norms. Exterior target H2 regularity is a
promising input, but a proper map/volume/frame comparison is still needed.
Those global comparisons were not completed/read-checked by10:10. Thus
GT4 is a proved sufficient analytic lemma, NOT acceptance of actual
(1-chi)P in H^-1. The earlier commentary saying the bottom estimate
"closes" was too broad as an application claim and is superseded here.

## GT5. Conditional gluing receipt and exact remaining scope

Read G1--G5 completely at SHA256
c81c78fe9297d3d46a8275cc0badd4c5a3875e35fa9f7056e77fd955f36b8ee3.
ACCEPT its conditional decomposition: the second cutoff separates the
singular A from the exterior R; compact B is H^-1. The global L2 bound
on DA, off-source elliptic regularity, and the compact commutator give
eta DA in H2. This legitimately pairs it with R in H^-1. The heat
off-diagonal argument applies to the complete Laplace-type inverse and
the same full regulator. This receipt DOES NOT discharge G1 hypothesis2.
No weighted physical trace theorem or physical cut follows.

Read the parent's complete bottom diagnostic at SHA256
742e565367a27d3565a5e53823ef67fd0b68566d7ab6ccdea3866c8e6d716b6e.
ACCEPT its leading connection cancellation and its explicit conditional
scope; GT2 agrees with it and GT4 sharpens a sufficient moment estimate.

Inputs/read scope: CF1--6, T1--T7, FM affine-row sections, harmonic
complete inverse/domain sections, n=1 D1--D4 only as comparison:
CF:8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
T:66b7d8a7ec4063f07028d3e0cd8227bebb06191c326325c7b01f035b7688a95d.
FM:989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.
H:0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39.
D:8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377.
No sign integration, source change, extra P, C0 variation, or agent.

Physics stopped10:10:00UTC; subsequent work only records/stops this batch.
Final direct guard10:10:00.345115:51%. Direct interval from10:07:07.994392
was172.351s, violating120s. A context-recovery interval before10:02:52
also lacks a verified compliant direct cadence. The live45s watcher does
not cure these lapses. This receipt does not claim cadence compliance.
Watcher33347 inspected through10:11:15.541041 (51%) and stopped with
confirmed exit130 at10:11:18. Closeout after deadline was documentation
and monitor shutdown only; the actual exterior preparation remains OPEN.
Requested final closeout guard10:11:41.541883UTC:51%, decision continue.
Own watcher terminal exit130 was confirmed before the interruption;
an unrelated remaining watcher was not stopped or claimed as this session.
