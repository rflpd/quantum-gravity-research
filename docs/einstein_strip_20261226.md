# The old search grid misses a compulsory population

26 December 2026 · E58 · [Project Einstein](project_einstein.md)

**Decision.** Retire the [E57](einstein_chiral_20261226.md) grid
as a candidate for simultaneous coverage of the shared chiral
budgets. There is an exact obstruction. Extending the grid by
one offset admits a positive real fit. With a further interior
point and movable energies, positive integer counts also work.
The new examples fail an unused modular equation. Full existence
remains open.

## Required interval

Keep the frozen hypotheses of [E57](einstein_prefix_20261226.md).
For either orientation write J for the corresponding signed spin,
x=t+J, y=t−J, and W=exp(−π(lx+ry)). The primary trace P(l,r)
is the sum of W over primary copies. Set l=7/40, r=9/4 and

    D = V(1/l,1/r)/√(lr)−V(l,r).

Here V is the reduced vacuum and U is the [E57 upper bound](einstein_chiral_20261226.md#universal-ceilings)
on P. The one S equation at (l,r) requires P(l,r)≥D because its
dual primary contributions are nonnegative. Bound the cost of
all contributions outside the target by the following four terms.

| Region removed | Maximum contribution |
|---|---|
| y≤1 | exp(π/4) U(l,5/2) |
| y≥7/2 | exp(−7π/2) U(l,5/4) |
| 1<y<7/2 and J≤44 | exp(π(6/25−l)(88+7/2)) U(6/25,r) |
| 1<y<7/2 and J≥130 | exp(−π(l−7/50)261) U(7/50,r) |

These follow by comparing kernels term by term. The last two
use x=2J+y. The [lead checker](../scripts/einstein_strip.py)
subtracts all four from D and leaves more than 9.96 × 10⁴¹.
Each remaining copy has x>91, y>1 and weight below exp(−π(91l+r)).
Thus in each orientation there are more than **6.25 × 10⁶⁶**
copies with 45≤J≤129 and 1<t−J<7/2. For opposite orientation
swap chiral arguments. No equality between signs is needed.

This proof uses only one S equality and four trace ceilings in
each orientation, plus positivity and support. All are included
in the tests below. On the old grid at t≥45, j=|J| is either
floor(t), floor(t)−1, or at most 3 floor(t)/4. At t>48 the energy
is an integer. At 45≤t≤48, half-integer grid energies also occur.
For these, j=floor(t)−1 can in fact give y=1.5. This endpoint
detail matters to the grid conclusion.

**Correction to the initial grid diagnosis.** The actual grid
contains (t,j)=(46.5,45) and (47.5,46) in this first region.
Tighten the region to **48≤J≤129**. Replace 88 by 94 in the
third cost above and 91 by 97 in the final count exponent.
The remaining weight exceeds 4.04 × 10⁴¹ and the count now
exceeds **6.87 × 10⁶⁷** per sign. This region is empty in the
old grid. Indeed t>49 for any target copy, hence t is integral.
The two largest spin choices give y=0,1, and all others have
y≥t/4>7/2. This is a proof against even unbounded positive weights
on that grid. The population theorem itself covers continuous
dimensions, both spin signs and the entire infinite tail.

A fresh referee independently established the broader interval
45–129. Their [first verdict](einstein_strip_referee_20261226.md)
gave a stronger count by subtracting the four auxiliary trace
kernels simultaneously. For each spin the sum of their ratios
to W is convex in y. Include an extra M/W in the counted interval
and prove the sum exceeds one by tangents. Then every counted copy
can provide at most M towards the remaining trace. The
[baseline](../scripts/einstein_strip_baseline.py) gives more than
1.249 × 10⁷³. The [refined proof](../scripts/einstein_strip_referee.py)
bounds both orientations recursively by Hölder interpolation. It
gives more than 2.892 × 10⁷³. Both interval calculations replayed.
These strengthened counts apply to the broader interval only.

## Finite experiment

Use the [E57 search grid and equations](einstein_chiral_20261226.md#refit-and-test-an-unused-pair)
with first t=11/4 at j=0,1 and no other t below 3. For each
temperature pair in the following family, impose P(l,r)≤U(l,r).

    l = i/200, r = k/4, ik≤800
    i in 25,28,31,34,35,36,38,40,44,48,50,52,56,60,65,70,75,80,90,100
    k in 4,5,6,7,8,9,10,11,12,13,14,16

This gives 205 shared inequalities. The initial numerical search
limiting individual columns missed an aggregate excess at (0.4,1.5).
The shared version returned infeasible on the old grid. The proof
above is independent of the optimizer. Add only (t,j)=(j+2,j)
for 45≤j≤129 to the grid. In addition to normalizing each feature
vector by its Euclidean norm, take the maximum with its largest
normalized trace cost, then divide by this single scale. The first
floating point support had residual below 6 × 10⁻¹⁰ but a condition
number near 4.7 × 10⁹. The interval solve found nine negative
weights with the two extra rows at 99.999% of their ceilings.
Retain this failure as a control. To stabilize selection, for the
normalized equality columns transposed B=UΣVᵀ replace B by U
and transform the target by Σ⁻¹Vᵀ. Scale both equalities and
inequalities by 1024. Use HiGHS IPM with feasibility tolerances
10⁻¹⁰ to minimize the sum of the scaled variables.

Rebuild both [127-point supports](../data/derived/einstein/strip-nodes.json)
from grid indices 32t and j. Solve all 125 equalities plus the
two additional trace values at (7/40,5/2) and (2/5,3/2), each at
0.99999 of its ceiling. The second support has positive real
weights. All inequalities pass. This is an existence check for
these finite constraints, with no guarantee at other temperatures.

**Integer control.** Shift all exterior dimensions up by 10⁻⁷
to release any support equalities. Direct integer rounding with
two fixed low groups gave a Newton step over 180,000 in one high
dimension and was discarded. Instead add an interior group at
(t,j)=(8.5,4). Solve the same square system for its response
and subtract one quarter of the limiting response using absolute
ratios. Round to integer counts, even for paired spins. Fix both
first groups and the j=83 group. Vary the remaining 125 energies
to satisfy the original 125 equations. The [generator](../scripts/einstein_strip_generate.py)
reconstructed the [128 stored groups](../data/derived/einstein/strip-88.json)
exactly using the cached high polynomials. The checker recomputes
the high polynomials directly from the tracked inputs.

In the checker every movable center has radius 10⁻²²⁰. The interval
Jacobian includes the derivative of the full exponential. For
each real chiral or angular sample, differentiate the direct
term by multiplying by −π(l+r) and its dual by −π(l+r)/(lr+x²).
Interval Newton corrections are below 5 × 10⁻³⁰⁹. Thus a root
lies inside. The first dimension Δ=8 has 100643669458656542231
scalar copies and 72710387702925387912 paired spin-one copies (exact
counts are in the input). For both fits the least relative
slack among the 205 budgets exceeds 3.14 × 10⁻¹².

At the reserved temperatures (21/100,19/10) the real and integer
fits respectively use 0.032332061 and 0.032332048 of the ceiling.
Both S residuals divided by U are below −0.9676. This is a deficit.
It leaves open adding levels when the other equations are allowed
to readjust. [E59](einstein_twist_20261226.md) identifies a more
specific shortcoming. The integer example uses just j=83,86 in
the target range of spins and has one offset per spin there.

## Reproduction

Follow AGENTS.md and run in the bootstrap environment. The full
solve used about 124 CPU seconds. The optional generator prints
the proposed input without writing to the checkout.

    python scripts/einstein_strip.py
    python scripts/einstein_strip_baseline.py
    python scripts/einstein_strip_referee.py
    python scripts/einstein_strip_generate.py
    python -m unittest tests/test_einstein_{strip,prefix,jet,oriented}.py

**Follow-up.** The [signed projection](einstein_twist_20261226.md#where-the-held-out-signal-must-come-from)
requires 98.902% of the held-out trace in spins absent from
the integer example. It also rules out extending this example
by additions alone, despite the overall deficit.
