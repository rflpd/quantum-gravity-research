# Testing the scalar obstruction with spinning states

26 December 2026 · [Project Einstein](project_einstein.md)

## Family and conventions

Keep the [E109 high-spin correction](einstein_edge_floor_20261226.md)
and [E28 band inverse](einstein_repair_20261223.md) at cL=cR=64.
Set t=Δ−21/4. Retain any positive measure μ on 11/4≤t≤3 at
any integer |J|≤t. The only |J|=3 point is t=3. Add a finite
signed exterior seed f on 6≤t≤9, apply the inverse to both
inputs and require exact cancellation at the scalar origin.
No other changes are included. Total variation of f counts
both signs. It excludes the changes inside the cleared band.

Project to the even part under J↔−J. All observations below
are even. Positivity implies positivity of the projection.
Each unit of either sign produces half a unit on each sign in
this projection. The averaged kernel acts on the **total** of
the two input masses. The spinning output density is per sign.
The projection cannot increase variation and need not retain
integer weights. No parity assumption on the original atoms
is needed.

## E111 · Unanchored responses

The [generator](../scripts/einstein_spin_table.py) accesses
the same 675-dimensional solve as E28 before choosing an
external scalar profile. For an input unit at (u,k), k=|J|≤2,
use the column v of basis evaluations in its block, divided
by the basis values at 3. For spin zero use √u and powers
uⁱ, 1≤i≤224. For spin k>0 use Tᵢ(u/k), 0≤i≤224. Put
U=(I+DG)⁻¹D in the notation of E28. The inverse image is
represented by Uv. Three types of responses follow.

* For the threshold the contribution is c_k−c Uv, with
  c_k=−1,2,4 for k=0,1,2. The stored polynomial omits c_k.
  Subtract 6 **once** from the raw term.
* For y from 12 to 24 use the scalar moments of Xʸ on t>3,
  X=exp(−2π(t−3)). With Y the integrated row of the scalar
  kernel the response is (Y−YG U)v, plus X(u)ʸ only for
  direct scalar input in the exterior. That term is smaller
  than exp(−72π) per unit and included in the error.
  A scalar at u=3 contributes no direct mass on the open side.
* For each right limit t→3⁺ at output spin 0, 1, 2 the
  response is the corresponding block sum of Uv. Indeed
  the inverse L satisfies L+R_band L=R_band(·,u) and all
  normalized basis values equal one at 3. No direct input
  populates a right neighbourhood. The same identity for l
  gives the raw edge. Negative right limits would contradict
  positivity over a nonempty interval by continuity.

At k=3, u=3 use the separately inverted edge column Le and
c₃=4. The direct kernel in the scalar probe uses the mixed
spin-three entry. No spin-three interval is added to the
inverse. Each stored tip includes its direct threshold if
applicable. For the other inputs each stored block multiplies
the basis **normalized at 9**, absorbing the ratio of values
at 9 and 3 into the column. This rescaling is performed before
rounding the table to intervals.

## Error control

The [operator review](einstein_spin_columns_referee_20261226.txt)
gives the truncation and extension argument assuming the E28
inputs. All three sums of absolute entries of U after the
input rescaling at 9 were below 5·10⁵², within the inherited
10⁷² allowance. The scalar mixed kernel is particularly simple
for spin one and two. Its absolute omitted integrated moments
are bounded by summing 1000·1422ⁱ Iᵢ/(2i)! for i≥225, where

    Iᵢ = ∫₃^∞ t^(i−1) exp(−p(t−3)) dt,   p=2πy≥75.

The first term is below 2·10⁻¹⁸¹ by using p=75 and extending
the integral to zero. Integration by parts gives
Iᵢ₊₁/Iᵢ≤3+i/75, so the term ratio is below 0.043.
All energy products in the band kernel are at most 27.
The E28 inverse bound and omitted kernel therefore give
2·10⁻⁵⁷ error per unit inverse. The threshold norm is <17.
The integrated observation row coefficient sum is <10²¹.
Thus the earlier absolute allowances of 10⁻⁵⁰ per threshold
and 10⁻²⁷ per other observation suffice for each unit or raw
term. For superpositions we multiply errors by variation.
The [E110 estimates](einstein_anchor_cost_20261226.md) for the
fixed E109 images and their band inverse also fit the raw
allowances. At the edges their cost is bounded by the extra
band inverse norm <2·10⁻²³⁵. The finite matrix intervals are
propagated separately.

## E111–112 · What spinning inputs can buy

Write the test as a sum of a positive scalar observation and
a multiple m of the *net* threshold, with

    W(X)=Σ a_i X^(12+i)(1−X)^(12−i),   X=exp(−2π(t−3)).

Let I be its raw part, B the response on μ and C the response
on f. Write H for the positive decreasing E15 upper weight on
[11/4,3], normalized at the left edge. By [E15](einstein_clear_20261223.md)
we have ∫H dμ < 2.381·10²⁰ for a positive completion.
If B≤rH and |C|≤b on the indicated domains, then

    0 ≤ I + r·2.381·10²⁰ + b ‖f‖TV.

We certify the ratios on 1024 closed intervals in each spin,
using a midpoint and the interval derivative for the numerator
and the right endpoint for H. The scalar parameter is affine
in √u. Linear interpolation in u lies above the squared
interpolation in √u, so the same lower bounds on H work.
The isolated tip is checked separately. Direct interval evaluation
of the band polynomial was too loose for one sign check.
The [checker](../scripts/einstein_spin_cost.py) uses the
derivative form throughout.

| Test | External spins | r | b | Necessary variation above |
|---|---|---:|---:|---:|
| E110 frozen | 0 | 102600 | 1.003 | 4.06·10²⁵ |
| E112 scalar | 0 | 75100 | 1.005 | 2.25·10²⁶ |
| E112 spinning | 0, ±1, ±2 | 28900 | 1.002 | 7.88·10²⁵ |

For the first test B is below −70000 at spin zero, above 70
at spin one and below −15 at spin two. The tip contributes
about 3.95 per unit. Spin one helps most, but the E15 budget
still leaves a deficit greater than the E108 anchor can cover.

For the second test use m=−17476362764000000 and a₁=85063668610,
a₂=71681876243, a₉=61451684.191, a₁₀=29767488.416.
For the third use m=−5874740137700000 and a₀=34017289594,
a₇=672082034.37, a₈=200094267.85, a₁₂=13406.184024.
All unspecified coefficients are zero. The rounded weights were
selected by linear programming using 17 band points per block,
the isolated tip and 121 exterior points per block. The interval
proof does not rely on the grid or on optimality.
The [independent arithmetic replay](../scripts/review/e112/FIRST_VERDICT.md)
uses only the unweighted band cap 1.028·10²¹ and still gets
a lower bound of 5.62·10²⁵ in the third case.

These are necessary costs for this family. They leave higher
costs, other supports and other modular corrections open.
The exterior budget is for f before applying the band inverse.
[E113–115](einstein_spin_control_20261226.md) compare a finite
solution, its actual compact cost and independent point checks.
