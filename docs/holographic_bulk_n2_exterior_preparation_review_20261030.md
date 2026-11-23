# Actual n=2 exterior preparation: endpoint-moment review

2026-10-30. Sole owned new file; no agents. Started10:16:03UTC,51%.
Deadline10:28UTC. FINAL: actual exterior preparation H^-1 gate CLOSED.
Original forward rows, tau, cap, centers, both endpoints and fixed C0 retained.

## EP1. Exact inputs and decomposition

Let C be the entire compact critical image in the common complete H3.
The scalar input is L in H1 and eta L in H2 for a target eta equal to one
outside a compact buffer of C. No global H2 of L at the fold is assumed.
The geometric input must supply, for each actual cell, a uniform bottom
collar 0<r<b and a horizontal tail |X|>M,0<r<=R whose images avoid that
buffer, with bounded multiplicity, volume comparable to r^-3 dr dX,
and parallel-frame estimate
 |F|+r|partial_X F| <= C(|grad L|+|nabla grad L|) composed with E,
where F denotes the components of grad L in that cell's radial parallel
frame. The finite target isometries are retained, not reset to cell0.
These inputs give
 integral_(0,b)xbank r^-3(|F|+r|partial_X F|)^2 dr dX < infinity.
On b<=r<=R,|X|>M they also give F in W1,2 in original labels.
On bounded positive-r endpoint strips T4--6 instead supply W1,3/2,
including fold preimages and endpoints passing through another caustic.

## EP2. Exact moments before any cutoff

Set s=log r and C_r=int_r^R tau(u)u^(1/2)F_perp(u,X)du,
D_r=int_r^R tau(u)u^(-3/2)F_perp(u,X)du,
E_r=int_r^R tau(u)u^(-1/2)F_parallel(u,X)du.
Then the ORIGINAL two-endpoint FM row has exactly
 B_perp=sqrt(pi) f_c(X)(r^-1 C_r-r D_r),
 partial_s B_parallel=-2sqrt(pi) f_c(X) E_r.
Thus partial_s B_perp+B_perp=-2sqrt(pi)f_c r D_r;
the lower-limit terms cancel, without any derivative of tau.
The normalization is a_t=sqrt(2pi)tau(e^t)e^(t/2)f_c and
delta W_prep=-int B.C_h(T,T)ds dX=-<P,h>/2.
Consequently no endpoint, symmetric mixed slot, or extra P is suppressed.

Split each endpoint integral at b and with a smooth horizontal partition
equal to one on |X|<=M. This partitions ESTIMATES only: it never truncates
the physical scalar inverse or changes its source. All partition derivatives
are retained when differentiating the moments.

## EP3. Actual weighted moments from the stated energy inputs

Put H(X)^2=int_0^b u^-3(|F|+u|partial_X F|)^2 du. EP1 gives H in L2.
For the bottom parts of the moments, weighted Cauchy--Schwarz gives
 |C_r|+|partial_X C_r|+|D_r|+|E_r| <= C H(X),
 |partial_X D_r| <= C r^-1/2 H(X), 0<r<b.
The complementary squared integrals are respectively bounded by constants
times int_0^b u^4 du, int_0^b u^2 du, int_0^b 1 du, int_0^b u^2 du;
the exceptional derivative uses int_r^b u^-2 du <=1/r.
Only bounded tau is used here; differentiation is horizontal.

On b<=u<=R with bounded X, T4--6 and Minkowski give all corresponding
moments in W1,3/2(X), including paths through the compact caustics. On
the noncompact positive-u strip the geometric comparison and ES2 give
the same moments in W1,2(X). The finite u interval and bounded powers
u^(1/2),u^(-1/2),u^(-3/2) justify both statements. Horizontal partition
derivatives multiply the undifferentiated moments and obey the same bounds.

For the ORIGINAL f_c, both f_c and partial_X f_c lie uniformly in L3
and Linfinity over the compact center set. Thus Holder, with
1/(6/5)=1/2+1/3, makes every Gaussian-weighted L2 moment L6/5.
On bounded X, L3/2 embeds in L6/5. Product differentiation of f_c C_r
and f_c D_r keeps both terms. Therefore there is an envelope Z_c in
L6/5(dX), uniformly in c, such that
 |f_c C_r|+|partial_X(f_c C_r)|+|f_c D_r|+|f_c E_r| <= Z_c,
 |partial_X(f_c D_r)| <= C r^-1/2 Z_c,
after increasing a fixed constant for the positive-u pieces.
This is an actual endpoint-integral consequence of EP1 and T4--6, not
an assumption of Gaussian decay of the scalar field.

The original cap has its flat zero extension at the banks. Its derivatives
therefore produce no boundary delta. The radial joins at R/2,R retain
their original W2,infinity/C1 tau; no third derivative or smoothing is
used. At r=0 no zero extension or vanishing weight is imposed. The lower
limit terms in EP2 cancel before estimating them.

## EP4. Full finite-n frame expression and bottom L6/5

Write A=I-r^2 M(X)/2 on the bottom collar, with the uniform derivative
bounds of the geometric input, and W=A^-1. The actual radial parallel
frame is e_i=r W_i^j partial_Xj, T=partial_s. Its shape matrix is
S_ij=<nabla_ei T,e_j>=-delta_ij+Q_ij, Q=O(r^2),
and partial_X W=O(r^2), uniformly on the whole bank.

For compact proper metric tests the exact FM contraction, after radial
integration by parts, is
 deltaW_prep=int ds dX [B_i' h_Ti+(1/2)B_parallel' h_TT
                         +(1/2)B_i(nabla_ei h)(T,T)].
Since (nabla_ei h)(T,T)=rW_i^j partial_j(h_TT)-2S_ij h_Tj,
horizontal integration by parts gives
 deltaW_prep=int ds dX [D_j h_Tj+D_0 h_TT],
 D_j=B_j'+B_j-sum_i B_i Q_ij,
 D_0=(1/2)B_parallel'-(1/2)partial_j(r W_i^j B_i).
These are complete expressions on the regular bottom, including the
connection contribution and all finite-n O(r^2) terms. No tangential
tensor slots arise from an omitted derivative of h_TT: that derivative
already differentiates the moving T fields before the displayed identity.

Because ds dX=(r^2/det A)dV, the actual tensor determined by
deltaW_prep=-<P,h>/2 has frame P_TT=-2r^2 D_0/det A and
P_Tj=-r^2 D_j/det A (symmetric mixed slots). In particular EP2--3 give
 |D_0| <= C Z_c,
 |D_j| <= C[r Z_c+r^2(r^-1+r)Z_c] <= C r Z_c.
Here r^2 partial_X(f_c D_r)=O(r^(3/2)Z_c), and derivatives of W
give O(r^2 Z_c); none are discarded. Thus
 ||P_frame(r,.)||_(L6/5(dX)) <= C r^2 ||Z_c||_(L6/5),
and its hyperbolic L6/5 norm is finite because int_0^b r^-3/5 dr<infinity.
Bounded multiplicity transfers this label estimate to the actual pushed
tensor. The conclusion is uniform in centers and holds per actual cell.

All integrations by parts are first against compact tests in r>0. The
resulting L6/5 tensor defines the unique H^-1 extension by density of
proper compact tests. No boundary value at r=0, new normal contact, or
vanishing w(0) has been imposed to make an endpoint term disappear.

## EP5. Positive-radius infinity and the remaining regular compact part

Take chi in C_c^infinity(target), equal to one on a neighborhood of the
ENTIRE compact critical image, including all cells and support endpoints.
We estimate the EXACT distribution (1-chi)P. Partition original path labels
smoothly into bottom, positive-r horizontal infinity, and a compact remainder.
The sum is one; this is not a cutoff of the scalar source or of the endpoint
integrals defining B. Differentiating partitioned row coefficients retains
every radial and horizontal partition derivative.

For r>=b/2,|X|>M, the interval r<=u<=R is uniformly away from zero and
entirely in the geometric far strip. Minkowski/Cauchy--Schwarz and ES2
give B in L2(ds dX), with constants uniform in centers; f_c is bounded.
The map's volume comparison and bounded multiplicity push the exact
first-order row -B.C_h(T,T) to a divergence of an L2 tensor coefficient.
Geometric connections and partition derivatives contribute L2 zero-order
coefficients. Thus this ACTUAL tail is div A+A0, A,A0 in L2, hence H^-1.
No borderline bottom coefficient is placed in this L2 argument. The
stronger W1,2 bound on B could also give a full L2 tensor if the required
Jacobian/frame derivatives are used, but that strengthening is unnecessary.

The remaining label region has r bounded below and X bounded. After
multiplication by 1-chi(E), its contributing preimages stay away from
the critical locus. Properness and compactness give a finite regular
chart cover with bounded inverse Jacobians and smooth geometry. T6 gives
B in W1,3/2 on these compact FULL path-label sets. Its pushed first-order
coefficient is W1,3/2, so its complete divergence is L3/2 on a compact
target set, hence L6/5 and H^-1. All endpoint integrals still reach R;
they may sample caustics and are covered by T4--6, not by a false claim
that the whole scalar leg is H2 there.

On a bottom partition transition, r is bounded below. Its new radial
term multiplies B, which has the same compact W1,3/2 plus far L2 bounds.
Horizontal partition derivatives are handled identically. A derivative
of chi is likewise retained if a divergence is expanded. It lives on a
compact regular transition region. Consequently the exact exterior has
 (1-chi)P in L6/5 + div(L2) + L2, and therefore in proper metric H^-1,
CONDITIONAL only on the EP1 geometry/scalar inputs. These are constructed
coefficient bounds, not an arbitrary H^-1 remainder assumption.

## EP6. Scalar and geometric receipts; complete original center/cell sum

Read ES1--ES3 completely at SHA256
f44c098decb70efdf6b4ac1c0ab31325cfc0c2337207aa108447a79993902db7.
ACCEPT. The compact L6/5 plus regular L2 forcing is H^-1; the scalar
gap controls the complete H1 norm. The displayed cutoff commutator is
L2 with both derivative terms retained, and the complete elliptic domain
then gives eta L in H2. This is sufficient; no pointwise boundary
asymptotic or all-horizontal-derivative assertion is needed here.

Read EG1--EG6 at interim SHA256
66032ed14c105e0c21cf2905738a8726904cfd43c1b497219c8f33b47206a2ea.
ACCEPT the displayed proofs: bottom flattening gives actual injectivity,
not just nonzero determinant; far injectivity uses nearby equal-image
labels and a segment remaining in the enlarged far bank. Taking inverse
isometric images of the ENTIRE compact buffer avoids other cells' caustics.
The exact parallel-frame connection calculation gives the needed scaled
derivative bound, and the area formula counts all finite multiplicities.
The final immutable hash is to be recorded below when available.

These estimates apply to each original cell/endpoint term separately.
Apply them to the scalar leg with its actual full source, including the
other cells. Finite isometries preserve target Sobolev norms. The bounds
on f_c, its first derivatives, scalar norms and compact T6 estimates are
uniform in the original compact center set. The original finite-total-
variation center measure therefore integrates these sources in H^-1.
This preserves the SAME center in the two scalar factors; it does not
replace their product by independently averaged factors. Fixed C0 has
zero metric derivative, and FM's two endpoints were already included.

## EP7. Exact conclusion and exhaustion

With EG's final receipt below, EP1--6 give (1-chi)P in H^-1 for the
ACTUAL complete n=2 preparation. GT1's
global L2 stress then gives (1-chi)K in H^-1 for K=sqrt(2)S-P.
This discharges the exterior hypothesis of the previously accepted G1--G5
gluing theorem. Together with the frozen actual compact theorem it gives
the global full Euclidean pairing in those coherent source and common
full heat-regulator classes. Bare point splitting of all contacts is not
newly licensed. Proper compact exhaustion converges in the exterior norm:
L6/5 coefficients converge by dominated convergence and L2/divL2 pieces
by their coefficient norms, retaining cutoff derivative terms.

The COMPLETE K need not lie in H^-1: its compact fold remains governed
by the full indefinite-kernel cancellation. No positive auxiliary metric
Gaussian observable, old H1 source sewing domain, physical state/seam,
RT trace, replica continuation, or numerical entropy follows from this
finite Euclidean form. These remain separate gates.

## EP8. Final read receipts and disposition

Final frozen EG1--EG7 geometry SHA256:
07551518b229989f634e9da169183acbaeeabb60b85f5895e7f5eec2fc6e31ef.
Read its complete mathematical argument and final scope/operations additions.
ACCEPT at this hash. It supplies every EP1 comparison, including all-cell
caustic avoidance, scaled parallel-frame derivatives and multiplicity.
The scalar candidate is accepted at the exact ES hash in EP6. Therefore
EP7 is now an APPLICATION, not a further pending endpoint-norm condition.

Input provenance and limits of this review:
GT1--GT5 reread, SHA256
63d90a3e88ee7ae054dfd7f38c41c1bab5c991f657c04d6ca23d39ed09f4912d.
FM1 reread, SHA256
989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.
T4--T7 interface, including full compact B regularity, SHA256
66b7d8a7ec4063f07028d3e0cd8227bebb06191c326325c7b01f035b7688a95d.
The checkpoint's admitted compact theorem, hash rechecked:
dc08fe20f7b821652a852bec4f623f2d3a289614c09cdcc3af3ba5225f0cfab2.
G1--G5 previously read/accepted in GT5, hash rechecked:
c81c78fe9297d3d46a8275cc0badd4c5a3875e35fa9f7056e77fd955f36b8ee3.
No repeat derivation of the full compact theorem is claimed this batch.

Direct checks UTC:10:16:03.904627,10:17:16.775163,10:18:48.850763,
10:19:54.882774,10:20:57.900592,10:21:49.532782,10:23:34.384205,
10:25:30.878539,10:26:03.691706. Maximum interval so far116.494334s,
within120s, though longer than the requested45s target. Own watcher34731
was live and repeatedly inspected. No agents, computations, source changes
or frozen-file edits. Final guard and terminal receipt follow.
Final direct10:27:14.290411UTC:49%, decision continue. Interval from the
preceding direct check70.598705s; maximum remains116.494334s. Research
stopped10:27:14. Own watcher34731 was inspected through10:26:50.582214
and terminated with confirmed exit130 at10:27:14, before the deadline.
