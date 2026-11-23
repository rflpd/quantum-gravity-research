# Combine uniform Mellin and modular-tail components

2026-10-24. Prospective supplement after the independent source-domain
review, before numerical evaluation. Keep the frozen Mellin argument,
protocol, script and direct-moment checks unchanged. This adds evaluated
source-uniform spatial factors and the reviewed modular-tail constant.

The reviewed geometric constants satisfy, at every real modular time,
N=d12*d34<=dplus^2, DA=|d13*d24|>=gA^2,
DB=|d14*d23|>=gB^2. The three fixed-inverse spatial factors are

```
N^(a+b) DA^(-a) DB^(-b),
N^(D-b) DA^(-a) DB^(-(D-a-b)),
N^(D-a) DA^(-(D-a-b)) DB^(-b).
```

All numerator powers are positive and denominator powers negative for
0<a,b<1/2,D=3/2. Substitution of the displayed extrema therefore bounds
each factor uniformly, even if these extrema cannot occur together.
Equivalently call the existing spatial expression with
ur=2log(dplus/gA), vr=2log(gB/gA). These are bounding inputs, not actual
source configurations or new values of F1. Use them on every shifted
mesh contour as well as the central pole/window contours.

The exact source-normalized positive bilocal measure has total mass one.
Thus a uniform pointwise Mellin error E contributes at most
E*tanh(pi L)/2 on |s|<=L, since the modular weight has compact mass
tanh(pi L). Add the complete-tree modular tail from the review, retaining
all leading poles. This bounds the difference between the exact tree
source integral and the EXACT source/compact-modular integral of its
finite-Mellin approximation. It does not bound a numerical evaluation
of those remaining integrations.

Evaluate at60/90digits for the same108prospective grid choices as the
Mellin protocol, with L=1,2,3,4. Use the explicit upward decimal
tail-coefficient bounds supplied by the domain reviewer, recomputing K
at each precision. Report partial targets1e-6,1e-8,1e-10. Choose among
passing candidates by fewest lattice entries, then smallest L, then
least pole count. This is a formula-only resource choice, not a fit.
No candidate lattice or F1 values are allocated/evaluated.

Save a separate combined.json in the new budget output directory.
Require source-domain and Mellin reviews and the parent budget report;
record their hashes. Keep floating-point, special-function/log/residue
evaluation, source/compact-modular quadrature, norm approximation,
finite-G derivative and independent bulk reconstruction exclusions.
Use60/90digit stability threshold1e-40; this is not interval arithmetic.

Report the existing implementation honestly: spectral work uses N(4n+1)
unique frequency-sum entries; each two-dimensional complex128 matrix
uses16(2n+1)^2bytes, with multiple such arrays and cache entries possible.
The prospective convolution note supplies an algebraic O(n)-workspace
alternative, but its implementation and numerical qualification remain
a separate next step. A passing analytic partial budget does not make
the old binary64 implementation or full source quadrature production-ready.
