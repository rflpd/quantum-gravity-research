# E74–76 · A finite frequency test and forced cancellation

26 December 2026. Conditional on the full [c=64 milestone](project_einstein.md).
The even remainder in [E73](einstein_radius_20261226.md) must already
have a nonzero contribution from a cusp frequency r≤99. Below r=500,
both signs of its transformed first Fourier amplitudes are required.
Over all frequencies their positive and negative parts must each
have infinite sum. This constrains the way a solution could be
assembled. It leaves the existence question open.

Use p=2π, a=21/4, g=11/4, t=Δ−a, integer spin j, and t≥max(g,|j|)
for nonvacuum primaries. Write x for the angular variable, y for
height. Use the reduced invariant including √y. Take the even part,
so each positive j coefficient averages the two signed counts.
Let M be the continued vacuum completion, Θ the square lattice, and

    B = F_even − M − 6Θ,       C = (T₂ − U_log 2) B,
    U_s = 2 cos(s √(Δ_H−1/4)),    Δ_H = −y²(∂_x²+∂_y²).

Take the operator at s=log 2. T₂ has normalization 1/√2. E73
establishes cuspidality using [Lindenstrauss and Venkatesh, §2](https://arxiv.org/pdf/math/0503724#page=4).
The spectral bound in the [E73 referee report](einstein_wave_referee_20261226.txt)
excludes exceptional cusp eigenvalues by the horizontal Poincaré
inequality. Frequencies r≥0 label eigenvalues 1/4+r². At each r
group the whole eigenspace. Use the coefficient of exp(ipx), so

    (P_r C)_1(y) = √y b_r K_{ir}(py),
    W_r(z) = K_{ir}(z)/K₀(z),
    S_R(y) = Σ_{r≤R} b_r W_r(py),     S(y) = C_1(y)/(√y K₀(py)).

The b_r are real. They include both the projection and the first
Fourier amplitude of the mode. They are invariant under a change
of orthonormal basis within an eigenspace. Their signs have no
interpretation as signs of primary multiplicities.

## E74 · Bounding S directly from the energy measures

Set z=py, h=log 2. In t=j cosh u for positive j, the two wave
terms shift u by ±h. The Hecke term sends spin two to one at
half the height. For Θ the two contributions cancel, including
the multiplicity at u=0. Repeating the E73 transform shows the
signed continuum contribution to S equals

    ∫₀^∞ exp(−z cosh v) [m_1(v+h)+m_1(|v−h|)−m_2(v)] dv / K₀(z),

where m_j(u)=M_j(j cosh u) uses the density per du. For the
first image write α=p√10.5, β=p√6.5, L(w)=cosh(αw)−cosh(βw).
By the continued kernel estimate in E73, with
X=√j cosh(u/2), s=√j sinh(u/2), u≥0,

    |m_j(u)−2L(X)L(s)| ≤ 8000√j + 8α² t exp(α(X+s)/2).

The [Arb implementation](../scripts/einstein_window.py) integrates
the central terms and the positive sum of errors separately,
splitting at h. On each piece the functions used by the complex
ball integrator are entire. Remove exp(−z) in the integral and
denominator together. For v≥3 set w=cosh v>10, so dv≤dw,
t≤2w and X+s≤2√w. For all three terms together the sum of the
absolute leading and error bounds is ≤3×10⁵ w exp(13w), since
2α√w≤13w. For y≥5 the omitted scaled integral costs at most

    3×10⁵ exp(z−10d) (10/d+1/d²),       d=z−13.

For the unknown primary part use P(1)≤P_* from the self-dual
derivative in [E57](einstein_chiral_20261226.md). In unscaled
notation V(b)=exp(pab)(1−exp(−pb))² and

    P_* = [V(1)/2+V′(1)]/(pg−1/2).

The positive spin-two contribution costs at most
P_* exp(pg−zg/2)/(2K₀(z)). The negative spin-one contribution
has magnitude bounded by

    P_* exp(pg) [exp(−zf₊(g))+exp(−zf₋(g))]/(2K₀(z)),
    f±(t) = (5t ± 3√(t²−1))/4.

Indeed for y≥5 both yf±(t)−t and yt/2−t increase from g onward.
Divide by the self-dual weight and use that the even coefficient
charges half the combined signed counts. These budgets include
heavy primaries at all energies, including allowed endpoints.
They are conservative separate uses of the same total budget.
The large positive allowance at y=7 does not weaken its lower
bound. At y=12 the central continuum value is about 6.38923×10¹²,
the arithmetic and integration budget below 5.164×10¹⁰, the
negative primary allowance below 584000 and the positive one
below 2.454×10¹⁰.

## E75 · A uniform spectral tail

### Absolute input to the wave

Write B=√y Σ_j exp(ipjx) ∫exp(−pyt) dσ_j(t) with t≥|j|.
The vacuum and threshold terms have cancelled. Define M_θ to bound

    √y Σ_j ∫ exp(−py t cos θ) d|σ_j|(t),     y≥√3/2, 0<θ<π/2.

Use b=cos θ, l=b√3/2 and w=by. The primary contribution is at most

    [exp(pa/l)+P_*]/√(lb).

For l≤w≤1 apply diagonal crossing to P(w), dropping the subtracted
vacuum and bounding the dual primaries by P_*. For w≥1 use the
gap bound P_* exp(−pg(w−1)) and the decreasing product with √w.
The six lattice terms excluding the origin cost at most
6(2+1/√l)/√b by the one-dimensional Gaussian integral bound.

For all signed spins, relative to dt/√(t²−j²), the continuous
density of M has absolute bound

    2√t exp(α√(2t)) + 9000√t exp(3α√(2t)/4).

Indeed X+s≤√(2t) and s≤√(t/2). In the first image use
L(X)≤exp(αX)/2, L(s)≤(α−β)s exp(αs)/2. The other terms are
bounded by the E74 envelope, with |j| in place of j. At spin
zero the continued zeta term is absent and the same subtracted
cosh estimate applies with X=s=√(t/2). For the stated constant
use 8α²√t exp(−α√(2t)/4)≤1000. See [E69](einstein_cusp_20261226.md)
for the uniform arithmetic bound.

For a term √t exp(α√(2kt)) retain a fraction d of the thermal
damping. Complete the square in √t in the remainder, use
√t/√(t²−j²)≤1/√(t−|j|) and integrate the resulting Gaussian
power exactly. Summing both spin signs gives an upper bound

    H(d,k) = exp(pa k/((1−d)l)) coth(πdl) / √(2bd).

Add 2H(0.02,1)+9000H(0.2,9/16) to the primary and lattice
bounds to get M_θ. The checker verifies log M_1<79 and
log M_1.3<153. The larger angle pays a larger absolute cost.

### Continue the wave, then project

Replace each thermal kernel in B by the average of the kernels
with t replaced by

    q±(s)=t cosh s ± √(t²−j²) sinh s.

On real s this gives U_s B/2. The same wave equation as in E73
applies in each spin. For j=0 the replacements are t exp(±s).
At a threshold t=|j| no division by the rapidity is needed.
Equivalently the new series solves the shifted wave equation
with data B and zero initial velocity, so uniqueness on compact
characteristic cones gives the real wave.

For s=v+iu, |u|<π/2, Re q±(s)≥cos(u) exp(−|v|) t. On compact
subsets of the strip this gives local uniform absolute convergence
with all fixed derivatives, paying half the exponent for polynomial
factors. On a fundamental domain the same argument with a smaller
fixed thermal argument gives a uniform bound by the previous
estimates. This defines an L²-valued holomorphic function, denoted
W(s). Its norm at iθ is at most √(π/3) M_θ, by the full modular
area. Project onto a bounded real frequency band first. Analytic
continuation of the real-time identity gives there

    P W(iθ) = cosh(θr) P B

in spectral notation. This argument does not assume an unbounded
imaginary-time operator can act on an arbitrary vector.

The norm of T₂ is at most 3/√2 from the two degree-three maps
of the Hecke correspondence. It commutes with spectral projections.
For G=P_{r>R} C, R≥2, θR≥2, taking increasing finite bands gives

    ||G||₂ ≤ A,    ||∇G||₂ ≤ √(R²+1/4) A,
    A = 2(3/√2+2)√(π/3) M_θ exp(−θR).

This uses sech(θr)≤2exp(−θr) and decreasing
√(r²+1/4) exp(−θr) past R. For u=log y>0 the full period
embeds in the cusp. Put f(u)=G_1(exp u) exp(−u/2).
Parseval gives ||f||₂≤A and ||f′+f/2||₂≤||∇G||₂.
Integrating the derivative of |f|² towards infinity gives
|f|²≤2||f||₂ ||f′||₂≤2(R+1)A². The same proof permits
multipliers of modulus at most one on the omitted eigenvalues.
In particular it bounds the absolute tail of the grouped,
Bessel-weighted series by choosing their signs on finite bands.

    |S(y)−S_R(y)| ≤ 12 M_θ √(1+R) exp(−θR) / K₀(py),  y≥2.     (1)

The factor 12 rounds up 2√(2π/3)(3/√2+2). This estimate
includes every omitted frequency. It cannot be applied to
the amplitudes with the K factors removed.

### Enclosed windows

The following columns give upper bounds for (1) and outward
intervals for the finite sums, **all divided by 10¹²**. All use
θ=1 through height 16, then θ=1.3. We chose the cutoffs after
checking the size of the omitted tail. The y=12 signal was
computed before opening y=10,16. The other heights explore
the tradeoff between the two tails.

| y | R | Spectral tail ceiling | Lower S_R | Upper S_R |
|---:|---:|---:|---:|---:|
| 7 | 99 | 6.567 | 2.5369 | 2474 |
| 8 | 120 | 0.00000314 | 10.7226 | 259.475 |
| 10 | 130 | 0.0000475 | 7.8319 | 10.4410 |
| 12 | 145 | 0.00000482 | 6.3375 | 6.4655 |
| 16 | 170 | 0.00000687 | 4.9169 | 5.0074 |
| 80 | 500 | 0.000000825 | 2.7990 | 2.8622 |
| 100 | 620 | 10⁻¹⁸ | 2.7257 | 2.7875 |
| 160 | 920 | 10⁻²⁴ | 2.6201 | 2.6796 |
| 240 | 1350 | 10⁻⁴⁷ | 2.5636 | 2.6217 |

The first row implies some b_r≠0 for r≤99. These are necessary
values computed without knowing a single b_r. No eigenmode
catalogue was fitted.

## E76 · Sign and cancellation

Here are the Bessel estimates used to compare two rows. Put
f=K_{ir}, g=K₀, W=f/g. The even Fourier integral gives |W|≤1
and W→1 at infinity for fixed r. On x≥r>0 the equation
(xf′)′=(x−r²/x)f implies positivity and decrease. Past any
last zero f would be positive and, on integrating from infinity,
strictly decreasing, contradicting that zero. Also

    x g(x)² W′(x) = r² ∫_x^∞ f(t)g(t) dt/t.

Using f(t)≤f(x), g(t)≤g(x) exp(x−t) gives
0≤(log W)′≤r²/x², hence W≥exp(−r²/x). At r=0 use W=1.

Let A=16π, Z=160π. For r≤A, W_r(A)/W_r(Z) is in (0,1].
For A<r≤120 shift the full-line integral of K_{ir}(A) to
imaginary part one. The vertical sides vanish and the modulus
is at most exp(−r) K₀(A cos 1). Use cosh u≥1+u²/2 in the
numerator and integrate through 1/√A in K₀(A), where
cosh u≤1+u². Therefore

    |W_r(A)/W_r(Z)| ≤ e √(π/(2 cos 1))
        exp(A(1−cos 1)−r+r²/Z) < 2 × 10⁻⁹.

The exponent decreases from r=A to 120. For 120<r≤500 use
factor zero, because these frequencies are absent from the first
sum. All W_r(Z) are positive through 500.

Let P,N denote the positive and absolute negative totals in
S_500(80) in units of 10¹². By the table,

    10.7226 < S_120(8)/10¹² ≤ P + 2 × 10⁻⁹ N,
    2.7990 < P−N < 2.8622.

Thus **N>7.85 and P>10.64** in those units. This is an aggregate
bound. It cannot be assigned to one eigenform or interpreted as
a number of primaries. As a separate check, comparing 80 with
160 using monotonicity alone forces negative total >0.119 in
the latter row, and the reserved 100 and 240 give >0.104.

There must also be unbounded cancellation. Take R=py and θ=1.3.
By (1) and the elementary K₀ lower bound above the normalized
tail tends to zero. E73 gives a finite limit for S(y).
In the retained range 0<W_r(py)≤1 and each fixed weight tends
to one. If either sign of b_r had finite total and the other
infinite, finite subsets of the latter would force unbounded
S(y). E73 excludes finite total on both signs by its explicit
transformed density. Hence Σ max(b_r,0) and Σ max(−b_r,0)
both diverge. At each fixed y≥2 absolute convergence **with**
the Bessel factors still holds by the band estimate.

## Checks, review and limitations

After the quota check, in the bootstrap environment run

    python scripts/einstein_window.py
    python -m unittest tests/test_einstein_{links,cusp,radius,window}.py

The [tests](../tests/test_einstein_window.py) include the E72
density in energy coordinates and a nonzero K mode under shifted
integration. The E73 lattice test covers exact cancellation.
A first pilot used √(j/2) in place of √j in the half-rapidity
substitution. Its result was discarded. A regression now rejects
that normalization. An initial low precision K evaluation could
not resolve the denominator. The checker fails closed in that
case and uses 180 decimal digits in the recorded runs.

The [isolated first review](einstein_window_first_20261226.txt)
could only prove a weaker result via spherical means. After
the lead supplied the shifted-wave substitution, the [second
review](einstein_window_second_20261226.txt) proved the required
estimate and improved 100(R+1) to 12√(R+1). It also corrects
a numerical constant in the unused first report. The follow-up
mentioned in that report came from the lead. A [separate first
review](einstein_window_signs_20261226.txt) derived the Wronskian
argument and an independent contour bound from the two E76
intervals. The checks were conditional on supplied premises.
The absolute input bound, energy enclosures and infinite-sign
argument are lead work. This is internal mathematical evidence.
No priority, physical discovery or actual candidate is claimed.
