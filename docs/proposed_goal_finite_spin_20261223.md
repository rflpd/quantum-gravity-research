# Proposed goal — must low-lying states carry spin?

23 December 2026. Proposal for review. No run has started.

## Goal text

Determine whether modular consistency forces at least one nonzero-spin
Virasoro primary below dimension 9 in every compact unitary 2D conformal
field theory with equal left and right central charges 64, one vacuum,
no currents beyond Virasoro and no non-vacuum primary below dimension 8.
Seek a certified lower bound on the contribution of such primaries.
Test whether the gap premise itself is excluded. Check prior work,
preserve failed attempts, and deliver reproducible code, a short technical
report and an independently challenged proceed-or-stop decision.
A failed search is inconclusive. A conditional bound alone establishes
neither existence of such a theory nor a gravitational dual.

## Why this question

We can already bound the first primary dimension by 8.0877188851640
under the thermal assumptions. See the [replication](modular_bootstrap_replication_20261223.md).
The [previous spin test](modular_bootstrap_december_20261223.md#follow-up-at-orders-40-and-200)
only improved a weaker bound. This question changes the observable.
If the first dimension is at least 8, can every primary in [8,9)
be a scalar? In a proposed three-dimensional anti-de Sitter gravity
dual, spin would correspond to angular momentum. The test does not
identify any individual state as a black hole.

The values 8 and 9 are proposed in advance as a simple gap close to
our bound and a unit-wide band. They are dimensionless trial choices.
As a control, remove the restriction on spin inside the band and
test whether the same method rules out the entire premise.

[Collier, Lin and Yin §2.4](https://arxiv.org/pdf/1608.06241#page=12)
already use spin to bound gaps. [Lewis §5.4](https://hexagonmath.org/pdf/2612.00849v1#page=24)
describes a spin distribution in a large-charge near-optimal limit.
That limit does not settle this fixed window at 64.
[Recent work on scalar and twist gaps](https://arxiv.org/abs/2612.22731)
also warns about solutions without a vacuum. A twist gap is a condition
on dimension minus absolute spin, different from this dimension window.
Priority and the consistency of the premise remain open.

## First round

1. **Check for a known answer.** Search direct and implied bounds on
   the first spinning primary, spin-resolved counts, and the overall
   gap at c = 64. Compare assumptions, especially twist cuts and
   integer multiplicities. Stop if a stronger published result settles
   the question. Retain a table of sources and exact implications.
2. **Freeze the comparison.** Use integer spins with |J| ≤ Δ, relaxing
   multiplicities to nonnegative real numbers for exclusion. Normalize
   the vacuum explicitly. Compare identical derivative orders with and
   without the scalar-only condition. Include lower-order checks using
   the already tested angular identities. Keep the new target out of
   the solver's input except for the domain defining the question.
3. **Try to refute the premise first.** Look for an exclusion of
   Δ₁ ≥ 8 without restricting spin. Seek positive normalized test spectra
   at the same finite orders. A solution missing the vacuum is invalid.
   A finite feasible point is a control, never evidence of a complete CFT.
4. **Search for a spin requirement.** With the same vacuum, seek a
   functional proving the inequality below. Start with thermal and
   quadratic spin tests and run the control alongside. Use orders
   P = 20, 40, 80 at most in the pilot, with up to 30 minutes of local
   solver time in total. Freeze the first outputs. Stop earlier on a
   certificate or a conclusive prior result. No paid or external jobs.
5. **Challenge and decide.** Require an independently checked vacuum
   sign and continuous-domain proof over every allowed dimension and
   spin, including the infinite tail. Ask a reviewer to seek a
   counterexample without sharing our expected conclusion. Record
   prior exposure. Accept no claim from a sampled grid alone.
   Report one of four outcomes — premise excluded, spin forced
   conditionally, counterexample under stated assumptions, or unresolved.
   Escalate only for a distinct, verifiable result or a specific new
   test that could settle the remaining ambiguity.

## What would count as evidence

Let W be the sum of d exp(−2πΔ) over nonzero-spin primaries in [8,9),
where d is multiplicity. Use the reduced crossing convention with
the vacuum exponential divided out. For a candidate linear functional
F the exact sum is V(F) + Σ d exp(−2πΔ) F(Δ,J) = 0. Require V(F) > 0,
F ≥ −1 in the counted sector and F ≥ 0 everywhere else with Δ ≥ 8.
Then W ≥ V(F) > 0. For a discrete theory the number counted with
multiplicities is at least exp(16π) V(F), before integer rounding.
At Δ = 9 impose the outside constraint. Include J = 0 throughout.
A certificate positive even without the −1 allowance would exclude the
premise. A failed premise search cannot establish existence.

The 10% weekly reserve applies throughout. Keep source material and
reviews local to the existing research workflow. Consider Cyber later
for a public prior-art search when a suitable service is available.
