# Proposed next goal — test the premise of the spin bound

23 December 2026. Draft for approval. The previous goal is cleared.

## Goal text

Test whether modular invariance excludes a first non-vacuum Virasoro
primary dimension of at least 8 at equal left and right central charges
64. Assume a compact unitary bosonic 2D conformal field theory with a
unique vacuum, integer spins and no additional chiral currents. Allow
degeneracies. Use the earlier thermal and spin constraints as controls
and add exact finite-charge constraints at the ST fixed point. Seek a
verifiable contradiction or characterize exactly which finite tests the
premise survives. Deliver a prior-art comparison, reproducible evidence,
an independent challenge and a decision on the scientific value of the
previous conditional spin result. Keep full CFT existence and a gravity
dual separate from finite feasibility.

## Why this takes priority

Our [spin pilot](finite_spin_pilot_20261223.md) rules out a scalar-only
band under the gap assumption. Its 119-atom positive control solves only
119 finite equations with real weights. The [thermal certificate](modular_bootstrap_replication_20261223.md)
puts the first primary below 8.087719. Neither establishes that any complete
theory has a gap of 8. Improving the state count would leave that issue
untouched. A failed fit of one particular spectrum cannot exclude all others.

## Five decisions for one round

1. **Check whether the problem is already settled.** An independent
   literature reviewer should compare [Tierz, Theorem 3.6 and §4.4](https://arxiv.org/pdf/2512.00361#page=9)
   and [Gliozzi's ST analysis](https://arxiv.org/pdf/2007.00684#page=3)
   with the exact assumptions. Check the meaning of non-degeneracy,
   parity projection and finite-charge errors. Separately check for
   an existing bound implying our spin count. Stop on a verified
   stronger theorem and document the implication.
2. **Freeze the equations and controls.** Derive the first two
   nontrivial real, spin-reversal-even ST identities independently
   from modular covariance at τ = −1/2 + i√3/2. Include the vacuum
   descendants. Use the Fourier phase exp(−iπJ) for integer J.
   Record formulas and sign conventions before inspecting solver
   results. Check them against a known modular-invariant example
   with the appropriate character decomposition. Replay the old
   regression suite and unrestricted finite control.
3. **Check the extra equations fairly.** Compare the original S
   constraints, S with one additional thermal relation, and the same
   enlarged S set plus ST. Test the old control, then allow all levels
   and weights to change. Keep both parities and all allowed spins
   above the gap. A dual exclusion may relax multiplicities to real
   nonnegative values. A feasible finite example requires a normalized
   vacuum and a validated positive solution.
4. **Try to break the strongest claim.** Require a proof over every
   allowed dimension and spin, including boundaries and the infinite
   tail. Give a fresh reviewer a neutral packet with equations and
   coefficients, withholding outcomes and optimizer metadata. Record
   first verdicts and disagreements. Numerical infeasibility alone is
   inconclusive.
5. **Decide and stop.** A certified contradiction would make the
   earlier lower bound conditional on an impossible premise, so retire
   it as a prediction for this class. A verified finite solution
   identifies what the tests permit. It leaves full existence open.
   Otherwise report unresolved and identify the precise missing check.
   Preserve code, failed candidates, assumptions and a short report.
   Seek a separate decision before further scaling or external review.

## A failure mode to test before optimization

At the ST point a primary contributes a parity sign times an exponential
decaying as exp(−π√3 Δ). At the S point the decay is exp(−2πΔ).
Finite polynomial derivatives cannot reverse the exponential ordering.
An uncancelled ST term can therefore flip the sign far outside a finite
grid. For the proposed control, test the reduced thermal equation
Z(β) − β⁻¹ Z(1/β) = 0 at β = 3/4, in the normalization of our
[previous derivation](finite_spin_pilot_20261223.md#proof-for-reviewers).
Its positive-temperature first term decays more slowly. Verify the
coefficient sign and derive an explicit uniform tail cutoff. This is
a candidate proof strategy, with no guarantee that it succeeds.

## Limits proposed for approval

One local pilot, thermal orders 20, 40 and 80 at most. Cap cumulative
solver time at 30 minutes. Stop early on a verified exclusion or decisive
prior work. Use the lead, an on-demand literature reviewer and a fresh
mathematical referee. Keep the weekly 10% reserve. No paid jobs,
third-party contact, public release or Cyber dispatch.
