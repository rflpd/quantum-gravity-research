# What was checked

Only the neutral brief and the two prescribed skills were used as mathematical inputs.
The computation is a necessary identity of the parity-averaged reduced trace. For
each edge subtract the value at the image from the value at the source. With
r = sqrt(y_i/y_k - c² y_i²), choose x = (r-d)/c, a the least nonnegative inverse
of d mod c (zero for c=1), b = (ad-1)/c. Then the image is a/c - 1/[c(cτ+d)],
of height y_k and real part z = (a-r y_k/y_i)/c. All roots are strictly positive
since 9 times the square of the maximum height is below one.

Use the first 299 sorted edges, ending at (12,8,3,1). A column for edge e has
cos(2πjx) at (i,j), minus cos(2πjz) at (k,j), and zeros elsewhere for 0≤j≤22.
The sum of the 13 rows for j=0 is identically zero. Replace (0,0) by the condition
W_298=1, setting the other right hand sides to zero. The validated Arb preconditioned
solve at 768 bits encloses the exact solution. The omitted row follows by identity.
This argument needs an exact null vector and does not use a small numerical residual
as a bound against unknown multiplicities. The low modes vanish independently at
each height, including all vacuum terms. In particular the signed levels (0,0),
(1,0), (0,1), (1,1) with signs +,-,-,+ and spins 0,1,-1,0 are all covered.

For each j≥23 define K(j,s) as the W-weighted edge difference for a single state of
energy j+2s², including the square root of the height. First sum the signed cosines
by height, then multiply by sqrt(y) exp(-2πyj). Evaluate the resulting polynomial
in exp(-4π(y_1-y_0)s²) and multiply by exp(-4πy_0 s²). Thus all appearances of the
same node are combined before taking the absolute value. If D denotes the central
per-sign count specified in the brief, the central contribution is 2KD and the
largest allowed perturbation is 4|K|. This relaxes integrality and positivity.
The [-1,1] Gauss weight must be halved, so the central prefactor used for both
signs is 4 times the original [-1,1] weight divided by X. The finite rectangle is
23≤j<420, 0≤m<20, with all nodes, and j+m²≤780 hence q≤5.

Writing u,v for the two coshes at s and p,b for those at X, the real phase sum
is C0(pu+bv)-Cminus pv-Cplus bu, with Cshift the sum over units of
cos(2π(jh+shift h')/q). The imaginary part cancels by conjugation. For n=q²
the bounded composition CDF at t is the coefficient of z^t in
(1-z^q)^n/(1-z)^(n+1), divided by q^n. The code also handles t<0 and saturation.
The independent checks in controls.py use direct modular division, direct cosines,
integer convolution CDFs, and the literal complex products on six entire blocks.

## Uniform omission bound

Let R=j+m². For both signs combined, the absolute central count at a node is
at most 32 w R^(1/4) exp(A(X+s))/X, where A=2π√10.5 and w is the unit-interval
weight. This follows from |H|≤2 exp(Au/q), at most q units, P≤1, and at most
R^(1/4) denominators. Add 4 per node for the permitted errors. As X≥√R,
the weights are positive and sum to one per block, and the node count is
≤32+8√(2j)+m²≤4R for j≥23, the prefactor after summing a block is at most
32+16R≤48R. Take the maximum of the exponential including trace decay on
the entire interval. Both endpoints of each edge have y≥0.23 and √y≤1.
The solve gives 2 sum |W_e| < 10^23. Thus the same bound applies regardless
of phase and after summing edge differences, with this extra factor 10^23.

For t=2π·0.23>1.445, A<20.4, the tangent X≤10+(j+s²)/40 gives

    A(X+s)-t(j+2s²) ≤ 204 - 0.93j - 2.38s² + 20.4s.

For j≥420 the last two terms are bounded by 49-m by completing the
square after adding s. For m≥20 they are bounded by -544-(m-20)
by the tangent at 20. In each quadrant based at (j0,m0)=(420,0)
or (23,20), use offsets r,u≥0 and bound the exponential by its fixed
majorant exp(204-0.93j0+C) times 2^(-r-u), C=49 or -544 respectively.
The geometric moment of R is 4(j0+1+m0²+2m0+3). The overlap is harmless.
This proves absolute summability uniformly at all the sampled points, including
images. An escaping sequence supported farther and farther out with the given
envelope has vanishing response by the same summable majorant. No derivative,
continuum quadrature approximation, or infinite-dimensional primal limit is used.

The two bounds from bounds.py are below 1.419e-32 and 1.007e-129 respectively.
