# Why changing the spins cannot rescue the temperature example

Project Einstein · E149 · 26 December 2026 · Candidate proof for independent review

A temperature measurement forgets which states rotate. The
[E148 construction](einstein_thermal_20261226.md) exploits that freedom.
The test below lets each of its 18 designated levels carry any number
of copies, each with its own allowed spin. It also permits an arbitrary
tail above the cutoff. Even so, the spectrum needs many more states
**elsewhere** below the cutoff than the construction supplies.

## Conditional claim

Use the full milestone assumptions in [Project Einstein](project_einstein.md).
Set a=21/4, t=Δ−a, b=10.99 and p=2π. The 18 special values of 40t are

    110 111 154 155 195 196 235 236 273 274 310 344 346 379 380 411 412 439

If the only levels with t<3 are among those values, more than
3 × 10²⁰ primary copies with 3≤t<b must occur **off the list**.
Either sign of spin is allowed, without a pairing assumption.
The argument allows nonnegative real weights. It leaves other low
spectra and the full modular existence problem open. This is a test
of a candidate boundary spectrum, with no claim about observed gravity.

## Proof to check

Use the [E52 crossing identity](einstein_population_20261226.md).
At the self-dual point, in Gaussian coordinates u²=t+J, v²=t−J,
the two-dimensional Fourier transform takes the character kernel
to its S image. Write H_m=t^m T_m(J/t)=2^(−m) Re(u+iv)^(2m).
The Laguerre generating function times the Gaussian is
H_m (1−s)^(−1−2m) exp(−π(u²+v²)(1+s)/(1−s)).
Fourier transformation takes s to −s with factor (−1)^m.
Hence each even m, odd n polynomial H_m L_n^(2m)(4πt)
is odd under S with the thermal weight. This derivative identity
continues polynomially to vacuum levels after stripping the Gaussian.
On both sides near i, |J|≤t bounds each primary derivative by a
polynomial times a decaying exponential, summable by convergence
at half the decay rate. The weighted sum of any such combination P
over primaries, plus the signed vacuum contribution, vanishes.
Normalize the weights to exp(−pΔ).

For h=0,…,10 put m=2h. Use [the shared-root interpolation](../scripts/einstein_common.py)
with the last 45 roots of roots(100). Eliminate the first 90 odd
Laguerre modes using values and first derivatives at these points.
Invertibility is certified by the ball solve. Combine the next 11−h
residual polynomials in order with the [66 decimal weights](../data/derived/einstein/lift.json)
to obtain f_h. Set P=Σ H_(2h) f_h. The exact linear solve defines
the interpolants. Remainder intervals containing zero alone would
not establish divisibility. The prescribed zeros and derivatives do.

The [checker](../scripts/einstein_lift.py) verifies the following at
510 decimal digits with outward interval arithmetic.

1. The four vacuum terms sum to more than 0.0185. Each list entry
   is positive for every integer |J| from zero through floor(t).
2. Remove the common squared root product. Expand in powers of t−b
   and Bernstein polynomials of degree 20 in w=(J/t)². For T_h(2w−1)
   expand Re(√w+i√(1−w))^(2h) and multiply by (w+1−w)^(20−h).
   All 112 × 21 coefficients are positive. Restoring the square gives
   nonnegativity for every real t≥b, |J|≤t, including the roots.
3. On [3,11] for each integer spin magnitude through 10, start at
   max(3,|J|). On each tenth-wide panel map to [−1,1]. Subtract the
   absolute nonconstant coefficient sum from the constant and use
   the left endpoint Boltzmann weight to bound any loss. Each extra
   copy costs at most 5.81 × 10⁻²³. Even 3 × 10²⁰ copies cannot
   cancel the vacuum. This proves the claim.

For E148, all extra nodes lie above 3. The original density f through
11 is between 4 × 10¹⁷ and 1.52 × 10¹⁸ + 10⁻⁸¹. The integer label
at 11 therefore counts at most 1.216 × 10¹⁹ nodes. Its moved cut is
above b since the original mass between b and 11 exceeds rounding
and the integrated density perturbation (at most 8 × 5 × 10⁻²⁵).
Thus all nodes below b are covered even if the moved cut crosses 11.
No assumption about the huge density beyond 11 is needed.

## Search record and challenge

Degree-seven apparent separation disappeared on including background
nodes. A sampled degree-39 candidate failed at t=19 for a missed
spin and degree 47 failed between probes at t=11.1. After replacing
the sampled tail by coefficient constraints, a fixed-count certificate
suggested releasing every count. For the retained vector maximize the
vacuum in whitened coordinates with positive normalized list and
Bernstein rows. Only the decimal output enters the proof.

Two isolated internal checks examined the basis and the E148 cut
argument separately. Neither reviewer verified this specific polynomial.
The next challenge is to rebuild it from the decimals, using a separate
implementation, and vary the allowed dimensions. A negative tail value
or a larger loss on any one panel would require investigation.

    python scripts/einstein_lift.py

Use Python with python-flint as in requirements-bootstrap.txt. Do not
disable assertions. The coverage argument depends on the exact list.
