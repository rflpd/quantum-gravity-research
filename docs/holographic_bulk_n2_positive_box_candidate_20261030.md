# Original-source positive-box contribution

2026-10-30. Candidate for independent formula/implementation challenge.
This bounds one ORIGINAL integration subregion; it does not alter the
source or omit the complementary region from the full coefficient.

Use hyperboloid signature(-,+,+,+), the same original-cell map, and the
fixed witness's oriented unit normal N=J'_V/kappa_V. The companion script
encloses N using outward interval jets at r=R, where the Jacobi vector is
nonzero, then maps that vector into the hyperboloid and divides by the
EXACT kappa_V sinh(log(R/r0)), kappa_V=sqrt(3)a.

Let A_N=N0+N3>0. Its positive halfspace has the equivalent hemisphere form

 N.Y' = [1/A_N-A_N(U'^2+(X'-N1/A_N)^2+(Y'-N2/A_N)^2)]/(2U').

This uses the geometrically exact identity N.N=1, not a sampled unit
normal. For outer t>s0, the actual Jacobi identity and C=cosh distance
give partial_V G=kappa_V sinh(t-s0)(N.Y')[-dG/dC]. With S=sqrt(C^2-1),

 -dG/dC=(1/2+C/S)/(4pi S^2 sqrt(C+S))>0.

In the ORIGINAL center variables s,phi, its measure is
omega^3 j(s) ds dphi/(2pi). The product of the two radial sqrt(2pi)
factors cancels that2pi. Consequently the six-dimensional FM3 integrand
implemented in the script is exactly

 sqrt(2) tau(r)tau(r')/sqrt(rr') cap(y0)cap(y')
 * heat(X0,c) heat(X',c) omega^3 j(s)
 * sinh(log(r/r0)) (N.Y') [-dG/dC].

Both heat factors share the SAME reflected bra center; ket factors are
zero at X0. The inner/outer radii, both scalar endpoints and fixed C0
are unchanged. The source normalization uses the exact continuum Z.

The fixed box is r in[.31,.37], r' in[.02,.08], x' in[.1,.3],
y' in[.4,.6], s in[.3,.6], phi in[5.4,6.0]. It is strictly inside
the original radial and center domains, and its inner cap equals1.
Its scalar endpoints remain separated; every interval calculation checks
C>1. The robust square-root chart uses negative Re(zeta^2-a^2) and
positive Im(zeta^2-a^2), valid throughout these labels. No branch reset
or inverse developing-map Jacobian is used.

Divide each dimension into2,4 or8 exact decimal subintervals. Outward
interval evaluation encloses each cell's integrand; multiplying by the
cell volume and summing encloses the original box integral. This is a
range enclosure, not a Gauss convergence estimate. The n=2 enclosure
contains zero and remains inconclusive. At n=4 all source cells lie in
the positive halfspace and the total lower endpoint is positive.

Reports retain the full interval and implementation hashes. A positive
box contribution alone is NOT a positive full coefficient: the omitted
complement still includes negative terms requiring an upper bound.
Production roundoff and the prior Gauss normalization are not silently
treated as exact continuum data. No physical entropy conclusion follows.
