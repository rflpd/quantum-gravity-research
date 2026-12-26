# Excess population at high spin survives several exact finite fits

26 December 2026 · E57 · [Project Einstein](project_einstein.md)

All five E55 and E56 integer examples put far too much population
at their highest spins. Three fresh **positive real-weight** fits
satisfy seven additional equations designed to prevent this.
They all exceed an independent chiral trace ceiling by a factor
above 3,698. This exposes a failure of the chosen finite tests.
A different spectrum remains possible.

## Universal ceilings

Use the exact [milestone and normalization](einstein_prefix_20261226.md).
Remove the Virasoro descendant factors. At real chiral inverse
temperatures 0<l≤r, write F=V+P with

    V(l,r) = exp(πa(l+r))(1−exp(−2πl))(1−exp(−2πr))
    P(l,r) = Σ N exp(−π[(l+r)t−(r−l)J])
    F(l,r) = F(1/l,1/r)/√(lr).

The last step follows from analytic continuation from the physical
torus, justified by absolute thermal convergence and t≥|J|.
Since 1/l≥1/r and t+J≥0, the dual primary sum is at most P(1/r,1/r).
Let B(s) bound P(s,s). Then for either choice of sign σ,

    U(l,r) = [V(1/l,1/r)+B(1/r)]/√(lr) − V(l,r)
    count(σJ≥K, t≤T) ≤ U(l,r) exp(π[(l+r)T−(r−l)K]).

Every counted copy costs at least the corner weight. For the
opposite sign exchange l and r, using t−J≥0. This includes both
boundary equalities and assumes no parity symmetry. These cumulative
integer cuts can be imposed on the [coarse hierarchy](einstein_prefix_20261226.md)
by summing all cells with σJ≥K and right endpoint ≤T. Partial
cells may be ignored. Every genuine spectrum still passes.

The [lead calculation](../scripts/einstein_chiral_cap.py) uses
the [thermal bound](../scripts/einstein_rank.py) from the derivative at
one. In detail, P(1,1)≤[V(1,1)/2+V′(1)]/(2πg−1/2), where the prime
differentiates V(b,b). For s≤1 use P(1/s,1/s)≤P(1,1) exp(−2πg(1/s−1))
and diagonal crossing. An isolated reviewer instead bounded the
dual with P(1/s,1/s)≤P(s,s) exp(−2πg(1/s−s)), solving for P(s,s).
The [first verdict](einstein_chiral_referee_20261226.md) and
[standalone Decimal checker](../scripts/einstein_chiral_referee.py)
confirm the first two rounded ceilings. Their exact floors refer to
their slightly weaker bound. This was internal review only.

| l, r | K | T | Maximum Δ | Upper bound per sign |
|---|---:|---:|---:|---:|
| 7/20, 17/10 | 20 | 22 | 27.25 | 5.46251 × 10⁴⁹ |
| 7/40, 9/4 | 84 | 86 | 91.25 | 1.04631 × 10⁹¹ |
| 7/40, 9/4 | 87 | 89 | 94.25 | 2.83305 × 10⁹² |

## What must move?

First, the two E56 populations at N=25 survive all coarse inequalities.
Even putting every odd-spin copy at the upper end of its bin leaves
the [E56 parity test](einstein_oriented_20261226.md) at 1.2108 and
1.2135 times its cap. At order 27 those ratios are 1.2034 and
1.2052. Independently, either signed spin-20 population by itself
exceeds the first rectangular count ceiling by over 12,000 times
at both orders. Over 99.99% of that group must leave the rectangle
or be removed. Arbitrary positive additions elsewhere cannot help.

A preliminary search on the first example used quadratic forms of
exponential moments from the J modulo 128 projector. A large
generalized Rayleigh quotient suggested spin 20. The actual bounds
above use only two real chiral temperatures at a time. The exploratory
quotients are not used as evidence. The inequalities were checked
on previously exposed examples, including the following individual
groups. For each control use its original upper endpoint T including
10⁻²²⁰ radius and K equal to the spin. Use the first temperature
pair for spin 20 and the second for higher spins.

| Input | K | Ratio of group count to cap, rounded down | Minimum required Δ increase at fixed spin, rounded down |
|---|---:|---:|---:|
| E56 88 | 20 | 62663 | 1.715 |
| E56 90 | 20 | 60737 | 1.710 |
| E56 88 | 87 | 1.47 × 10²⁸ | 8.513 |
| E56 90 | 84 | 9.76 × 10²⁵ | 7.855 |
| E55 88 | 85 | 4.69 × 10²⁶ | 8.061 |
| E55 89 | 84 | 9.71 × 10²⁵ | 7.854 |
| E55 90 | 84 | 9.73 × 10²⁵ | 7.854 |

The ratio z uses half the stored pair count. To keep that many
copies within an enlarged rectangle, raising its energy ceiling by
δ and reducing its required spin by κ costs at least

    π[(l+r)δ+(r−l)κ] ≥ log z.

For a split group this constrains the largest displacement allowed,
not the motion of every copy. At fixed dimension, keeping the full
group requires permitting a spin reduction of at least three units
for spin 20 and ten units for each of the five highest groups.
The fixed rectangle (84,86) alone does not cover t just above 86
or 88. The individual tests use their own exact T.

## Refit and test an unused pair

The [numerical search](../scripts/einstein_chiral_search.py) used
4,337 energy and absolute-spin pairs with energies in units of 1/32.
A whitened table of the 118 E56 rows was extended by seven full S
differences. Use unequal pairs (7/20,17/10) and (7/40,9/4),
diagonal b=10/17,4/9,11/16 and physical x=1/2 with b=11/16,3/4.
The numerical optimizer selects supports only.

The [validated solve](../scripts/einstein_chiral.py) reconstructs
all equations independently of the floating point table. Each
[saved support](../data/derived/einstein/chiral-nodes.json) consists
of 125 pairs (32t,|J|). Split nonzero spins equally. The unknown is
the combined weight N exp(−2πΔ). A direct column at x=0 or l=r is

    exp(π(2−l−r)t) cosh(π(l−r)J) cos(2πxJ).

With D=lr+x² subtract the same column at (r/D,l/D,−x/D)
divided by √D. Include all four signed vacuum terms. The 700-digit
interval linear solves certify positive real weights in all three
cases. Case 0 permits any grid point and uses first dimensions
8.0625 and 8.09375 in the first band. Cases 88 and 90 each have
one common first dimension, 8 and 8.0625 respectively. All have
strict positivity. No integrality test was applied to these weights.

At (l,r)=(1/4,2), reserved before the search, all three give
P/U between 3698.3102 and 3698.3103. The actual signed S residual
divided by U lies between 3697.3107 and 3697.3108. The upper bound
alone eliminates every extension keeping those groups intact.

The pair |J|=42, t=43 (Δ=48.25) alone contributes between
3698.31021 and 3698.31022 times U in all three cases. That is
over 99.999999% of the direct primary trace there. The universal
ceiling at K=42,T=43 is 1.221 × 10⁶⁴ copies per sign. This
explains why fitting a few separated real temperatures did not
prevent the failure. It does not imply that the seven new equations
force an excess for other solutions.

## Interpretation and reproduction

The S tests with both temperatures positive reweight left and
right energies separately. At fixed dimension they can emphasize
rapidly spinning states almost invisible in a diagonal sum.
In a possible three-dimensional gravity interpretation this probes
the population close to the shifted rotating threshold. A large
boundary weight in these examples is a failure of the proposed
spectrum. It provides no astronomical observation, entropy law,
or evidence for a bulk theory.

Observe the guard, watcher and cumulative time limit. In the
bootstrap environment with one BLAS thread run

    python -m unittest tests/test_einstein_{prefix,oriented,jet}.py
    python -I scripts/einstein_chiral_referee.py
    python scripts/einstein_chiral_cap.py
    python scripts/einstein_chiral.py

The last two full checks took about 69 and 121 seconds. The
independent Decimal calculation uses only the standard library.
The optional numerical proposal generator is
scripts/einstein_chiral_search.py. Regenerating the grid and
solver proposals with the cached high polynomials reproduced
all three supports. The certified checker rebuilds those
polynomials directly from the tracked root lists. Different
linear optimizers can propose different grid points. The exact
tests use the stored inputs. Internal review covered the theorem
and two ceilings, not the new 125-row fits.
