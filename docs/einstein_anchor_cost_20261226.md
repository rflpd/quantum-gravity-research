# A necessary size for any external scalar correction

E110 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Result.** In the family below, if the nonvacuum measure is
positive, a signed scalar input f on [6,9] must have total
variation **above 2.58·10²⁶** at the E108 first level and count.
The [E108 choice](einstein_edge_floor_20261226.md) has less than
4·10²⁵ there. Changing its shape at that budget cannot work.
Even allowing the low scalar levels to move freely, a positive
completion in this family needs more than **7.49·10²⁵**.

## Scope

Keep M and the fixed E109 high-spin correction. Clear through
t=3 with the same exact E28 band inverse. Retain an arbitrary
positive scalar population μ on [11/4,3] and no other levels
in that band. Replace the external seed λZ du/u by **any**
finite signed scalar measure df on [6,9], including atoms.
Reapply the inverse to both inputs. Require the zero threshold
after correction. Do not add any other changes. In particular,
the test would need to be redone with additional spinning
seeds or a later operation changing these scalar observations.
The size is the variation of the input f alone. It does not
measure the variation of the final spectrum or of the full
compact seed, which includes the large band inverse.

## Positive test

For t>3 let X=exp(−2π(t−3)). Test the full scalar measure
there against the nonnegative polynomial

    W(X) = Σ a_k X^(12+k) (1−X)^(12−k)
    a₂ = 247790613759.9,   a₃ = 63542856560.54,
    a₁₀ = 92921603.65891,  a₁₁ = 586003.4934011.

Add −4036831893395114 times the net threshold, which must
be zero. The threshold term includes the initial −6.
This combination is therefore nonnegative for any solution.
It has the form

    I + ∫ B(u) dμ(u) + ∫ B(u) df(u),

where the direct response of an external atom is included in
the second B by a uniform error allowance. A retained atom
at exactly 3 is outside the observation, with no direct term.

Use the unsummed [E38 table](../data/derived/einstein/anchor-12-24.json)
and the [E28 convention](einstein_repair_20261223.md) for each
unit response, even inside the cleared band. The input polynomial
basis is 1,s,s²,s⁴,…,s⁴⁴⁸ with s=√(u/9). The expansion through
degree 24 in X uses absolute coefficient sum below 10¹⁵.
The [earlier estimates](einstein_anchor_20261223.md) allow
10⁻²⁷ per raw or unit Laplace observation and 10⁻⁵⁰ per
threshold, including the exterior direct term at most exp(−72π)
per column. We use the full half-line integrals of
[the generator](../scripts/einstein_laplace.py). No
protected-cell or angular extrapolation enters.

The E109 scalar images cost at most
10⁻²⁹⁰ ∫₃^∞ exp(11√t−24π(t−3)) dt <10⁻²⁸¹ per observation,
using the tangent line at 3. The extra −d in the band has
variation <2·10⁻²³⁴. Equation (2) bounds its scalar image
by 6000√t times that variation and its threshold contribution
is below 10⁻²³². The combined extra intercept error is below
10⁻¹⁰⁰. None of these terms depends on the selected f or μ.

## Enclosures and consequences

On [√(2/3),1] change s affinely to z in [−1,1]. On each of
1024 equal subintervals bound the absolute value at the center
plus the radius times the derivative enclosure. On the low
band evaluate on 256 closed intervals in the corresponding
affine variable. Include column errors before using the bounds.
The [checker](../scripts/einstein_anchor_cost.py) gives

    I < −6.52·10²⁵,   B(u) < −70000 on [11/4,3],
    |B(u)| < 1.003 on [6,9].

By [E15](einstein_clear_20261223.md), positivity requires at
least 143515137983883399728 units of retained weight, rounding down for real measures. Combining these
signs with the computed upper endpoints gives the second
bound in the opening paragraph. At the specific E108 count
and energy, I+hB(11/4)<−2.595·10²⁶, which gives the first.
The [independent arithmetic review](../scripts/review/e110/FIRST_VERDICT.md)
gives a stronger fixed-level bound with a separate adaptive
partition. It assumes the table and column errors and does
not assess the moving-band extension.

The polynomial was selected with a floating point linear program
using the degree-12 Bernstein basis times X¹² and 201 sample
energies on [6,9]. The earlier least-squares attempt gave
unresolved norms on several columns. Using centers for discovery
allowed the search to proceed. Only the stated rounded test
with fresh full-interval enclosures enters the proof. No claim
of optimality, sufficiency, integrality or physical realization.

## Replay

Use the E108 environment with active quota controls. Regenerate
the shared table as in E38 for an upstream check.

```bash
python scripts/einstein_anchor_cost.py
python scripts/review/e110/review.py
python -m unittest tests/test_einstein_edge_floor.py
```
