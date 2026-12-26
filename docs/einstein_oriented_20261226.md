# Both signs of unit spin are required

26 December 2026 · E56. Under the [Project Einstein](project_einstein.md)
milestone assumptions, each of J=+1 and J=−1 must contribute at least
**560,981,058,062,066,097 primary copies** at 8≤Δ<8.25. The
[E55](einstein_mixed_20261226.md) joint lower bound remains stronger
for their sum. These are conditional statements about multiplicities.
They do not determine the first primary or establish existence of a
spectrum, a full CFT, a gravity dual or a physical effect.

## Signed certificate

Take cL=cR=64, Virasoro characters only, unit vacuum, full S and T,
local finiteness, convergence at all positive temperatures, positive
integer counts and integer signed spin. Write a=21/4, t=Δ−a,
g=11/4, p=2π, q=exp(−p). Nonvacuum support has t≥max(g,|J|).
For odd m+n use

    P_mn(t,J) = t^m T_m(J/t) L_n^(2m)(4πt)
    V(P) = Σ_{l,r=0,1} (−q)^(l+r) P(l+r−a,l−r)
    R(P,C) = V(P) + Σ_{t<C} N q^Δ P(t,J).

Full crossing gives R(P,∞)=0. The [independent derivation and
enclosures](einstein_oriented_referee_20261226.md) explain the
change from chiral to angular variables.

The [110 coefficients](../data/derived/einstein/oriented.json)
multiply 56 low rows through degree 13, 48 middle rows and six
high rows. Each group starts with the E55 even m convention
(negate m≡2 mod 4), then appends odd m in increasing order with
positive orientation. Low odd m rows use increasing even n starting
at zero. The middle odd rows have m=1,3,5 and 9−floor(m/2) rows
per m. High odd rows have m=1,3 and 2−floor(m/2) rows per m.
For index k starting at zero, use the first 2s+1+k even n modes
with s=46 or 99 shared double roots as in E55. Null the radial
polynomial at each earlier simple node and normalize its value
times t^m to one at node k. The simple nodes are g,3,4,5,…

The [lead checker](../scripts/einstein_oriented.py) certifies the
undivided polynomial at signed spins −15 to +15 through t=16,
excluding the target interval at +1. On the tail it removes each
group's square factors separately and verifies the shifted coefficients
on the full angular interval. The three tail counts were 34, 597 and 994
subintervals respectively, with 227 compact pieces. A coarse spin
grid had missed a negative pocket near J=−5, t=5.54. Refinement
through spacing 1/64 was insufficient. The final search used local
refinement to 1/1024. Only continuous enclosures authorize the result.

The weighted target polynomial increases on [g,3]. The vacuum is
5.53666092795925 × 10⁻⁵ and −P(g,1) is 0.667300410213521…
Thus exp(8p)V/(−P(g,1)) lies between 560981058062066096.19
and 560981058062066096.20. Round up for integer counts.
Reflect the polynomial by J→−J for the other sign. The vacuum
is invariant by exchanging l and r. No spectral symmetry is needed.
An isolated internal reviewer rebuilt the proof using a recurrence
and the normalization exp(−pt), giving the same ratio. The archived
standalone checker uses the repository copy of the identical input
array. This was an internal check, with no external review.

## A general comparison for the unseen tail

For d≥m+n, d odd and m+n odd, choose 4πC≥4d. Then

    R(P_0d,C) ≥ λ |R(P_mn,C)|,
    λ = |L_d(4πC)| / (C^m |L_n^(2m)(4πC)|).

Indeed, the decreasing roots α of L_d are the eigenvalues of
multiplication by x compressed to polynomials of degree below d
with weight exp(−x). The Jacobi matrix has diagonal 2i+1 and
neighbor i+1 starting at i=0, so its row sums are below 4d.
The positive roots β of L_n^(2m) are eigenvalues of the compression
to x^m times polynomials of degree below n in the same inner product.
The min-max principle gives β_i≤α_i. Append m zero roots to β.
With k=m+n, for x≥4d the ratio x^m |L_n^(2m)(x)|/|L_d(x)| is

    (d!/n!) ∏_{i=1}^k (x−β_i)/(x−α_i) ∏_{i=k+1}^d 1/(x−α_i).

Every factor is positive and nonincreasing. This includes n=0.
Since L_d is negative there and |T_m|≤1, summing the tail proves
the inequality. An internal challenge also found a Jacobi comparison.
When padding its numerator matrix to d, the determinant ratio must
be multiplied by x^(k−d). The product above retains the missing
factors for k<d.

## Two exact finite controls fail three tests

Use the E55 inclusion method with 91 even angular rows through degree
25 and the same 27 high combinations. Paired counts cancel all odd
angular rows. The two fixed groups share one first dimension. The
118 other dimensions have radius 10⁻²²⁰ and interval Newton corrections
below 8 × 10⁻²⁶⁷. Counts below Δ=22 occupy 112 and 111 stored groups
respectively, versus 103 in each previous example. The first counts
also changed, so the fits replace the low spectra.

| First Δ | Scalar copies | Combined unit spin | Max E51 score through 26 | Score at 27 |
|---|---:|---:|---:|---:|
| [8](../data/derived/einstein/oriented-88.json) | 95107136580356236882 | 78863742851262696446 | 2.58 × 10⁻¹⁰ | 1.92 × 10²⁸ |
| [8.0625](../data/derived/einstein/oriented-90.json) | 176673309192276073929 | 216542959777357059746 | 2.17 × 10⁻¹⁰ | 1.87 × 10²⁸ |

The [checker](../scripts/einstein_balance.py) replays the decimal
centers separately, checking all parent maps and integer constraints.
The following tests constrain the true spectra as well.

1. At Δ=22.5 the comparison for d=27,m=26,n=1 gives λ>0.09463.
   Use −P_0,27 − 0.09 P_26,1. Both low cores including the vacuum
   have margin above 8 × 10²¹ even allowing each retained group
   absolute dimension motion 0.0007 and relative count change 0.0007.
   The E51 tolerance is below 2,165,006. Arbitrary replacement at
   and above 22.5 cannot repair this. Additional low groups remain open.
2. The held-out real S residual at τ=1/2+3i/4 is below −6900 in
   both examples. A subsequent parity test at b=11/16 bounds even
   a partial sum. Write U(b)=Σ N exp(−p(a+bt)) and
   v(x,b)=exp(pa(b−1)) (1−2cos(px)exp(−pb)+exp(−2pb)).
   Thermal inversion and the gap give U(b)≤B(b) where

       B(b) = [v(0,1/b)/b−v(0,b)] / [1−exp(−pg(1/b−b))/b].

   Use 0<b<1 with positive denominator. For D=b²+1/4 and y=b/D,
   take A=v(−1/(2D),y)/√D−v(1/2,b). At x=1/2 the direct trace
   is U_even−U_odd. Its difference from A is at most B(y)/√D
   in magnitude. Hence U_odd≤(B(b)−A+B(y)/√D)/2<2,362,665.
   The two odd contributions below Δ=20 alone exceed 2,925,790
   and 2,928,330 respectively.
3. A further exploratory test uses the positive J=3 modulo 128
   [projector](../scripts/einstein_rank.py) including aliases.
   For Y=exp(−pt/40) its moments give Σ N Y^14 f(Y)² for a
   degree-11 polynomial. A regularized matrix suggests f. Direct
   interval evaluation bounds the sum, then divides by the minimum
   weight over 16 subintervals of 19.105≤Δ≤19.145. Reflection gives
   the other sign. Each sign separately permits fewer than
   2.914 × 10⁴⁵ copies. The examples have 3.328 and 3.349 × 10⁴⁵
   per sign. Over 12% must leave this window or be removed, even
   if every other population is free.

The latter probes were checked by the lead. The isolated sign
review did not cover the two controls or their obstructions.

## Replay

Observe AGENTS.md and the cumulative solver budget. In the bootstrap
environment use one BLAS thread and run from the checkout root.

    python -m unittest tests/test_einstein_{oriented,mixed,common,spinning}.py
    python scripts/einstein_oriented.py
    python scripts/einstein_oriented_referee.py
    python scripts/einstein_balance.py

The balance run took 124.4 seconds elapsed and 123.9 user CPU
seconds on the host. The isolated signed replay used 83.21 CPU seconds.
