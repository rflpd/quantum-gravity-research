# E63–64 · A density bound for rotating primary levels

26 December 2026. Conditional on the [first milestone assumptions](project_einstein.md).
No assertion of priority, existence, a gravity dual or empirical evidence.
Both signs count separately. Set j=|J|, a=21/4, V=(Δ−j−a)/2 and s=√V.
All counts here are of **distinct dimensions**, independent of degeneracy.

## Results

For any fixed 0≤S<T, the lower limit as integer j grows is

    liminf # {primaries by distinct Δ at J with S<s<T} / √j ≥ T−S.

On compact subintervals of s>0 the largest empty interval, including
boundary gaps, is at most (1+o(1))/√j. The [E18](einstein_spacing_20261223.md)
order estimate did not supply this constant. The coefficient one is
a guarantee. We do not know whether any full spectrum attains it.

At c=64 for **every j≥672,000,000**, the following strict bounds hold.

| s interval | Required number | Maximum on E62 nodes |
| --- | ---: | ---: |
| (0.4,0.6) | >0.194 √j | <0.182 √j |
| (0,1/√24) | >0.198 √j | — |

The second interval has 21/4<Δ−j<64/12. Its asymptotic bound
is (1/√24−o(1))√j. This is the region between the shifted and
classical rotating thresholds. The [E59](einstein_twist_20261226.md)
population bound already required exponentially many copies there.
Now the degeneracy must be distributed over at least this many
different dimensions. Neither threshold identifies individual
states as physical black holes.

The first row rules out **all** positive weights on the E62 nodes,
allowing deletions, arbitrary repairs at other spins and arbitrary
new levels outside that open interval. It also applies to E60.
The large onset is a sufficient analytic threshold. At smaller
spins we have a separate exclusion of the prescribed E62 counts.

## E63 · A finite test of the actual weights

Set p=2π, C=πa, D=√(2j/a), l=1/(2D), r=D/4. Apply the
[E59 projection](einstein_twist_20261226.md) with M=16(j+1).
It encloses the contribution from one signed spin at l,r,
including all aliases and the entire transformed primary sector.
The [replay](../scripts/einstein_coupled.py) encloses every
[E62](einstein_delay_20261226.md) node count within two of the
unrounded value for m<9 and adds the E60 absolute block tail.
This permits arbitrary rounding correlations. Relative gaps below
are (candidate minus required) divided by candidate, rounded.

| j | Relative gap | Relative radius of required interval |
| ---: | ---: | ---: |
| 1023 | +6.69052 × 10⁻⁷³ | 2.04 × 10⁻¹⁰⁷ |
| 2047 | +8.39617 × 10⁻⁸³ | 7.07 × 10⁻¹⁵¹ |
| 4095 | −7.74785 × 10⁻⁹⁸ | 1.34 × 10⁻²¹² |

The first image alone at four times the node order lies in each
required interval. This is a control for the test, with no full
spectrum attached. At 2047 an [isolated replay](einstein_coupled_referee.md)
checked the original first-image sum Q with allowed fractional
error 10⁻¹⁶⁰, using a coarser transformed bound and direct complex
summation. The entire E62 interval differs from Q by less than
3 × 10⁻²⁰¹ in those units. Previous probes at fixed temperatures
missed the error that becomes visible when r scales with √j.

## E64 · Project onto a complex temperature circle

Let μ be the measure of copies in V at J=j. For negative spin
exchange chiralities. Set

    α=p√(2a), β=p√(2a−4), L(x)=(cosh(α√x)−cosh(β√x))/√x,
    dν(V)=2L(j+V)L(V)dV,  T(B)=∫exp(−pBV)dμ,  I(B)=∫exp(−pBV)dν.

Take 0<ρ<1, K=(1+ρ)/(1−ρ), b=D/(2K)+O(1), and
B=b(1+z)/(1−z), |z|=ρ. We use K=7 or ρ=exp(−D^(−1/4)).
On the circle Re B≥b/K, |B|²/Re B≤bK, |Im B|/Re B≤K.
We claim

    |T(B)−I(B)| ≤ exp(3CD/2+o(D))                                      (1)

uniformly for either choice. For K=7, D≥16000 and
0≤b−D/14≤60/p, an explicit upper bound is
D¹⁰ exp(C(3D/2+100)).

Project the reduced torus trace at u=l−ix, w=B−l+ix over
−1/2≤x≤1/2 against exp(−ipjx) and multiply by exp(plj)=exp(CD/2).
The vacuum has no direct j coefficient. Analytic continuation to
these variables follows as in [E20](einstein_farey_20261223.md),
with compact absolute convergence in both right half-planes.
For the transformed primary sum put

    X=max(1,|u|²/Re u) ≤ D/2+1,
    Y=max(1,|w|²/Re w) ≤ bK+(bKl+K/2+1/4)/(b/K−l).

Indeed expand |B−l+ix|² and discard the nonpositive real
correction. The last extra term is o(D) and below 1 in the
explicit case. By positivity, then real crossing, the absolute
transformed primary sum is at most √(XY)[exp(C(X+Y))+P(1,1)].
This includes all spins, arbitrarily high energy and atoms on either
axis. Here P(1,1)<exp(50) by the [diagonal inequality](einstein_coupled_referee.md).
The outside root factor is at most 1/√(l(Re B−l)).
For the explicit case X+Y≤D+69 and the product of the two
root bounds is below D³. These estimates imply the required
bound for the primary term.

Extend the transformed vacuum integral to the real line. On the
omitted rays |x|≥1/2, Re(1/u)≤4l. The [independent moving-circle
check](einstein_circle_referee.md) gives a convenient absolute
bound. Write y=Re B−l. Since |1−exp(−p/w)|≤p/|w| in the right
half-plane and likewise for u, both rays together cost at most

    4√2 p² exp(CD/2+C(4l+1/y)) y^(−3/2).

This also gives absolute Fourier integrability. The transform of
√2 L at Laplace parameter pw is exp(C/w)(1−exp(−p/w))/√w by
the half-Gaussian integral. Multiply the two damped transforms
and invert the difference of the variables at j>0 to get I(B).
The convolution is continuous there by exponential domination.
This proves (1) including the explicit allowance.

## A polynomial sign test with uniform error

For an open interval (A,H) in V, allowing A=0, write
g(V)=(V−A)(H−V). Let c+σV be the chord on [A,H] of

    f(V)=log(2L(j+V)L(V)/√V).

The right endpoint factor at zero uses its continuous limit.
The function is increasing and concave. Indeed L(x)/√x is a
positive constant times two sinh(t√x)/(t√x) factors with
t=(α±β)/2. The derivative check in the [first review](einstein_laguerre_referee.md)
proves log concavity. For bounded endpoints σ=O(1) uniformly
even as their separation decreases. Also c=2CD−log D+O(1).
For the explicit intervals 0≤σ<60 and c≥2CD−log D−100.
The slope of the right log factor is at most (α²+β²)/12 at zero,
and the left costs at most α/(2√j)+1/(2j) by coth x−1/x≤1.
Use L(j+A)≥exp(α√j)/(4√(j+1)) for the intercept.

Choose b=D/(2K)+σ/p, h=pb, λ=h−σ. Put dW=√V exp(−λV)dV.
Inside [A,H] the chord lies below f. Outside, the extended chord
lies above f. The sign reversal in g gives a global lower bound

    ∫ exp(−hV) g q² dν ≥ exp(c) ∫ g q² dW                               (2)

for any real polynomial q. There is no truncation in V.

Let n be specified below, deg q≤n−2. We need a bound uniform
over **every** such polynomial. With P_k the ordinary Laguerre
polynomial, the coefficient of z^k in (T(B)−I(B))/(1−z) is

    ∫ exp(−hV) P_k(2hV) d(μ−ν).

This follows from the Laguerre generating function. On compact
subdisks the positive minimum of Re B ensures integrable
domination. Cauchy's estimate up to k=2n costs at most the
circle bound times ρ^(−2n)/(1−ρ).

Expand g(V)q(V)² in P_k(2hV). The sum of absolute coefficients
is at most poly(D) ∫ q² dW. Here are details to track even the
explicit constants. Put x=hV, Q(x)=q(x/h), N²=∫ exp(−x)Q²dx.
By orthogonality each coefficient is

    2 ∫ exp(−2x) P_k(2x) g(x/h) Q(x)² dx.

The generating function on radius k/(k+1) bounds
|exp(−x)P_k(2x)|≤e(k+1), also true at k=0.
Multiplication by x on polynomials of degree ≤n has norm at
most 4(n+1) by the three-term recurrence. Thus when H≤1, h≥1
the coefficient sum is at most
4e(2n+1)²(1+16(n+1)²)N². For any other bounded H only the
constant changes. By expanding Q in ordinary Laguerre polynomials,
exp(−x)Q²≤e²(n+1)³N². With δ=1/(2e²(n+1)³) at most half
the norm squared lies below δ. Hence

    N² ≤ 2δ^(−1/2) h^(3/2) ∫ q² dW

since λ≤h. These steps also appear in the [independent
derivation](einstein_laguerre_referee.md). In particular the
coefficient sum is below D²⁰ ∫ q² dW for the explicit parameters.

Write τ=log(1/ρ). For the moving circle take
n=floor((1−ε)CD/(4τ)) with any fixed 0<ε<1. By (1) the total
transfer error from μ−ν is at most

    exp(c) exp(−εCD/2+o(D)) ∫ q² dW.                                   (3)

For K=7 use ρ=3/4, n=floor(14D). The second exponential can
be replaced by exp(−735) throughout D≥16000. Indeed a lower
bound on its negative log is

    (C/2−28 log(4/3))D − 100C − 100 − 60 log D.

This is increasing and exceeds 735 at the left endpoint. The
generous log allowance covers the coefficient sum, the D¹⁰
factor, 1/(1−ρ) and the loss of log D in the intercept.

## From the sign test to distinct levels

Use n-point Gaussian quadrature for W, exact through degree 2n−1.
The nodes V_i are the zeros of the generalized Laguerre polynomial
of parameter 1/2 at λV. Suppose M nodes have g(V_i)≥γ>0, with
γ larger than the normalized error in (3). Null q at all other
nodes. A subspace of dimension at least M−1 remains, and exactness
for gq² and q² gives ∫gq² dW≥γ∫q² dW. By (2) and (3) the
corresponding form on μ is strictly positive there away from zero.
If μ had fewer than M−1 distinct sites in (A,H), nulling q at all
of them would leave a nonzero vector with nonpositive form. This
contradicts strict positivity. Endpoint atoms have zero contribution.

In s=√V, after multiplication by s exp(−λs²/2), the polynomial
obeys the oscillator equation

    Y″ + [λ(4n+3)−λ²s²]Y = 0.

This follows by substitution in the Laguerre equation. Between
S and T the count of roots is at least

    (T−S) √(λ(4n+3)−λ²T²)/π − 1

when the radicand is positive. For a lower frequency bound ω,
the angle of (Y′/ω,Y) advances at rate at least ω. Using the
upper frequency bound instead gives the reverse estimate with +1.
Keep the term λ²T². Dropping it at fixed ρ was an error in the
first review. Keeping it gives a relative loss at most
λT²/(4n+3), which tends to zero as ρ→1 after the fixed-circle limit.

On the moving circle this relative loss is already o(1) at any
fixed T. Since Kτ→2,

    4λn / (π²j) → 1−ε.

First trim a fixed small distance from both ends so γ is bounded
below. Divide the node count minus one by √j. Take the liminf,
then let the trimming and ε decrease to zero. This proves the
density statement including S=0.

For the interior gap assertion take any interval of length
(1+η)/√j inside a fixed compact subset of s>0. Choose ε small
enough that 1/√(1−ε)<1+η/2. Start with the same n,λ and take
the first two consecutive nodes at or after the left endpoint.
They lie within O(1/√j) of it and their separation is at most
(1+η/2)/√j by the frequency bound. Rescale λ by 1+O(1/√j)
to center this pair in the interval, since all s nodes scale
as λ^(−1/2) and the center stays away from zero. This changes
b by o(1) so (1)–(3) still apply. Both nodes have g bounded
below by a positive constant times 1/j. Taking M=2 forces an
actual level strictly inside the interval. All constants can be
chosen uniformly on the stated compact set.

## Finite onset and the support comparison

Take K=7 and trim 0.001 in s from each end of each tabulated
interval. Then g≥10⁻¹² at the retained nodes. Using λ=pD/14
and 4n+3≥56D−1, the number of distinct sites divided by √j
is at least

    (T−S−0.002) √[(56−1/D−pT²/14)p/14] / (π√(a/2)) − 2/√j.

This increases with D. For E62 only the first cell contributes
in (0.4,0.6). The Gauss–Legendre order N is at most 32+√(2j).
Write 2s−1=cos θ. The Legendre equation for √sinθ P_N(cosθ)
has squared frequency (N+1/2)²+1/(4sin²θ)≤(N+1)² here.
The interval has angular length 2 arcsin(0.2). Its node count
is at most 1+(33+√(2j))2 arcsin(0.2)/π. After division by √j
this decreases with D. The [constant checks](../scripts/einstein_laguerre.py)
give 0.194657 and 0.198967 as rounded-down lower estimates and
0.181488 as a rounded-up ceiling. The angular bound alone also
shows the proposed limiting density is insufficient.

## Replay and review scope

Use AGENTS.md and the bootstrap environment. The finite spin
probe, independent replay at 2047 and constant checks are separate.

    export OPENBLAS_NUM_THREADS=1
    python scripts/einstein_coupled.py
    python -I scripts/einstein_coupled_referee.py
    python scripts/einstein_laguerre.py
    python -m unittest tests/test_einstein_{coupled,delay,packet,strip}.py

Three isolated internal reviews covered the reserved spin interval,
the Laguerre transfer and the moving-circle estimate respectively.
The root-count correction, gap argument, explicit threshold and
model application are lead work. No external review. A next
construction needs adequate support even between successive unit
cells, with a quadrature error controlled at growing complex B.
Passing these necessary tests alone would leave modular existence open.
