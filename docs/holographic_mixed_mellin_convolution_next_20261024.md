# Prospective phase-balanced convolution for the tree inverse

2026-10-24. Algebraic resource alternative, not an implemented or tested
replacement. Consult the phase-sensitive budget and its reviews before
choosing a lattice. This does not supply four-leg source compression.

The existing kernel already evaluates the exchange spectral sum S on
the 4n+1 distinct frequency sums, not on every matrix entry. Its spectral
work is O(N*n), followed by O(n^2) matrices and contractions. The budget
report's explicitly named `naive_pole_terms_times_entries` is a naive
upper-comparison metric, NOT the complexity of that existing code.
Do not claim an N-fold speedup from an optimization it already uses.

At H=1 the remaining matrix dependence also factorizes. Let
x_i=ih, i=-n,...,n; z_k=kh, k=-2n,...,2n; alpha_i=c+i x_i.
For one continued log pair set
p=Im LU, q=Im(LU-LV), lambda=(max(0,p,q)+min(0,p,q))/2.
Define complex sequences

```
A_i = exp[2 logGamma(alpha_i) -(p-lambda)x_i + i x_i Re LU],
B_j = exp[2 logGamma(alpha_j) -(q-lambda)x_j + i x_j Re(LU-LV)],
C_k = exp[2 logGamma(D-2c-i z_k) -lambda z_k],
S_k = sum_(m=0)^(N-1) w_m/[4c+2i z_k-2m],
cP = 8D^2/Gamma(D)^2,
C0 = 2D^2 Gamma(2D-1)/Gamma(D)^4.
```

Use linear, zero-padded convolution with output length4n+1:
V=(alpha A)*(alpha B) and W=A*B. Then the SAME finite lattice inverse is

```
exp[c(2 LU-LV)] h^2/(2pi)^2
  * sum_(k=-2n)^(2n) C_k [cP S_k V_k - C0 W_k].
```

To see this, expand each convolution and put k=i+j. The real phase
pieces give -(p-lambda)x_i-(q-lambda)x_j-lambda(x_i+x_j)
=-p x_i-q x_j. The imaginary phases, Gamma factors, amplitude and
measure then equal the original double sum term by term. All channel
external factors and explicit leading-pole corrections remain unchanged.

Each sequence is formed using a combined logGamma and phase exponent.
The tilted Gamma bound controls it, avoiding the old pattern of first
underflowing a two-dimensional Gamma product and then multiplying by a
potentially overflowing phase. Multiplication by alpha changes only a
polynomial factor. This is an exact-arithmetic observation, not a
floating-point error proof. It does not remove cancellation in the final
complex sum or at large modular time.

FFT evaluation would reduce the finite-lattice contraction from O(n^2)
to O(n log n), with O(n) workspace, in addition to the existing O(N*n)
spectral sum. It must use LINEAR convolution; circular wraparound is
incorrect. Cache spectral arrays by the fixed grid, not source geometry.

Before use, an independent derivation and a separate frozen pilot must
compare against direct scalar finite sums, the retained18pointwise cases,
all three channels, nontrivial opposite phases, shifted contours and
conjugacy. Preserve failed controls and measure both runtime and memory.
No speed, accuracy, novelty or full-support production claim is made here.
If numerical cancellation fails the prescribed accuracy, use compensated/
high-precision sums or reject the FFT route. The full source quadrature,
finite-G entropy derivative and independent bulk ledger remain open.
