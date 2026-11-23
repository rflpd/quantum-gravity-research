# Bottom preparation cancellation: exact leading-frame diagnostic

2026-10-30. Parent supplement for the actual exterior-source review.
This diagnoses a required cancellation; it is NOT by itself an n=2 tail
theorem. The original nonzero w(0), both scalar endpoints and C0 remain.

In an orthonormal asymptotic FG frame, T=e_r=r partial_r and e_i=r partial_i.
To leading boundary order, nabla_(e_i)T=-e_i and nabla_T e_i=0. For frame
components of a compact test metric, the full connection variation is

 C_i(T,T)=r partial_r h_ri-h_ri-(r/2)partial_i h_rr,
 C_r(T,T)=(r/2)partial_r h_rr.

The retarded Jacobi formula has B_i=b_i(X)/r plus lower terms and
B_r=c(X)log r+d(X) plus lower terms, if its original endpoint moments
converge. These powers follow from sinh(t-s) and(t-s) respectively;
they are not the result of an inverse congruence calculation.

The transverse leading term in the original ds dX measure is

 integral dr dX [b_i/r partial_r h_ri-b_i/r^2 h_ri
                                  -b_i/(2r) partial_i h_rr].

For compact radial tests the first two terms cancel EXACTLY by integration
by parts. The remaining horizontal integration by parts produces
(div_X b)/(2r) h_rr in flat dr dX measure. Multiplication by the inverse
hyperbolic volume factor r^3 gives a frame source of order r^2 div_X b.
Likewise the longitudinal logarithm gives a frame source of order r^2 c.
The overall P sign and factor remain those of FM1, not fixed by this
integrability diagnostic. Artificial boundary values of the test were not
used, and the preparation term was not discarded.

This explains why the naive pushed first-derivative coefficient of order r
is insufficient: its L2 radial norm behaves as integral dr/r, even though
the complete tensor can have better behavior. The cancellation requires
both terms in C_i, including the connection term -h_ri.

If c and div b lie in plane L^(6/5), the displayed r^2 term is in bulk
L^(6/5), since integral_0^delta r^(12/5-3)dr is finite. That suffices
for H^-1 by the complete-H3 H1->L6 inequality. No global H2 assertion
is needed merely for the Euclidean exterior pairing.

Remaining actual-source obligations: convergence and tangential norms of
the endpoint moments, finite-n FG O(r^2) geometric corrections, lower
Jacobi-integral remainders, propagated scalar stress, horizontal tails,
and all finite isometric cell copies. Compact support of the SOURCE in
radial labels does not make the scalar potential compact. The independently
assigned tail review must establish these before using this diagnostic.

Input: actual affine source/metric row FM1--FM5, SHA256
989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.
No new numerical calculation or altered source profile.
