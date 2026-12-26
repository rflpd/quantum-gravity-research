# Independent first verdict — the two-sign tower

**Verified** for the claims in the brief. Both bounds hold in absolute value per sign. The proof uses the specified rule in exact arithmetic. No modular existence, vacuum completion, or uniform estimate in a joint small-B, large-j limit is inferred. Only the neutral brief, quota rules/scripts and the two permitted skills were used. No feedback, delegation, external sources or numerical solver.

Write a = α, b = β, r = (j+s²)^(1/2), L = √j, and C = 21π/4. In particular 20 < a < 21, a−b > 1, aL = 2C Dreal and a²/(2π) = 21π. Denote the interval-dependent cutoffs by Q_m and N_m, abbreviated Q and N on a cell. Endpoints shared by cells have measure zero and are never nodes.

## Positivity down to the first node

Pairing h with −h also negates the inverse modulo q, so the density is real, including the self-paired cases. For real s ≥ 0, the triangle inequality over at most q residues gives

    |g_q| ≤ (16/r) exp(a(r+s)/q).

At q = 1 each H factor is
exp(ax)(1−exp(−(a−b)x))(1−exp(−(a+b)x))/2, hence at least
exp(ax) min(1,x²)/8 by concavity on [0,1] and monotonicity thereafter.

On the unit interval every Legendre node has s−m ≥ 1/(2N²). Indeed the normalized Legendre polynomial on [−1,1] has sup norm 1, endpoint magnitude 1 and derivative bounded by N² by Markov's inequality. Also w ≥ N^(−2). For the shifted orthonormal polynomials of degrees 0 through N−1 the matrix of evaluations multiplied by √w on each row is orthogonal by exactness. Its row norm gives 1/w as the sum of the squared evaluations, bounded by Σ(2k+1) = N². Here |P_k| ≤ 1 follows for instance from the Legendre integral representation with integrand (x + i√(1−x²) cos θ)^k averaged on [0,π].

Thus at a node

    g_1 ≥ exp(a(r+s))/(64 r N⁴).
    Σ_{2≤q≤Q} |g_q| / g_1 ≤ 1024 √r N⁴ exp(−10r)
                           ≤ 2^18 r^(17/2) exp(−10r) < 1/2.

We used Q ≤ √r and N ≤ 32+r+r² ≤ 4r² for r ≥ 4. The last bound decreases on r ≥ 4 and at 4 equals 2^35 exp(−40). Consequently

    w Σ_{q≤Q} g_q ≥ exp(20r)/(128 r N⁶)
                    ≥ exp(20r)/(2^19 r^13) ≥ exp(80)/2^45 > 1.

This covers m = 0, all jumps in Q and N, and the smallest allowed spin. Nearest-integer rounding gives a positive count n, including a tie, with absolute error at most 1/2.

## Measure and convergence

Place n atoms at each (Δ,±j) per sign, with Δ = 21/4+j+2s². These give integer multiplicities, added at collisions. The strict inequality Δ−j > 21/4 holds at every node. A bounded dimension range bounds both j and m and then has only finitely many nodes. There is no finite accumulation at the boundary. The threshold is approached at unbounded spin since the first Gauss node on [0,1] tends to zero as N grows. For instance exactness on (1−s)^N gives 1/(N+1) ≤ (1−s_min)^N.

Using Σw = 1, r ≤ L+s and Q/r ≤ 1, the sum of counts per cell per sign is at most

    16 exp(aL+2a(m+1)) + N/2.

For any t ≥ t₀ > 0 multiply by 2 exp(−t₀(21/4+j+2m²)) and sum over j,m. The result is finite even with any fixed polynomial factor in j,m. This proves locally uniform absolute thermal convergence, including angular phases of modulus one and separately any upper half-plane point and its modular image, since each imaginary part is positive. No equality between those evaluations is asserted. The same real bound on g_q gives absolute convergence of each I_q and of the cellwise integral with Q_m at each B > 0.

## Error decomposition

Let F_m(s) = exp(−2πBs²) Σ_{q≤Q_m} g_q(j,s), and A = Σ_m ∫_[m,m+1] F_m(s) ds. Insert the unrounded quadrature sum and A between T_j and Σ_{q≤K} I_q. This gives four contributions, rounding, quadrature, excess q > K, and missing q ≤ K.

**Rounding.** Its total magnitude is at most

    (1/2) Σ_{m≥0} (32+floor L+m²) exp(−2πBm²)
      = O((1+L)(1+B^(−1/2)) + B^(−3/2)).

For example absorb m² into half the Gaussian at cost O(1/B) and use the integral comparison for decreasing Gaussians. In particular rounding precedes the thermal factor.

**Quadrature.** For c = m+1/2, d = |c+iL| and 1 ≤ R ≤ d/2, work on the closed complex disk |z−c| ≤ R. Continue the conjugated H by conjugating its phase only. The branch of √(j+z²) positive at c is analytic there, since the zeros ±iL are distance d from c. Factoring the radicand shows

    d−R ≤ |√(j+z²)| ≤ d+R ≤ L+c+R.

Since Q_m ≤ √d and |exp(−2πBz²)| ≤ exp(2πBR²), the maximum modulus of F_m is bounded by

    M_m = 32 exp(a(L+2c+2R) + 2πBR²).

This bound sums absolute values over all included q. The Taylor polynomial at c of degree 2N−1 has error at most M_m (2R)^(−2N)/(1−1/(2R)) on the cell by Cauchy's coefficient bound. Exactness, positivity and unit weight sum bound the quadrature error by twice this. No analyticity across the jumps at cell edges is required.

For 0 < B ≤ B_max, fix R = exp(11)/2 once L ≥ exp(11). Summing over cells gives error at most

    const(B_max) exp(−(22−a)L) Σ_{m≥0} exp(2am−22m²),

using N ≥ L + m². This is an asymptotic estimate with a large constant. For fixed j ≥ 23 use R = 1 for all m instead. The majorant is a constant depending on j and B_max times exp(2am−2 log(2)m²), summable uniformly down to B = 0. These are absolute errors, even where the leading integral grows exponentially.

**Excess denominators.** On a cell, sum the absolute values for K < q ≤ Q_m, using Q_m/r ≤ 1. With k = K+1 this yields after integration and completing the square

    16 ∫_0^∞ exp(aL/k + 2as/k − 2πBs²) ds
       ≤ 16 (2B)^(−1/2) exp(aL/k + 21π/(Bk²)).

The linear term in s uses r+s ≤ L+2s. The Gaussian is centered at a/(2πBk). No extra exponential in 1/B is lost, even for infinitely many cells with increasing Q_m.

**Missing denominators.** For Q_m < q ≤ K one has j+m² < q⁴ strictly, so L/q < q ≤ K and m < K². Equality at a fourth power is included by the given floor. For fixed j,K this error is bounded independently of B > 0 by a finite sum over m < K², q ≤ K on bounded real intervals. For B ≥ B_min > 0 a separate uniform bound follows from

    16 K exp(aK) ∫_0^∞ exp(2as−2π B_min s²) ds
       ≤ const(B_min) K exp(C B K²).

Indeed 1/r ≤ 1 and aK−C B_min K² ≤ a²/(4C B_min). Keeping the Gaussian here avoids charging an exponential proportional to K² with the wrong coefficient.

## Combination

For B in [B_min,B_max] inside (0,∞), the excess term is O(exp(2C Dreal/(K+1))) since 21π/(Bk²) is uniformly bounded. The missing term is O(K exp(C B K²)), rounding is O(1+D) and the quadrature term decays. Hence uniformly for the requested 1 ≤ K ≤ D, the absolute difference is

    O((1+D+K) exp(C(2Dreal/(K+1)+B K²))).

This implies (a) with room in the polynomial. For fixed j,K as B decreases to 0, the absolute difference is

    O_{j,K}(1 + B^(−3/2) + B^(−1/2) exp(21π/(B(K+1)²))),

which implies (b). The thermal series and integrals were compared at B > 0 throughout. Only the error bounds were made uniform toward zero.
