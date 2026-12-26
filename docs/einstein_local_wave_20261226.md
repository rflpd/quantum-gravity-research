# E77 · Local tests with no unknown primary contribution

26 December 2026. This extends the [finite-height analysis](einstein_window_20261226.md).
All hypotheses of [milestone 1](project_einstein.md) remain in force.
This is a necessary condition on grouped Maass amplitudes in the
transformed remainder of E73. The filters have a finite certified
cutoff. They do not establish that any suitable spectrum exists.

## Result

Keep b_r, C, p=2π and h=log 2 from E73–76. Let U be the sum of two
independent uniform variables on [−100/j²,100/j²] for every integer
j≥1001, all independent. The series converges absolutely and
|U|≤0.2 by integral comparison. Its characteristic function is

    G(r) = ∏_{j≥1001} sinc(100 r/j²)²,    sinc x = sin(x)/x.

Set sinc 0=1. Define T(c)=Σ_{r<131072} b_r G(r) cos(cr).
Then the [checker](../scripts/einstein_local_wave.py) gives

| c | Lower bound for T(c) | Upper bound for T(c) |
|---:|---:|---:|
| 0 | 2.45 × 10¹² | 2.54 × 10¹² |
| 0.60 | 3.11 × 10¹⁵ | 4.75 × 10¹⁵ |
| 0.75 | 3.63 × 10¹⁶ | no bound here |

No unmeasured primary contribution enters the first two tests.
The third uses positivity of an unknown measure. Because 0≤G≤1,
T(0.75)−T(0) is at most twice the absolute negative total of
b_r G(r) through this cutoff. That total must exceed 1.81 × 10¹⁶.
The positive total must exceed it because T(0)>0. These numbers
are normalization dependent. The cutoff is large, and no table of
eigenfunctions at these frequencies was computed.

## Absolute control after removing the Bessel kernel

For integer n≥N=131072 we first prove

    Σ_{n≤r<n+1} |b_r| ≤ 10¹² n³ exp(2√(40n)).                    (1)

Use θ=π/2−ε with ε=√(40/n)<0.018. In E75 we have b=sin ε≥0.999ε,
l≥0.864ε, and the explicit estimate gives

    M_θ ≤ 10⁷ ε^(−3/2) exp(40/ε).

Indeed pa/(0.98l)<40/ε dominates each exponential, including
pa(9/16)/(0.8l). Use coth u≤1+1/u at the two retained damping
fractions. For each H(d,k) the prefactor is then below
200 ε^(−3/2) and P_*<10¹⁵ is less than exp(40/ε).

The absolute version of the E75 trace estimate applies to the
whole bin including r=n by the same proof on a closed lower
endpoint. Integrate in dy/y on 2≤y≤4 to bound the sum of
|b_r| times the integrals of |K_{ir}(py)| by

    12 log(2) M_θ √(1+n) exp(−θn).

To bound an individual integral from below, use the
[connection formula](https://dlmf.nist.gov/10.27.E4),
[power series](https://dlmf.nist.gov/10.25.E2) and
[gamma modulus](https://dlmf.nist.gov/5.4.E3).
For z=py, K_{ir}(z) is π/sinh(πr) times the imaginary part
of I_{−ir}(z). In units of √(π/(r sinh πr)) the leading term
is a sine of frequency r in log y with a constant phase. Its
absolute additive error is ≤exp(z²/(4r))−1<0.002 because every
factor |k−ir| in the normalized series denominator is at least r.
The integral of the absolute sine over this log interval is
at least 2 log(2)/π−2/r by counting full periods of |sin|.
Hence the integral of |K| is at least

    0.3 √(2π/(n+1)) exp(−π(n+1)/2).

Combining the two estimates and using εn=40/ε proves (1).
No lower bound at a single oscillatory Bessel value is used.

For r≥n put A=10√n, k=1001. Retaining factors through floor(A)
in G and using |sinc x|≤min(1,1/|x|) gives

    log G(r) ≤ −4 Σ_{j=k}^{floor(A)} log(A/j)
             ≤ −4 [ A−k−k log(A/k) ].

Zeros of G are harmless. Write L(n) for this last bound plus
the log of the right side of (1). Then
nL′(n)=3+√(40n)−2(A−k)<−2 for n≥N and is decreasing.
The total absolute tail from N onward is therefore at most
(1+N) exp(L(N))<10⁻²⁹³. It is uniform in translation c. This
bounds the omitted spectral sum, independently of the looser
intervals for the arithmetic density.

## Recovering the local density

Write k_z(v)=exp(−z cosh v), z=py. From E73 the first
coefficient of C divided by √y integrates k_z(v) against a
signed measure μ on v≥0. Its continuous density is

    d(v)=m_1(h+v)+m_1(|h−v|)−m_2(v).

There are no other contributions on 0≤v≤0.8, since
2 cosh(0.8)<g and cosh(h+0.8)<g. For 0≤v≤0.95 we still
have cosh(h+0.95)<g. Here the only other possible term
is a positive spin-two primary measure. Θ cancels exactly
and the vacuum was removed before applying the operators.

Apply the real wave at time w to C with zero initial velocity.
By the shift identity and spectral theorem, its first coefficient
divided by √y is

    ∫ [k_z(v−w)+k_z(v+w)] dμ(v)/2
      = Σ_r b_r K_{ir}(z) cos(rw).

This uses half of U_w in the E73 conventions. Local wave
uniqueness applies on the spin-one cylinder, as for B. At fixed
z the sum converges absolutely and uniformly in real w by (1)
and |K_{ir}(z)|≤exp(−r)K₀(z cos 1), obtained by moving the
full-line contour by i. Average at w=c+U and divide by K₀(z).
Each spectral term now contains G(r). Its absolute sum is
dominated independently of z by (1) and the filter bound.
As z→∞ each K_{ir}(z)/K₀(z) tends to one.

On the measure side k_z/(2K₀(z)) is an even probability
density on the line concentrating at zero. The two reflected
contributions give d(|w|) in the limit even at w=0. This
convergence for the continuum is uniform on compact w intervals.
Outside a compact interval in v containing all relevant |w|
with positive clearance δ, the kernels are bounded for z≥1
by exp(−(z−1)cosh δ) times exp(−exp(−|w|) cosh v). The latter
has a finite absolute integral by thermal convergence, and the
first factor beats K₀(z). Use uniform continuity on the compact
remainder. For the first two translations there is positive
clearance to all possible primary atoms. For the last translation
we can drop the nonnegative spin-two term and still have positive
clearance to any spin-one atom. Thus

    Σ_r b_r G(r) cos(cr) = E d(|c+U|)     for c=0 and 0.60,
    Σ_r b_r G(r) cos(cr) ≥ E d(|c+U|)     for c=0.75.

These comparisons do not assert convergence after simply setting
G=1. The [isolated referee](einstein_local_wave_referee_20261226.txt)
was given (1) and the local density assumption through 0.81.
They independently derived the translation identity and the first
two equalities, with a looser but sufficient absolute tail. The
unit-bin estimate, specific arithmetic bounds and positive
extension are lead work.

## Validating the numerical inequalities

The moment generating function of a uniform on [−a,a] is at
most exp(a²s²/6), by comparing the power series for sinh(as)/(as).
The variance proxy for U is bounded by
V=2×10000/(9×1000³) by integral comparison. The Chernoff bound gives
Pr(|U|>0.012)≤2 exp(−0.012²/(2V)). The checker evaluates d
including the E74 envelope over intervals of width 0.0001 in
each central region, then 0.001 over its full possible support.
It charges the two-sided probability bound times the maximum
absolute outer envelope, retaining at least the complementary
probability at the positive inner lower bound. The proof for the
finite sums includes the frequency error on each side. No random
draws are involved. The translations were selected after looking
at the shape of the arithmetic density.

After the quota check run in the bootstrap environment

    python scripts/einstein_local_wave.py
    python -m unittest tests/test_einstein_{window,local_wave}.py

The regression uses E72 energy variables at five interior points
and checks that the last interval can no longer give a two-sided
answer. The finite bound is a target, not a proposed efficient
way to compute every mode to 131072. The E75 windows need much
smaller cutoffs. Use both as necessary tests of a future analytic
construction.

## Corollary · A test of integer counts in a specific band

The same filters turn the one-sided comparison into a conditional
count formula. Write

    v₂=arcosh(g/2) ≈ 0.841019,   v₁=arcosh(g)−h ≈ 0.976772.

Only the spin-two primary measure can contribute on [v₂,v₁).
This covers 11/4≤t<2 cosh(v₁)≈3.032393, or
8≤Δ<8.282393… . Fix v₂≤a≤b<v₁, including a=b if desired.
For integer k≥1000 replace j>1000 by j>k in the uniform sum,
giving density ρ_k and transform G_k. Its support is in
[−s_k,s_k] with s_k=200/k. Its density is continuous since
the first two uniforms already convolve to a continuous compact
density. Put I_k=[a−s_k,b+s_k]. Then the total multiplicity
over **both** signed spins at a≤arcosh(t/2)≤b is

    lim_{k→∞} 2 [
        Σ_{r<k²} b_r G_k(r) ∫_{I_k} cos(rc) dc
         − ∫_{I_k} E d(|c+U_k|) dc
    ].                                                     (2)

In particular this limit must be a nonnegative integer. The
factor two undoes the parity average. It does not count the two
rapidity branches twice.

To see this, translate the wave as above. For sufficiently large
k the filter sees only v in (0,v₁), with positive clearance
from both endpoints. Beyond the smooth d contribution the
limit is the convolution of ρ_k with the spin-two atoms there.
This follows by applying the approximate identity to the
continuous ρ_k at each of the locally finite atoms. The
reflected kernel has no support there in the limit. The
far-field error vanishes by the same thermal estimate. On
integration in c each atom in [a,b] has weight one, including
an atom exactly on either boundary. Each outside
[a−2s_k,b+2s_k] has weight zero. By local finiteness there
are eventually no further atoms in the shrinking margins.

The growing cutoff is controlled. For n≥k² one has
10√n/(k+1)>9. The earlier log-product estimate with k+1 as
first index gives log G_k(r)≤−25√n on each such bin because
40[1−(1+log 9)/9]>25. Combining with (1), the omitted
absolute sum is at most 10¹² Σ_{n≥k²} n³ exp(−12√n),
which tends to zero even before integration. No rate for the
nearest exterior atom is assumed. At finite k the same
calculation with the expanded interval gives an upper bound
after adding the frequency budget. Shrinking the interval
instead gives a lower bound, using an empty interval if needed
and requiring the same clearance from zero and v₁.

This corollary is a lead deduction from the translated test.
It makes integrality accessible in a measured range if the
spectral amplitudes become available. No amplitude list or
actual count has been inferred. The interval is inside the
toy modular problem and has no direct observational energy scale.
