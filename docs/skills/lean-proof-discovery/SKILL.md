---
name: lean-proof-discovery
description: Turn a conjecture or a stalled Project Einstein argument into Lean 4 lemmas. Search for counterexamples, sharpen hypotheses and design a proof before independent replay.
---

# Find the lemma that decides the question

State the target in ordinary language before writing Lean. Preserve which
inputs vary together, the order of the quantifiers, endpoints and the
meaning of a unit count. Identify the first implication a skeptic could
reject. Record what would remain open if this implication held.

Try a small adversarial instance before choosing tactics. Use unequal
weights, coincident sites, a tie or a signed difference. If it refutes
the target, retain the counterexample as a theorem. Explain why any
replacement assumption follows in the intended application. Do not add
a premise merely because it finishes the proof.

Work backwards from the conclusion and forwards from the strongest
available estimate. Look for the missing intermediate quantity. For
example, in [PrefixRound](../../../formal/PrefixRound.lean), rounding
a signed cumulative count can make it decrease. Rounding the cumulative
positive part gives monotonicity. Comparing both via the nearest integer
charges the discarded mass twice. Test whether one charge would suffice
at the half-integer boundary.

Check the declarations with the project's pinned Lean. For elementary
cases try a generic order or finite sum with Std. For existing analytic
lemmas use [Mathlib](../lean-mathlib/SKILL.md). Try proof search on small
subgoals, then keep the explicit dependencies. Split a blocked goal at
a genuine mathematical boundary, such as finite sums versus passage to
a limit. State any missing estimate separately.

Hand the intended statement, proof file, failed stronger claim, and
remaining external steps to [proof review](../lean-proof-review/SKILL.md).
A successful replay still needs comparison with the original conjecture.
