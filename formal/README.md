# Rounding a signed cumulative count

[PrefixRound.lean](PrefixRound.lean) checks three steps over real numbers.
Let P be the signed running total and A the running total after removing
negative contributions. Round A to the nearest integer, with half ties
up. If A is nonnegative and increasing in the weak sense, the result Q
is also nonnegative and cannot decrease. When |A−P| ≤ δ, we have

    |P−Q| ≤ distance(P, integers) + 2δ.

The nearest integer to A does at least as well at A as the nearest
integer to P. Move from P to A and back by the triangle inequality.
Both trips matter. At P = 0 and A = δ = 1/2 the left side equals one
and the distance term vanishes. This example occurs if half a unit
was added and half removed.

Integer final mass alone misses two separated half-unit additions.
Between them the running total remains half a unit from an integer.
A useful application must bound this distance throughout the interval
and control the removed negative mass. This lemma supplies neither
estimate. It proves no existence claim about a physical spectrum.

For setup see [Lean Mathlib](../docs/skills/lean-mathlib/SKILL.md).
After preparing the pinned dependencies, replay from the repository root.

```sh
python docs/skills/lean-mathlib/scripts/replay.py formal/PrefixRound.lean Einstein.Prefix.staircase Einstein.Prefix.errorBound Einstein.Prefix.sharp
```

## Level matching on four-tori

[TorusPair.lean](TorusPair.lean) checks the integer part of the
[physical spectrum example](../docs/experiments/rflpd/level-matching.md).
For the plus matrix, nonnegative integer extra costs cannot reach 316
when zero extra costs require perpendicular labels. A minus label works,
and dropping perpendicularity admits a plus label. The mass formula,
multiplicities and generic proof are outside these theorems.

```sh
python docs/skills/lean-proof-review/scripts/replay.py formal/TorusPair.lean Einstein.TorusPair.excluded Einstein.TorusPair.present Einstein.TorusPair.unpaired
```
