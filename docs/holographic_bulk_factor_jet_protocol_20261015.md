# Factor truncation through finite jets and source stress

Keep the dense production unchanged. This experiment isolates exact-arithmetic
factor-truncation error for frozen finite coefficient vectors. It does not
certify rounded BLAS evaluation or analytic coefficient construction.

For R=P-AB and residual Frobenius upper rho,

    abs(c R d) <= norm(c) * rho * norm(d).

Compute outward-rounded row norms for the actual binary64 C0,C1,D0,D1
vectors of the frozen evaluator. Denote their bounds c0,c1,d0,d1. Then

    e0 = c0*rho*d0; ex = c1*rho*d0; ey = c0*rho*d1;
    ez = c0*rhoz*d0;
    deltaF <= sqrt(z)*e0;
    deltaGz <= sqrt(z)*(ez+e0/(2*z));
    deltaGx <= sqrt(z)*ex; deltaGy <= sqrt(z)*ey.

Bound deltaG by the Euclidean norm of these component bounds. Replace rho
and rhoz by certified P/Pz norm upper bounds to obtain F,G majorants for
the unapproximated exact finite fields. Every positive scalar/vector product,
addition, division and square root is rounded outward; norm squares/sums
are likewise accumulated explicitly. A lower bound for each positive
denominator is used. IEEE754 assumptions carry forward from the matrix
certificate and include scalar division. Overflow rejects the bound.

For the declared stress T=-sqrt(2)[gg^T-I*(g^2-3F^2/(4z^2))/2],

    norm(deltaT)_F <= sqrt(2)*[
        (1+sqrt(3)/2)*(2G+deltaG)*deltaG
        +3*sqrt(3)/(8z^2)*(2F+deltaF)*deltaF].

The scalar-square source change is bounded by
sqrt(2)*(2F+deltaF)*deltaF. Sum these absolute bounds using the ORIGINAL
nonnegative stored source weights. Zero weights caused by finite arithmetic
are retained, not replaced or renormalized. This is not a source-state
compression and does not certify the continuous source quadrature.

Evaluate all source48/64 legs, both Fourier orders, four certificate depths
and planar points (.3,.4),(0,0). Store coefficient norm arrays and original
weights. No relative field bound is inferred from a small matrix relative
bound; cancellations can make that inference false.

Missing before adoption: rounded factorized matrix-product association,
field/gradient reductions and stress arithmetic, physical checkpoint matches,
Green-function operator/contraction and integration error, unsampled depths
and planar points, whole-ring timing and an independent scope challenge.
The full state dictionary, matter, surface and entropy obligations remain.
