---
name: physics-certificate-review
description: Independently challenge modular bootstrap inequalities or spectra in the jwst physics project. Use for mathematical sign certificates, simultaneous rounding errors, required reserves across orders, claimed gap or spin bounds and adversarial validation of finite crossing calculations.
---

# Challenge a bootstrap claim

Observe the weekly guard in AGENTS.md before any review. For isolated
assessment read only the quota rules, neutral brief and allowed inputs.
The coordinating lead handles history. Record any other exposure.
Save the first verdict before consulting another review, previous
conclusions or the author's solver. Treat reused evidence as shared.

## Decide which claim is being made

* A primal example needs exact quantum numbers, positive weights, a
  normalized vacuum and a verified solve of every stated equation.
  Specify the cutoff. Finite consistency cannot establish a full theory.
* For an exclusion, independently rebuild the vacuum from the four
  chiral terms with levels 0 and 1 and signs +, −, −, +. Check the
  factor absorbed into weights and verify the angular basis belongs to
  the odd crossing sector. Challenge the sign convention with a direct
  recurrence or product expansion independent of the solver.
* Try to disprove each required inequality. Check domain boundaries,
  one-sided limits at integer spins, spaces between sample points, and
  the infinite tail. An explicit violation should give the quantum numbers
  and a sign enclosure. A negative point inside the counted sector may
  require a different normalization. A negative point in an uncounted
  sector cannot be repaired by positive rescaling.
* Reduction to endpoint spins needs a reason such as affinity in J².
  For proof, enclose every remaining interval and the tail with
  validated arithmetic. Explain how the domains join. Reject missing
  intervals even when point samples or leading terms look convincing.
  Derive the multiplicity conversion explicitly. Distinguish states
  counted with multiplicity from distinct dimensions.
* Report the most specific verdict supported, including any unresolved
  issue. Distinguish a defective witness, an excluded premise, a conditional
  bound and a counterexample to the physical statement. A failed witness
  says nothing decisive about the physical statement.

When an alternative check strengthens a result, send the exact test back
to the lead for a separate replay. Keep arithmetic verification and
interpretation of the physical assumptions separate.

For a composite proof, list the inputs taken on trust and the exact
implication checked. At each join match normalization, parameter
dependence and allowed measures. In particular, a kernel estimate on
continuous spins may be stronger than the data on integer spins. A
bound uniform on one fixed band may lose its margin on a growing band.
Test the joint claim independently of the component checks. Record
which part remains conditional even if every component review passed.

## Reviewing angular crossing

Write the actual angles, endpoint weights and normalization on each
side. Integer spins make the direct trace periodic. Applying S to x+1
changes both image coordinates and the prefactor. Assuming periodicity
of the image can assume the very crossing identity under test.

For a finite candidate, compare x and x+1 at the same height using
one positive normalization. Record both direct values and both image
values before reducing any phase. Check reflection symmetry separately
before folding a grid. For a Fourier projection modulo N, include every
spin s+kN in residue s. Count self-paired residues once. A partial sum
of positive terms can prove excess, while compliance needs an upper
bound on all omitted terms.

After an isolated verdict, replay the paired-angle control in
`python -m unittest discover -s tests -p 'test_einstein_review_controls.py'`.

## Reviewing an integer recovery

Freeze the square repair matrix S, the rounded columns B and each
allowed error wⱼ, in matching units. A pair counted by total weight moves
in steps of two before scaling. A spin-zero count moves in steps of one.
Account separately for any pre-existing residual and every earlier step
that can still move the same variables.

For simultaneous independent errors |δⱼ| ≤ wⱼ the worst displacement
is maxᵢ Σⱼ |(S⁻¹B)ᵢⱼ| wⱼ. One-at-a-time probes can miss it. Enclose
r = ‖I−PS‖∞ using a frozen approximate inverse P and the maximum absolute
row sum. If r < 1, replacing S⁻¹B by PB and dividing the resulting
maximum by 1−r gives an upper bound. Otherwise the test is inconclusive.
Compare with the smallest available margin in the same coordinates,
including downstream constraints on auxiliary outputs.

Redo the original physical checks on the resulting population. Algebra
on decimal search coefficients covers only that system. Record exactly
which kernels, signs, intervals and tails were verified independently.
For a quick control take S with rows (1,1), (0,1), B the identity and
w = (1/2,1). The worst displacement is 3/2 even though either column
alone costs at most one.

Replay the exact examples with
`python -m unittest discover -s tests -p 'test_einstein_rounding_controls.py'`.

## Fixed moments at each energy

Write down the allowed energies, all permitted spins and the number of
levels that may change. Fix the count and even moments through power
2k **at each level**. With n distinct absolute spins, the matrix of
powers of J² has rank min(n, k+1). Full column rank fixes that level.
Otherwise the count bounds the nonnegative weights. A vertex has at
most k+1 positive entries, since a larger support admits a two-sided
null displacement. For small blocks enumerate all k+1 subsets including
initially empty spins, allowing zero weights. The [exact helper](../../../scripts/einstein_spin_vertices.py)
uses interpolation for consecutive absolute spins starting at zero.
Verify the recovered moments independently. A fractional vertex can
bound a linear score even when an integer construction is required.

Orient one witness so a strictly positive score excludes a solution.
Prove the sign on all additional support. For each level bound the
largest possible drop from its original score, including zero. Subtract
the largest b drops from the baseline to test changes at up to b levels.
For unrestricted changes subtract all drops. Additional coupling can
make this bound conservative. If only global moments are fixed, local
moment constraints can invalidate the bound. Rebuild the feasible set.

A surviving subset still needs a simultaneous solution. For example,
two levels each have counts (0,16,0) at absolute spins (0,1,2). Preserve
count and second moment. The combined spin-one count minus eight stays
positive after any one change. Replacing both by (12,0,4) and (6,8,2)
gives zero with even totals for each nonzero spin.

After the first verdict, run the controls from the repository root with
`python -m unittest discover -s tests -p 'test_einstein_spin_vertices.py'`.

## Does the same reserve survive every order?

Some constructions need a minimum positive population for a later
correction. Freeze the lower levels, exterior support, units and
reference measure W. Write the required exterior as λW + Q with
Q ≥ 0 and a specified λ ≥ 0. For a combination F of the tested rows
nonnegative on that exterior, let b(F) be the required exterior value
after subtracting fixed terms. Check b(F) ≥ λ W(F), including the
case W(F) = 0. One strict violation rejects that reserve. To reject
all nonnegative completions by this test requires b(F) < 0.

For nested rows the infimum of b(F)/W(F) over admissible F with
W(F) > 0 can only fall. A single ratio gives an upper bound. A
verified construction supplies a lower bound at its tested order.
For a common reserve prove the required lower bound uniformly, then
check [attainment](../infinite-spectrum-verification/SKILL.md#when-every-separating-inequality-passes).

For a probability on {0} ∪ {1/i for integers i ≥ 1}, fix mass 2⁻ⁱ
at 1/i for i through D. The maximum mass at zero is 2⁻ᴰ, positive
at each finite D and zero in the limit. Halving all prescribed masses
allows a common reserve of 1/2. The first example still admits a
probability satisfying all rows without a reserve.

After an isolated verdict, replay both cases with
`python -m unittest discover -s tests -p 'test_einstein_limit_controls.py'`.

## Integrating a changing optimum

A smooth input can have a kink in its optimal value when the minimizing
spins change. Use samples to propose a partition. On each interval, bound
the objective from below by a linear combination of the fixed moments
(reverse for an upper bound). Check the inequality on **every** allowed
spin, including spins absent from the optimizer. Split where the allowed
set changes and count boundary atoms once. Integrate the bound with
its error, including any omitted tail of uncertain sign. A valid bound
need not be optimal. A feasible example needs a simultaneous construction.

For a control, take x uniform on [0,1], spins 0 to 3, unit mass and
E[J² | x] = 2 + 4x. Both zero and (J² − 4)/5 bound the odd indicator
from below. Use zero on the left half and the second bound on the
right. Mixtures on {0,2} then {2,3} attain them. The minimum integrated
odd mass is 1/10. The midpoint gives zero, reversing a test against
1/20. If only the global mean E[J²] = 4 is fixed, constant spin 2
really does give zero. The interval argument needs the local data.

After an isolated verdict, replay the exact control with
`python -m unittest discover -s tests -p 'test_einstein_interval_controls.py'`.

## Where does the error bound apply?

For a score Σ cᵢ f(xᵢ) of magnitude at least m, write the reported
error as D(x) = f(x)/s(x) with positive scale. Then some sampled
|D| reaches at least m / Σ |cᵢ| s(xᵢ). List the actual points after
each transformation. To claim this bound on a smaller region, cover
every term there or subtract a proved upper bound for the outside
contribution from m first. Divide the remaining positive margin by
the in-region sum of |cᵢ| s(xᵢ), provided that sum is positive.
Otherwise a quantitative claim needs a separate transfer estimate.

Even analytic functions can have a large value outside the region
and tiny values inside. The polynomial ((2−x)/(3/2))ⁿ equals one at
x=1/2, yet its maximum magnitude on [1,2] is (2/3)ⁿ. Exact vanishing
on an interval forces vanishing on the connected analytic domain.
A numerical tolerance requires quantitative control, such as a
uniform complex bound together with a continuation estimate.

After an isolated verdict, replay with
`python -m unittest discover -s tests -p 'test_einstein_transfer_controls.py'`.

## Checking combined repairs

For nonnegative additions x, write the score as m + w·x and the
necessary constraints as A x ≤ b. Use the same units and include
dependent changes in both. To exclude a score of zero or less, find
one vector λ ≥ 0 satisfying

    w + Aᵀλ ≥ 0     and     m − λ·b > 0.

Rebuild both inequalities from the original inputs. The score equals
the margin m − λ·b plus (w + Aᵀλ)·x and λ·(b − A x). Charge errors
before testing strict positivity. Changing λ for each column can
miss compensation between columns. A failed choice leaves the claim
open. Represent removals separately with their available counts as caps.

For nonnegative measures, check the coefficient inequality over the
whole support, including possible atoms at boundaries. Sampling can
suggest λ. A proof needs a uniform check and well-defined integrals.

Try score 3−2x−2y. With 2x+y ≤ 2 and x+2y ≤ 2, equal multipliers
2/3 certify a margin of 1/3, attained at x=y=2/3. Replace those
constraints with |x−y| ≤ 1. Test the axes and then the diagonal.

After an isolated verdict, replay with
`python -m unittest discover -s tests -p 'test_einstein_shared_budget_controls.py'`.

## How much can replacement gain?

For a linear score starting at m > 0, let gᵢ bound the decrease from
moving one unit out of source i to **any** allowed destination. Check
the whole destination set and include induced changes. If at most nᵢ
units can leave each source and at most R units move in total, then
for every p ≥ 0 the decrease is at most

    p R + Σᵢ nᵢ max(0, gᵢ − p).

Each moved unit contributes at most p plus its source's excess.
Share nᵢ across all outgoing paths. Try p = 0 and the positive gains
for a finite list. Include other allowed changes separately if they
can lower the score. A bound strictly below m excludes zero. At
equality, check which moves can saturate the bound together.

For gains 6, 3, 2 and one unit per source, p = 3 gives 3R + 3.
A decrease of 8 needs R ≥ 5/3. If counts are integral, try two moves.
A conserved moment or a destination cap may still prevent equality.

After an isolated verdict, replay with
`python -m unittest discover -s tests -p 'test_einstein_replacement_controls.py'`.
