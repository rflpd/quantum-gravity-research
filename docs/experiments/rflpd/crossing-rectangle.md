# Can a finite grid miss a large crossing error between its nodes?

## Question and assumptions

For the [first milestone](../../project_einstein.md), suppose we could
fit both real and imaginary parts of modular crossing on a finite grid.
How small must the error be at *every point* of a two-dimensional region?
Could a finite search at successive resolutions in principle detect
nonexistence, even with unrestricted real energies?

Use cL=cR=64, the Virasoro vacuum once and no other chiral primaries.
Put p=2π, a=21/4, t=Δ−a, g=11/4. Each primary copy has signed integer
spin J and t≥max(g,|J|). Both boundaries are included. The spectrum is
locally finite with positive integer multiplicities. Use

    P(x,y) = Σ exp(−pyt + ipxJ)
    V(x,y) = exp(pay) (1−exp(−py+ipx)) (1−exp(−py−ipx))
    H = P + V
    D(x,y) = [H(x,y) − H(−x/d,y/d)/√d] / 2⁴⁴,   d=x²+y².

A full solution has convergence at every y>0 and D=0 everywhere.
Integer spin gives periodicity. We impose no symmetry under J→−J.

## What I tried

Use a rectangle around the self-dual point, |x|≤.10 and .95≤y≤1.05.
In each coordinate use the n roots cos((2k+1)π/(2n)), 0≤k<n,
scaled to its interval. The grid is their Cartesian product.

**Interpolation claim.** Suppose P(0,.75)≤2⁶⁷ and |D|≤δ on the grid.
Let L=ceil(√(2n−1)) and B(ρ)=4·2²⁵ ρ^(1−n)/(ρ−1). Then

    sup_rectangle |D| ≤ B(4) + L B(5) + L² δ.                 (1)

Here |D| denotes the complex modulus. The same right side bounds
|H(x,y) − H(−x/d,y/d)/√d| / H(0,y), since
V(0,.95)>2⁴⁴ and V(0,y) increases. This implication only needs the
heat cap and support, so it also applies to positive real weights.

**Proof.** Write u=y−ix and v=y+ix. A primary term has exponent
−p[(t+J)u+(t−J)v]/2. S replaces the two arguments by 1/u and 1/v,
with prefactor 1/(√u √v) on the branches positive for positive
arguments. Continue one coordinate at a time, keeping the other real.

A Bernstein ellipse of parameter ρ has semiaxes (ρ±1/ρ)/2 before
scaling. For either u or v the following bounds include the interior.

| Variable continued | ρ | Real part | Absolute imaginary part at most |
|---|---:|---:|---:|
| x | 4 | [.7625,1.2375] | .2125 |
| y | 5 | [.87,1.13] | .22 |

In each row the reciprocal real part exceeds .75, by minimizing
s/(s²+b²) at the upper real endpoint and maximum |b|. All four
real parts lie between .75 and 4/3. Thus the primary sums converge
normally and are bounded by 2⁶⁷. Each vacuum has modulus at most
4 exp(4pa/3)<2⁶⁶. The prefactor is at most 4/3. Hence |D|<2²⁵.

On each ellipse the degree-k Chebyshev coefficient, k≥1, is bounded
by 2·2²⁵ ρ^(−k). This follows by writing the polynomial argument as
(w+1/w)/2 and bounding the Laurent coefficient on |w|=ρ. At root
nodes any higher cosine mode aliases to a lower mode up to sign or
vanishes. Its interpolation therefore has sup norm ≤1. Twice the
sum of the coefficient tail gives B(ρ). By discrete cosine
orthogonality the normalized basis is 1, √2 T₁, …, √2 T_{n−1}
under the mean over nodes. Its evaluation vector has norm ≤√(2n−1).
Cauchy–Schwarz bounds the interpolation operator by L also for
complex data. Write D−IₓIᵧD=(D−IₓD)+Iₓ(D−IᵧD), then bound IₓIᵧD
from the grid. This proves (1) without simultaneous complex continuation.

## First verdict and evidence

For δ=2²⁹/4ⁿ the following are strict upper bounds conditional on
the hypotheses. These numbers describe a required fit quality.
No candidate spectrum is asserted to attain it.

| n | Grid points | Maximum relative error below |
|---:|---:|---:|
| 24 | 576 | 9.42 × 10⁻⁵ |
| 32 | 1024 | 1.88 × 10⁻⁹ |
| 40 | 1600 | 3.62 × 10⁻¹⁴ |

**Finite alternative.** The following test passes at every n≥2 if a
full spectrum exists. Conversely, passing at unbounded n suffices.
In particular, failure at even one resolution rules out the spectrum
only if every allowed population at that resolution has been excluded.

1. Let h=4^(−n). Allow t on the h lattice through 2n, spins as above
   and at most 2^(66+14n) copies in total. Enumerate the finite
   set of nonnegative integer count vectors.
2. At b=.75 and b=1/m for 2≤m≤n set C(.75)=2⁶⁶ and
   C(1/m)=2m·2^(48m). Approximate each P(0,b) to absolute error
   at most 1/4. Require the approximation ≤C(b)+1/2.
3. Approximate each complex D at the grid nodes with absolute error
   ≤2²⁶h. Require its approximate modulus ≤2²⁸h. Pass if a single
   count vector passes all tests. Use rational centers with certified
   errors, comparing squared moduli exactly. Fix any deterministic
   approximation rule before searching. Rational enclosures can be
   refined to the required widths because all evaluations are finite
   elementary expressions with positive real denominators.

For necessity, scalar S and the gap give

    P(0,b) ≤ exp(pa/b) / [b − exp(−pg(1/b−b))].

For the listed b the denominator exceeds b/2. For b≤.75 the ratio
exp(−pg(1/b−b))/b increases with b by logarithmic differentiation.
At .75 the exponential is below 1/4. As pa<33<48 log 2, the stated
caps follow. Truncate at 2n. The count bound follows from
C(.75) exp(1.5pn)≤2^(66+14n). Round t **up** to the next lattice
point, keeping exact lattice points unchanged. This preserves both
gaps, the cutoff, signed spins, and the heat ceilings.

On the real rectangle both heights lie between .94 and 1.1, and
1/√d≤1.1. In each trace the discarded mass is at most
C(.75) exp(−2np·.19)≤C(.75)h. The rounding cost is at most
1.1ph C(.75), using 1−exp(−z)≤z. Thus the exact |D| is below
2²⁷h after both changes, leaving room for the numerical tolerance.

For sufficiency, passing vectors have P(0,b)≤C(b)+1 at each tested
height and |D|≤2²⁹h on the grid. Equation (1) drives the whole
rectangle error to zero. On each compact energy interval the heat cap
bounds the number of copies uniformly. Order by t with a fixed spin
tie break, pad with infinity and take a diagonal subsequence using the
one-point compactification of the closed support. Only finitely many
spins occur at bounded t. Collisions add integer counts. For any compact
region of the upper half-plane choose 1/m strictly smaller than the
minimum height of both the region and its S image. On the subsequence
with n≥m, terms above T contribute at most

    (C(1/m)+1) exp(−p(minimum height−1/m)T)

to either primary sum. To avoid cutting through an atom, take the
first K ordered slots, where K exceeds (C(1/m)+1) exp(pT/m).
Every later slot is above T. Pass to the limit in the first K slots,
then use the tail bound for all later slots, also in the limit by
positivity. Thus convergence is locally uniform at every height. The limit is real
analytic by the same argument on small complex neighborhoods using
|J|≤t. D vanishes on the rectangle and hence on the connected upper
half-plane. The vacuum is fixed throughout.

## How to reproduce or challenge it

Run from the public checkout with Python 3.

    python scripts/crossing_rectangle.py
    python -m unittest discover -s tests -p 'test_crossing_rectangle.py'

The checker uses rational arithmetic for constants and interpolation
bounds. It does not enumerate count vectors. Challenge the reciprocal
ellipse bounds, the order of the two interpolation operators, the
rounding of a state at t=|J|, or escape of large multiplicities.
A finite grid without the heat assumptions does not receive this guarantee.

## Prior exposure, assistance and credit

Agent-assisted derivation and tests for rflpd. The public
[compactness argument](../../einstein_horocycle_20261226.md) motivates
the diagonal limit. The argument above uses only the stated hypotheses.
A separate agent checked the argument and table before seeing the
checker. It shared the draft note. The review identified clarifications
to the normalization and passage to the limit, now included.
No external data or independent human verification is claimed.

## What changes next

A search can target the node tolerance or seek a certificate excluding
all finite count vectors at one resolution. Even at n=24 exhaustive
enumeration is prohibitive. A failed optimizer is inconclusive.
The test neither decides this instance here nor establishes a CFT,
a gravitational dual or a prediction for nature.
