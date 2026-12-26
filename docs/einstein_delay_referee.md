# Off-resonant terms at fixed rational angle

First isolated verdict — proved. The expected off-resonant sum even has a finite Abel limit. This concerns the sum with the stated expectation, without claiming a bound on individual random realizations. Inputs were the brief, quota instructions and readings, and the two requested skills only.

Write L=p l, θ=p(u/v−h/q), J=max(23,q⁴+D_q−m²), t=j+s². On every included term t≥q⁴. For fixed L>0 the absolute integrand is bounded by
C_L exp(−Lt/2−pr s²/2)
by absorbing both hyperbolic factors into the Gaussians. Extract exp(−Lq⁴/4), retain exp(−Lj/4), and sum over at most q numerators, all j≥23 and all unit intervals. This gives absolute convergence and justifies grouping at positive L.

For c=a/q or b/q use
 cosh(c√t)/√t = √π/(2πi) ∫_H z^(−1/2) exp(tz+c²/(4z)) dz.
H follows the lower bank of the negative axis from infinity to radius R, circles counterclockwise to the upper bank, and returns to infinity, using the principal branch. Indeed, expand the exponential in 1/z, absolutely under the integral at fixed R. With factor 1/(2πi), the integral of z^(−1/2) exp(tz) is 1/√(πt) by shrinking the circle and integrating the jump. For z^(−n−1/2) each increment of n multiplies the result by t/(n+1/2) with n the old index, by integration by parts. This gives exactly the cosh series.

Choose 0<η≤min(1,π/v,pr/2), R=η/q³. Initially take radius min(R,L/2). The entire j sum now amounts to replacing exp(tz) together with the L and θ factors by
 exp((z−L)s²) exp(wJ)/(1−exp(w)),     w=z−L+iθ,
leaving exp(−pr s²) outside. The geometric series converges absolutely under this integral by Re z≤L/2 and exponential ray decay from J≥23. Expand the contour to R by Cauchy's theorem in the slit annulus. Indeed θ has distance ≥2π/(vq) from 2πZ by rationality and omission of equality. Throughout the disk and on the rays the distance of Im w from 2πZ is ≥π/(vq). Thus |1−exp(w)|≥C_v/q by minimizing the distance from 1 to the ray of angle Im w.

For m²≤q⁴−23 the expectation of exp(wJ) equals
 exp(w(q⁴−m²)) A_q(w)^(q²),    A_q(w)=q^(−1) Σ_{k=0}^{q−1} exp(kw).
Uniformly on H and for L>0, |A_q|≤ρ<1 for all sufficiently large q. To prove this, Re w≤η/q³ gives |A_q|≤exp(η/q²). If a sequence with q→∞ approached modulus 1, we would have q Re w→0, since q Re w≤−ε along any subsequence bounds the upper half of the summands in modulus by exp(−ε/2) and the rest by 1. Hence replacing w by i Im w changes the average by o(1). Put d=dist(Im w,2πZ). The new modulus is
 |sin(qd/2)|/(q sin(d/2)).
If qd is unbounded this tends to zero along a subsequence by sin(d/2)≥d/π. Otherwise pass to qd→y≥π/v and obtain |sin(y/2)|/(y/2)<1. Both contradict modulus approaching 1.

Here are joint bounds including the other m range. Put B=q⁴−m² in the preceding range and B=J otherwise, in which case bound before expectation. Always 23≤B≤q⁴+q³+23. On the circle
 |exp((z−L)s²+wB)|≤exp(Rs²+Cq),
and on the rays z=−y it is at most exp(−23y). The remaining exponential exp(c²/(4z)) costs at most exp(a²q/(4η)) everywhere. The circle integral of |z|^(−1/2) is 2π√R and the weighted rays cost at most 2∫₀^∞ y^(−1/2) exp(−23y)dy. The denominator loss O_v(q) cancels the original 1/q. The s bracket costs at most 2 exp(as), so with the outside Gaussian we obtain, per numerator and per ds, a bound
 C exp(Cq) exp(−pr s²/4)
times ρ^(q²) in the first range for large q, and times 1 otherwise (enlarge C for finitely many small q). In the second range s²≥m²>q⁴−23, so half of the remaining Gaussian supplies exp(−pr(q⁴−23)/8). Integrating the rest over the disjoint interval interiors and summing with multiplicity at most q proves uniform summability. This includes q=1, where no averaging gain is needed.

The same bounds dominate the contour expressions as L decreases to zero, with no pole on the limiting contours. Dominated convergence gives the asserted Abel limit. No termwise convergence of the original undamped j series is required.
