---
name: physics-research-triage
description: Choose, challenge or retire research directions in the jwst quantum-gravity project. Use at a new goal, handoff, costly calculation, claimed discovery or repeated refinement. Skip routine implementation within an agreed test.
---

# Decide what evidence would change our mind

Follow the project AGENTS.md quota check before physics, including reviews.
For isolated review the coordinating lead handles project history and
supplies only the permitted brief to the referee. As lead, confirm the live goal and read the latest handoff, research state and
docs/RESEARCH_DECISIONS.md in the project. Search older entries for the
same question before reopening it. Use primary papers and saved outputs
to resolve conflicts.

Before scaling work, write one short decision in the current record.

* State the physical question and which live milestone it serves. Name
  the strongest comparable result and what would remain unknown if the
  computation succeeded. Hold assumptions, observable, precision and
  truncation fixed for a fair method comparison. Also compare against
  the best available result at any order for scientific significance.
* Specify one discriminating test, its cost limit, what failure would
  change, and what evidence could reopen a retired route. Distinguish
  an exact theorem, finite certificate, numerical extrapolation,
  internal check and observational evidence. A repeated solver can
  diagnose arithmetic instability while sharing a wrong equation.
* Prefer the cheapest test that could reverse the decision. If every
  outcome leads to the same next calculation, explain the dependency
  or choose a different test. Keep a necessary replication on its own
  track with the published number withheld from the solver. Record
  exposure to the target and proposed explanation. Freeze inputs, rules
  for comparison, and the first result before opening a held-out case.
  A fresh implementation of a known result can count as replication.
  Reserve blind validation for genuinely unseen outcomes.
* When delegation is requested and useful, give a referee raw inputs to
  find a counterexample, or a literature reviewer the exact claim to
  look for prior art. Keep their assignments separate and bounded.
  Ask for evidence that could falsify the proposed conclusion. Check
  it yourself. Agreement among AI agents is internal review.
* Record the outcome, changed decision and restart condition in a few
  lines, linking the code or source. Update this skill only when a
  recurring error changes the workflow. Retire branches that can
  improve a metric without advancing the physical question.

Report two separate verdicts in plain language. What calculation worked?
What scientific conclusion changed against the strongest relevant result?
“None yet” is an acceptable second answer. State if the main goal is
still open and which one uncertainty now matters most.


## Learn from a mistake

Before the next related calculation, check docs/REVIEW_LESSONS.md for
the relevant failure and run its regression. For a bootstrap certificate
give a fresh reviewer the physics-certificate-review skill and only the
claim, conventions and raw coefficients. Strip file names, optimizer
statuses, margin, answers and prior discussion. For the P = 80 pilot use
scripts/modular_spin_review_case.py. The lead retains provenance.

When a mistake changes a decision, save a minimized failing example
and a valid control. Record the first verdict before feedback. Repeat
with unseen cases and track missed failures, false rejections and
unresolved cases separately. Report learning only when comparable
fresh trials improve. A familiar replay measures regression protection.

When a construction fails and a replacement is proposed, use the
[construction design guide](../physics-construction-design/SKILL.md)
to check which premise actually changes before allocating another run.

## When separate checks agree

Ask which information the successful tests discarded. If a claim
concerns the joint distribution of energy and spin, try swapping
the energies of equal probability masses at two different spins.
Both histograms survive. A test that still passes this swap may miss
the association the claim needs. Compare energy phases within each
spin group before spending more on either histogram. Distinguish a
probability example from an admissible physical spectrum.

Record which observations chose the candidate. A previous failure
added to the fit becomes a regression check. Freeze a different test
and the candidate before evaluating the new test. A failure rules
out that candidate only, unless a bound covers the whole family.

After an isolated verdict, replay the equal-marginals control in
`python -m unittest discover -s tests -p 'test_einstein_review_controls.py'`.

## Can the same population pass both tests?

Write down exactly what the two fits share. Equality of a low prefix
leaves the two higher populations free to disagree. Before growing
either fit, freeze the quantities that must survive and bound one
missing observable over **all** allowed completions. If two necessary
identities vanish, try a linear combination whose contribution from
every free state has one sign. A finite excess can then decide the
question without modelling the rest.

If the bound fails, check whether its extremizers can satisfy the other
identities simultaneously. If it succeeds, name the frozen data that
must change. Keep weaker hypotheses open. For an example where fixing
one average instead of a whole function reverses the answer, see
[interval review](../physics-certificate-review/SKILL.md#integrating-a-changing-optimum).
