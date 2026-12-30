---
name: lean-proof-review
description: Review a Lean 4 proof for Project Einstein. Replay named theorems, check axioms and compare formal hypotheses with the scientific claim.
---

# Challenge a Lean result

Write down the claim before reading its proof. Specify which inputs are
shared, the domain, signs, endpoint conventions and the order of limits.
Check the hypotheses have an example. Try to derive a false stronger
version by swapping quantifiers or removing a term.

Inspect the code, imports and build files before running anything.
Lean can execute code during elaboration. Use an isolated environment
for untrusted contributions. This helper assumes trusted input.

For a standalone standard library proof next to a lean-toolchain pin,
run `python docs/skills/lean-proof-review/scripts/replay.py FILE NAME`
from the project root with qualified declaration names and pinned Lean
on PATH. For Mathlib dependencies follow [the Lake instructions](../lean-mathlib/SKILL.md).
The helper reports a file hash, compiler, types and transitive axioms.
It treats warnings as errors and accepts only subsets of propext,
Classical.choice and Quot.sound. Inspect all output and declared names.
Never suppress an unfinished proof or add an axiom to pass a check.

Compare each printed proposition with the original claim. In the
[rounding example](../../../formal/README.md), the error theorem assumes
an approximation bound. The staircase theorem needs an ordered,
nonnegative input. Check the same approximation supplies both.
Explain what a tie at one half does to the proposed estimate.

Record the revision, commands, outcome and any missing bridge from
the mathematical objects to measurements or to an infinite spectrum.
Separate a verified conditional implication from evidence for its premises.
