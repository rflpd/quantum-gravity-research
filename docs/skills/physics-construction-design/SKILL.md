---
name: physics-construction-design
description: Design a mathematically distinct construction after a failed Project Einstein spectrum, loss of rank during integer recovery or a conditional obstruction. Use to determine which changes could evade the argument and derive a cheap discriminating test before another solve.
---

# Find the assumption that carries the obstruction

Start with the first inequality or identity that makes success impossible.
Work backwards until you can name the smallest set of premises it uses.
Separate physical requirements, consequences already proved for every
candidate, and conveniences introduced by the construction. Keep equality
boundaries. If a premise follows from the others, removing it buys nothing.

* Trace each cost to the object it bounds. For a decomposition P=B+ν+Kν,
  distinguish the signed source ν, its image Kν, the full primary measure P
  and the vacuum. A bound on source variation transfers to negative output
  only with a lower estimate after cancellation. Try coincident support,
  a diffuse replacement for atoms and a compensating positive background.
* Compare the proposed change at the step that failed. A different basis for
  the same span preserves a linear obstruction. Moving a cutoff with the
  approximation order can break a fixed-parameter proof. Derive the joint
  dependence before paying for a larger solve.
* Check what is actually observed. Temperature sums forget spin. Values at
  integer spin can miss variation between integers. A small total image
  can hide large individual terms. To transfer a bound back, exhibit a
  stable inverse with its cost, or a pair of inputs the observation cannot
  distinguish. Check the pair against all hypotheses assigned to it.

Choose a change that breaks a necessary step while keeping the target
conditions. Derive the replacement obligation. For instance, after relaxing
separate cancellation at each spin, bound the combined image on the actual
spin lattice and test whether positivity survives. Compare against one
case that should still fail. A toy counterexample to the inference only
opens a route. It is evidence for a spectrum only if it meets the spectral
conditions too.

Give the narrowest excluded family, one remaining candidate mechanism,
and a test whose outcomes send the work in different directions. If the
proof already covers the proposed change, reuse it and skip the solve.
When the result depends on a conjectured implication, state it explicitly
so a reviewer can challenge it separately.

For a zero-mass source with variation T, test just the negative part.
On its negative set at least T/2 of negative source must be paid for.
If the allowed output deficit is δ, the common mass of ν⁻ and
B⁺+(Kν)⁺ must reach T/2−δ. For densities integrate their pointwise
minimum in a common dominating measure. This can reject an expensive
repair even when the separate totals look adequate. Equality alone
cannot settle the sign away from that set.

## Before extending a fitted population

A finite fit can already require negative weight in the missing tail.
Choose two exact identities that every intended completion must obey.
Include the signed vacuum and freeze the lower levels. Compute their
residuals together in exact or enclosed arithmetic **before** converting
to solver precision. Even the sign can change if large terms are rounded
separately. Scale each proposed addition and its coefficient consistently.

Test whether one nonnegative tail can cancel both residuals using the
[paired inequality](../infinite-spectrum-verification/SKILL.md#can-one-tail-cancel-both-residuals).
On rejection, change a premise used in the bound or free lower levels.
For a refit put the proved inequality into the search, recompute it on
the actual rounded counts and reserve another identity as a challenge.
A check used to tune the fit has lost its independence.

## When rounding destroys a positive solution

Freeze the fit. Record the first step where positivity fails, what was
locked and which variables the solver chose to repair it. Count the
independent directions available before raising precision or adding sites.

For rows of the form fᵣ(t) T₂ₐ(J/t), with a from 0 through k and
positive t, all columns at one energy lie in a space of dimension at
most k+1. Reflected spins share a column. Sum min(k+1, number of distinct
J²) over energies, then add one per free auxiliary column. Compute this
upper bound twice, for the chosen columns and for all eligible columns.
If only the chosen set falls short, change the selection and replay the
same fit. If both fall short, test the actual right side for compatibility
before ruling out even this repair. Meeting the bound never proves rank.

For a nonsingular square choice S and eligible columns C, a large entry
(i,j) of S⁻¹C suggests replacing column i with Cⱼ. Its absolute value is
the factor by which the determinant magnitude changes. Exclude locked
variables and the constant. Check the resulting error cost and positivity
separately. A larger determinant alone guarantees neither.

Use the certificate review guide for the simultaneous error test.

Replay the exact examples with
`python -m unittest discover -s tests -p 'test_einstein_rounding_controls.py'`.

## Which spin changes could repair a failed fit?

At fixed energies, list the quantities a repair must preserve. Include
every allowed spin, even one with zero current weight. For an even
kernel, group the two signs by absolute spin. Keep signed variables if
any constraint distinguishes them.

Use the [moment check](../physics-certificate-review/SKILL.md#fixed-moments-at-each-energy)
to rank which levels can lower the rejecting score. Try the smallest
surviving combinations first. For several equations use the same
convex weights on a level's vertices in every row. Verify the recovered
counts, sign split and all original equations on one population. Freeze
that population before opening a reserved test.

If the fitted rows admit a verified repair, retire the exclusion search
for those exact assumptions. A failed reserved test rejects that repair.
To rule out all repairs, include the new constraint in a fresh proof
and reserve another test for the next fit.

## How far must a repair move?

Before refitting, reuse one proved inequality over a specified range
of inputs. Suppose a score must vanish but is bounded below by m > 0.
For a change v, combine its direct effect a·v and its induced effect
b·Kv on dependent data. If the remaining loss is at most ε, a necessary
condition is

    −(a + Kᵀb)·v ≥ m − ε.

When |vᵢ| ≤ r wᵢ, compare r Σ wᵢ |(a + Kᵀb)ᵢ| with m − ε. A smaller
budget rules out the entire box. A zero coefficient vector can rule
out the box without division. Recheck support, error bounds and the
validity of K across the box. A derivative at one point needs a
uniform remainder. At equality test whether the extremal direction
also satisfies the other constraints.

For example, a unit deficit with direct change −3x and induced change
+2x needs x ≥ 1. Freezing the induced term would suggest x = 1/3.
The proposed repair still fails even with x as large as 1/2.

Replay with `python -m unittest discover -s tests -p 'test_einstein_transfer_controls.py'`.

## Can two failed repairs work together?

When an allowed addition lowers a positive score, compute how much of
it would reach zero. Compare that amount with the available counts,
positivity constraints and allowed integer steps. Include the induced
changes to the other rows. A negative coefficient alone gives a
direction to try.

If each addition fails separately, look for a pair where one restores
the slack the other consumes. For example, take nonnegative real x,y
with |x−y| ≤ 1 and score 3−2x−2y. Each axis leaves at least one.
Together x=y=3/4 reaches zero. Integer counts cannot give zero here,
although x=y=1 crosses it. Check whether the target is equality or
an inequality before calling a repair feasible.

For a proposed exclusion of all combinations, try a
[common bound](../physics-certificate-review/SKILL.md#checking-combined-repairs)
before running a larger search. If that fails, keep the best pair
as a test case for the remaining equations.

## Can replacing states evade a bound on additions?

Keep the same target and write down which counts are frozen. If a
linear score starts at m > 0 and every new state contributes positively,
adding states cannot reach zero. Moving one existing state from i to j
can still lower the score by wᵢ − wⱼ. Include induced changes in w.
Use this difference only when each move replaces one unit with one unit
in the chosen normalization.

Try the largest decreases first, spending each source count once.
For example, take one state each with scores 7, 4, 3 and a fixed offset
of −6. A new state scores 1. To reach zero, try moving the first state
and two thirds of the second. Then seek an integer solution by changing
which state moves second. Check every other required identity on the
same moves. The cheapest real solution can miss an integer alternative.

If the fit fails, [bound the best possible decrease](../physics-certificate-review/SKILL.md#how-much-can-replacement-gain)
before freezing more levels or increasing the search budget.
