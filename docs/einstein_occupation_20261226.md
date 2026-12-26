# Required and forbidden primary counts

26 December 2026 · [Project Einstein](project_einstein.md), E121–122

For the milestone spectrum, the number of nonvacuum Virasoro primaries
with **9.01 < Δ < 9.99 exceeds 3.83·10²³**. Counts include multiplicity.
Hence a modular completion cannot place all primary dimensions on integers,
even if it has arbitrarily many primaries elsewhere. Separately, the count
on **8.25 ≤ Δ ≤ 8.70 is less than 2.719·10²²**. This latter test rejects
the proposed [E119 control](einstein_overlap_20261226.md) regardless of
how all other energies are changed, if just one offending mass is retained.

These are necessary conditions. The milestone requires integer counts and
allows noninteger dimensions. It stays open. The derivation uses thermal
S alone, so the bounds also hold for positive continuous primary measures
with the same thermal equation. They do not depend on the E28 construction.

## Thermal identity and sign test

Take cL=cR=64, a unique Virasoro vacuum, no additional currents or
other character subtractions, g=11/4, u=−21/4, t=Δ+u≥g, p=2π. Use the
positive primary measure μ, summing every spin with its multiplicity,
thermally finite at every positive height. Strip descendants. Under
inversion the function √y times the sum of exponentials exp(−pyt)
including the four vacuum terms is invariant. Vacuum locations are
u,u+1,u+1,u+2 with signs +,−,−,+. Substitute y=(1+x)/(1−x) and divide by
√(1−x²). The result is even in x. Each summand has coefficients
exp(−pt) L_n(2pt) by expansion of exp(−2pt x/(1−x))/(1−x).
Coefficient extraction commutes with integration on a small circle
where Re y>1/2 by the convergent trace at 1/2.

For any linear combination P of odd-index Laguerre polynomials at 2pt,

    V(P) = P(u) − 2 exp(−p) P(u+1) + exp(−2p) P(u+2)
    0 = V(P) + ∫ P(t) exp(−p(t−u)) dμ(t).

Use the high precision [nodes](../data/derived/modular-bootstrap/high-p100.json)
as exact decimal inputs. No assumption on their optimality is needed.
The [interpolation routine](../scripts/einstein_band.py) sets the highest
Laguerre coefficient to −1, specifies each root and repeats the derivative
condition for every double root. A validated square solve determines the
other coefficients. The exact interpolation equations justify polynomial
division. Interval remainders containing zero only check consistency.
The quotient is strictly positive on the entire shifted half-line via
positive transformed coefficients on finite subintervals and a positive
shifted power expansion to infinity. This accounts for every energy,
including every root. No extrapolation from sampled signs is used.

## E121 · Closed intervals

Normalize each E15 polynomial to one at g. Write H for the normalized
order-100 polynomial with the last 49 nodes doubled and F for the one
with the same roots and an extra simple zero at 3. Then H≥0, F≤0 on
[3,∞), since the original F before normalization is negative at g.
On [g,3], dividing H−F by t−g gives a strictly positive polynomial,
checked by the same positive coefficient transform. Thus

    G(t) = (H(t)−F(t)) exp(−p(t−g)) ≥ 0,
    ∫ G dμ = −exp(8p) V(H−F) < 9.458·10¹⁹.

The polynomial p(H−F)−(H−F)' is strictly positive on [3,4] and G(4)>0.
For every 3≤b≤4 divide the integral by G(b) to bound μ([3,b]). The
[checker](../scripts/einstein_cell_ceiling.py) certifies all 20 cell
endpoints. At b=3.45 the integer upper bound
is 27,183,706,214,896,159,262,007 by rounding down.
At b=3.40 the upper bound is 1.691·10²². The [independent check](../scripts/review/e121/FIRST_VERDICT.md)
uses a separate recurrence, normalization, inverse defect and sign test.

E119's scalar mass in (3.40,3.45] exceeds 6.67·10²². Its combined spin
±1 mass in (3.35,3.40] exceeds 2.38·10²². Either one alone exceeds the
corresponding all-spin ceiling. This is independent of the negative
densities observed elsewhere in that example.

## E122 · Open intervals

Replace the first two entries of each order-P node list by two
prescribed simple roots l,r. Keep the remaining P/2−2 nodes as double
roots. In the last two rows below also prescribe a simple root at g.
There are respectively P−1 or P odd Laguerre terms. The sign factor
on t≥g is (t−l)(t−r) times the optional (t−g) and squares. Thus the
only negative contributions lie strictly inside (l,r). A positive
vacuum forces μ((l,r))≥1/M, with

    M ≥ sup_{l≤t≤r} [−P(t) exp(−p(t−u))/V(P)].

The [checker](../scripts/einstein_occupation.py) maps t affinely to
[−1,1] before evaluating the polynomial and exponential on 1024 closed
interval balls covering this range. It uses the largest upper endpoint.
States exactly at either window edge cannot contribute to this lower
bound. Both signs of spin count separately.

| Order | Open interval in t | Open interval in Δ | Strict count floor |
|---|---|---|---:|
| 60 | (2.75,3.95) | (8,9.2) | 1.32·10²⁰ |
| 60 | (2.8,4) | (8.05,9.25) | 2.05·10²⁰ |
| 60 | (3,4.3) | (8.25,9.55) | 2.55·10²⁰ |
| 60 | (3,4.5) | (8.25,9.75) | 3.38·10²¹ |
| 100 | (3.75,4.75) | (9,10) | 4.81·10²³ |
| 100 | (3.76,4.74) | (9.01,9.99) | 3.83·10²³ |

The windows overlap. Their floors cannot be added. The two-root
order-60 trial at (3,4.2) failed the vacuum sign. The extra root
at g makes the lowest allowed population invisible to the test.
With this root the smaller window (3.8,4.7) still failed the vacuum
sign for orders 60, 80 and 100. This does not establish feasibility
with that window empty. Increasing order did not uniformly help.

Under the additional shifted twist condition, |J|≤t, the final row
requires this population among |J|=0,…,4. No distribution among those
spins follows. It says nothing by itself about a horizon, operator
products, bulk dynamics or quantum gravity in nature.

## Independent improvement and replay

The [E122 referee](../scripts/review/e122/FIRST_VERDICT.md) constructed
the final polynomial independently by recurrence from the shared nodes.
After dividing out the specified roots, all 101 coefficients of the
quotient shifted to g are positive. The derivative polynomial
D=P'−pP changes sign once in the interval, proved by a change of
variable to the positive half-line and Descartes' rule. The most negative
response occurs at t≈3.873337985059350197. The lead replay encloses the
same extremum in a fixed interval of radius 10⁻⁴⁸ around the referee's
printed center. Positive coefficient tests prove D negative to its left
and positive to its right throughout the target window. Direct interval
evaluation on the small remaining box gives the same rounding.

Both calculations put the ratio for this functional strictly between
386092497315645051420887 and 386092497315645051420888. Thus an integer
spectrum must contain **at least 386,092,497,315,645,051,420,888**
primaries counted with multiplicity there. This is a lower bound with
no claim that the value is achievable. A continuous measure does not
permit rounding up. E121 and E122 have had internal challenge only.
There is no external replication or priority claim.

From the root in the pinned bootstrap environment, use the AGENTS.md
quota guard and watcher, assertions enabled. The first five Python
commands check the universal statements without the spin tables.

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_cell_ceiling.py --universal-only
python scripts/review/e121/review.py
python scripts/einstein_occupation.py
python scripts/review/e122/review.py
python scripts/einstein_band.py
python scripts/einstein_cell_ceiling.py
python -m unittest tests/test_einstein_{occupation,spin_cost,edge_floor,anchor,repair,signed_gap,theta_tail,cusp}.py
```

## Interpretation and verification record

With the milestone twist restriction there are at most nine signed
integer spin sectors here. At least one therefore contains at least
42,899,166,368,405,005,713,432 copies. The log of the total primary
count in this finite window exceeds 54.31 in natural units. This is
a statement about the size of a hypothetical subspace. Identifying
it with black-hole entropy would require a bulk interpretation and
control of which states and descendants contribute. The thermal
calculation does not fix a particular spin, supply operator products
or predict a measured black-hole population.

The lead ran 43 targeted tests. A clean Git archive with host Python
site initialization disabled and the host bootstrap dependencies
reproduced the E118 and E120 costs, E121 comparison, E122 lower
bounds and separate E122 replay. This checks the tracked inputs
on the same host. No external replication, VM or release.
