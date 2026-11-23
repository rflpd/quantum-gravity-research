# Normal-frequency cancellation for the action momentum

2026-10-30. Parent candidate NF1--5. This is an exact finite-spatial-matrix
diagnostic and a separate local source-response trace statement. It is not a
proof of the continuum face covariance, the physical cut or replica sewing.
Retain CM1--9's action-selected row, contact and SP1--4's bilinear convention.

## NF1. The row and Hessian must come from the same action

At a finite spatial regulator with static real coefficients let

 I=1/2 int dt [qdot^T A qdot+2 qdot^T T q+q^T V q],
 A=A^T invertible, V=V^T, B=T^T-T,
 H(xi)=xi^2 A+i xi B+V, S(xi)=i xi A+T, D(xi)=H(xi)^-1.

The Fourier convention is inverse f(t)=int exp(i xi t) fhat(xi) dxi/(2pi).
The formal differential transpose of S has symbol -i xi A+T^T; it is
not S(xi)^T. Assume H has no real-frequency zero and use the same action
and integration cycle as CM. Indefinite A does not itself ensure this.
No positive metric probability measure is inferred.

For the actual compact-interior CM row S=A partial_tau+A Omega+C,
T=A Omega+C and C is formally spatially symmetric. Omega is the tensor
frame connection. Thus C does not change T^T-T or the bulk Hessian.
At a finite spatial regulator these are the induced matrix transposes;
no new wall or independent seam condition is imposed by this diagnostic.

## NF2. Cancellation through the first subleading frequency

Writing Z=A^-1, the fixed-matrix large-|xi| expansion is

 D=xi^-2 Z-i xi^-3 Z B Z
                   -xi^-4 (Z V Z+Z B Z B Z)+O(|xi|^-5).

The action-momentum covariance is

 G_pp=A-S D S^t,
 G_pq=i S D, G_qp=i D S^t, G_qq=D.

Its constant term cancels against A. The coefficient of xi^-1 in
S D S^t is i(T^T-T-B), hence also vanishes. The next term gives

 G_pp=xi^-2 (V-T^T A^-1 T)+O(|xi|^-3),             (NF2)
 G_pq=-I/xi+O(|xi|^-2), G_qp=I/xi+O(|xi|^-2).

The exact completion H=S^t A^-1 S+(V-T^T A^-1 T) supplies a second
check on these placements. The trace sector's sign has not been changed.

## NF3. Fixed-spatial-regulator time limits

With the stated nonsingularity, G_qq and G_pp are integrable functions
of real xi, so their time kernels are continuous, including at t=0.
For mixed blocks subtract the smooth model +/-xi/(1+xi^2) times I;
the remainder is integrable. Its Fourier transform is continuous, while
the subtracted model supplies the one-sided jumps

 G_pq(0+)-G_pq(0-)=-i I,
 G_qp(0+)-G_qp(0-)=+i I.                           (NF3)

Thus a common two-sided mollifier is not interchangeable with a specified
ordered side limit for the mixed blocks. Restoring spatial indices gives
the regulated identity, not an additional independently chosen surface term.
Removing A from G_pp leaves a constant -A and an uncancelled -A delta(t).
Against coincident normalized time mollifiers this term scales as 1/epsilon.
Using a Hessian with B different from T^T-T leaves an erroneous 1/xi
momentum-momentum term, producing an extra jump rather than this continuity.

All constants here can depend on the spatial regulator. These finite-matrix
bounds do not justify exchanging its limit with epsilon ->0. In particular
SP's unrelated global finite projections need not obey an exact local action
Hessian at each rank. Do not transplant NF3 to them without an identification.

## NF4. One source response has a stronger, separate domain bound

The accepted complete-H3 inverse maps invariant L2 sources to H2 tensor
fields. For a fixed smooth face patch with compact closure strictly inside
the Poincare chart, q=z^2 h and the local CM coefficients are smooth/bounded.
Thus for an admitted fixed source K, h=D_H K/2 has local H2 regularity,
gamma q lies in H^(3/2) on the face, and gamma(i S q) in H^(1/2).
Trace continuity follows from the ordinary local Sobolev trace estimate.
For K_j ->K in invariant L2, these compact-face response traces converge
in the stated norms. This concerns the limiting inverse's source response;
SP's D_m K ->D_H K in L2 alone does not prove convergence of its traces.

This statement does not take two covariance arguments to the same face:
a face delta source is outside invariant L2. It also does not cover RT
endpoints, noncompact faces, nonlinear geometry or an unproved replica
source derivative domain. The source-to-face map and covariance-to-face
limit are different obligations, not substitutes for each other.

## NF5. Required next evidence

The finite diagnostic identifies exactly which normal-frequency terms must
cancel in the full smooth-face proof. A continuum argument needs local
joint normal/tangential symbol bounds or an equivalent transmission theorem,
with the actual domains, contact, density and ordered limits retained.
Physical constraint/ghost/edge matching and the source-selected replica
state remain separate requirements. No full entropy or new physics result.
