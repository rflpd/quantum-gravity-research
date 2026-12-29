# A spectrum passes 6,400 crossing samples and still needs low-energy changes

## Question and assumptions

How convincing is excellent agreement in a whole neighborhood of the
self-dual point? The [finite rectangle test](https://github.com/rflpd/quantum-gravity-research/blob/5769954bdc8747ee9cbc216233c70ee144155243/docs/experiments/rflpd/crossing-rectangle.md)
gives an explicit way to check. Here is a positive integer example
and a proof that even arbitrary additional states cannot complete it
if enough of its low population is kept.

Use the [first milestone](../../project_einstein.md), with cL=cR=64,
one Virasoro vacuum, t=Δ−21/4, p=2π, integer signed J and
t≥max(g,|J|) for primaries, g=11/4. A full solution has locally finite
positive integer counts and converges at every y>0. Each copy contributes
exp(−pyt+ipxJ). Include the four vacuum terms at
(t,J)=(r+s−21/4,r−s) with weight (−1)^(r+s) for r,s in {0,1}.
Write H for this total, P for the primary part, and

    d = x²+y²
    D = (H(x,y) − H(−x/d,y/d)/√d) / 2⁴⁴.

A modular spectrum must have D=0. A solution need not be spin symmetric.

## What I tried

I used the public [odd derivative basis](../../einstein_jet_20261226.md)
to search for an entirely new example. In the public
[search code](../../../scripts/einstein_first_search.py) use column
with extras off, blocks (m,55−m) for even m from 0 through 54, and
Δ=t+21/4. These give 406 rows. For discovery, sample t=e/24 with
66≤e<1440, requiring divisibility by 2, 4, 8 or 12 on successive
ranges split at e=240,480,768. For each 0≤J≤min(floor(t),55)
nudge t up by 0.00001 if it equals J or g. Scale primary columns
by exp(π[√(21(t+J))+√(21(t−J))−2Δ]). Use the vacuum combination
at Δ=0,1,2 with weights 1,−2 exp(−p),exp(−2p) and spins 0,1,0.
Condition by repeating a singular value decomposition and changing
the row basis in high precision. Minimize the sum of nonnegative
scaled weights subject to the equalities.

Capping spin at 26 failed on two trial meshes. Extending the spin
range produced a basis using spin 27. This is a search observation.
There is no proof here that spin 27 is required. Solve again on the
selected columns, convert weights to counts by undoing exp(−pΔ),
round to even integers, and apply three Newton steps in the energies
at fixed counts. Round t up to multiples of 4⁻⁸⁰. Verification starts
from this exact data and does not assume the optimization or Newton
steps solved any equation exactly.

## First verdict and evidence

| Test | Certified result |
|---|---|
| Number of (t, absolute spin) groups | 406 |
| Largest fraction of the specified primary heat caps through n=82 | <0.276 |
| Maximum absolute D over 80 × 80 nodes | <4.75 × 10⁻⁴¹ |
| Uniform relative defect on the rectangle | <8.16 × 10⁻³⁹ |
| Same population at 82 × 82, first node | Fails even allowing numerical error |
| Scalar y=1/2, x=0 | Direct trace about 2.7971% below its S prediction |

Take x=cos((2i+1)π/(2n))/10 and y=1+cos((2j+1)π/(2n))/20
for 0≤i,j<n. Each n=80 tick is already on the n=82 grid of
**energies**, with tick multiplied by 16. The angular and height
nodes change. For U=2²⁶/4ⁿ the acceptance threshold is 4U, with
allowed numerical error U. At n=80 the largest exact modulus is
below 1.033U. At n=82 one exact modulus exceeds 5.86U.
The numerical allowances cannot reverse the results. The copy cap,
cutoffs and scalar heat checks are included.

For |x|≤.1 and .95≤y≤1.05 use equation (1) of the linked proof
with the actual upper bound on |D|. In detail, take L=13,
B(ρ)=4·2²⁵ ρ^(1−80)/(ρ−1) and evaluate
B(4)+L B(5)+L²·4.75·10⁻⁴¹. The relative denominator is H(0,y).
For the separate half-height test the denominator is 2H(0,2).

### Why the missing states cannot just be added

Let ε=10⁻⁹. Consider the 186 groups with center t<15.5, or Δ<20.75.
Suppose a full solution retained at least (1−ε) of each group's
multiplicity at the same **absolute** spin within ε of its t.
Copies allocated to distinct groups must be disjoint. Allow arbitrary
splitting, sign choices and additional states anywhere on the allowed
support. We show a contradiction.

Average the hypothetical solution with its spin reflection. Select
exactly the fraction 1−ε from each group as a symmetric submeasure.
Using fractional mass is legitimate because the remaining measure
is still positive. Write B for the selected trace plus the vacuum
and Q for all remaining primaries. The derivative of scalar S at
y=1 gives the following upper bound on Q(0,1), with the signed sum
taken over B.

    C = −Σ w (2pt−1) exp(−pt) / (2pg−1).

Here and below an interval upper endpoint is sufficient. Bound Q(0,h) by

    A(h) = C exp(−pg(h−1))                           for h≥1,
    A(h) = [B(0,1/h)+A(1/h)]/h − B(0,h)            for h<1.

The first line uses the gap and the second uses scalar S. To handle
intervals straddling unity one can lower h first by monotonicity of Q.
Absolute angular heat of Q is bounded by its scalar heat.

At each y=(29+k)/100 for 0≤k≤56, average the S equality at
x=i/96, −48≤i<48, against cos(2π·5x). The checker combines ±i and
uses +48 for the single endpoint by reflection symmetry. This corrects
the original written range of 0≤i<96. The direct trace is periodic,
but individual reflected terms for a partial population need not be.
The numerical bounds below use the centered range throughout.
In a symmetric population this
selects the signed residue +5 modulo 96, including all aliases.
Indeed the cosine projects half of the two residues +5 and −5, which
have equal heat. Set z=exp(−pt/100) for each state. Let v be the
[stored polynomial](../../../data/derived/einstein/rectangle80-square.json)
in ascending degree, with integer coefficients. Multiply the equalities
by the corresponding coefficients cₖ of v² and sum. On the direct
side each selected copy receives the nonnegative charge z²⁹v(z)².
The vacuum contributes zero on this side. Thus the retained groups
of absolute spin 5 alone give the lower bound K, taking half the
selected count per group.

On the reflected side compute the known contribution I and an
absolute allowance E from the unknown terms. In the sums below,
d=x²+y² depends on both indices.

    I = Σₖ cₖ Σᵢ cos(2π·5x) B(−x/d,y/d) / (96√d)
    E = Σₖ |cₖ| Σᵢ A(y/d) / (96√d).

Hence K≤I+E is necessary. The checker encloses each selected
energy by an interval. A bound on each per-copy contribution on
that interval holds for any split distribution after multiplying
by its selected mass. The direct charge is evaluated as a square
before enclosing its value. Rounding outward at 150 decimal digits
gives **K−I−E > 5 × 10⁸⁶** in the stored polynomial's normalization.
The sign carries the conclusion. The size can change under rescaling.
This excludes the whole stated neighborhood. It leaves other low
populations open.

The polynomial came from a search for a negative quadratic form
on projected thermal moments after subtracting a trial low population.
The explicit inequality above is checked independently of that search.

## How to reproduce or challenge it

Use Python 3 with python-flint (tested with 0.9.0). Run from the root.

    python scripts/einstein_rectangle80.py
    python -m unittest discover -s tests -p 'test_einstein_rectangle80.py'

For an optional numerical reconstruction with NumPy and SciPy, run
`python scripts/einstein_rectangle80_rebuild.py`. This recovers only
the coarse support indices and spins from the packet and checks that
the square solve and energy corrections reproduce every tick and count.
It uses the selected basis, so it does not test the optimizer's choice.

The [population](../../../data/derived/einstein/rectangle80.json) rows
give the integer tick in units 4⁻⁸⁰, absolute spin and total count.
Nonzero spins split evenly in the example. The checker uses the
x-reflection symmetry to evaluate 3,200 nodes for the 6,400-node
claim. Try the other half, separate the signs, or reconstruct the
four vacuum terms without combining them. A particularly useful
challenge is to bound the reflected residual without the scalar
derivative, or find a different polynomial that needs fewer low groups.

## Prior exposure, assistance and credit

Agent-assisted research for rflpd using the linked public definitions.
A second agent working from the population and test definition checked
the 80 and 82 results independently. It also found an obstruction for
the fixed prefix t<24 with residue 3 at y=.49. This separate check
does not by itself establish the stronger neighborhood result.
A third agent received the polynomial and the stronger claim. It
recorded its verdict before seeing the reference code. It independently
enclosed the 186 centers using nearby twelfths, enlarged the displacement
allowance and verified the contradiction with 50-digit mpmath intervals.
No external dataset or human endorsement is claimed.

## What changes next

Use the positive square as a constraint on the next population search.
A useful successor must change the low spectrum and pass checks far
from the fitted region. Finite consistency at one resolution cannot
establish the full modular spectrum, a CFT or a gravitational theory.
