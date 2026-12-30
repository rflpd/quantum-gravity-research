---
name: lean-mathlib
description: Locate, adapt and replay Mathlib lemmas with pinned Lean 4 and Lake for real analysis, ordered algebra, limits and infinite sums. Use when a Project Einstein proof needs more than Std.
---

# Use Mathlib in a Project Einstein proof

Check [the toolchain](../../../formal/lean-toolchain) before using a
lemma from memory. The replay helper expects Mathlib v4.37.1 at
`58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`. Use an inspected, clean
checkout in `.local/einstein/tools/mathlib4-4.37.1` or set
`EINSTEIN_MATHLIB` to its absolute path. Keep builds outside source
control. Lean and Lake can execute code. Review unfamiliar changes in
isolation. Revision checks alone do not establish trust.

Search the pinned Mathlib source by the conclusion, then use `#check`
and `#print` to inspect namespaces, coercions, type classes and endpoints.
Use narrow imports. For example `round_le` minimizes absolute distance,
while `round_eq` exposes the floor needed for monotonicity. A half tie
rounds toward positive infinity.

For limits, identify the filter and compare the order of limits to the
physical claim. For a signed series prove summability or domination
before rearranging terms. In Lean a `tsum` alone can hide divergence.
State what controls every omitted spin or energy. A separate majorant
at each cutoff may give no uniform control.

With the matching Lean and Lake on PATH, prepare a trusted checkout
once if needed. Run from the project root. The cache step uses the
network and the upstream project's pinned dependencies.

```sh
export EINSTEIN_MATHLIB="$PWD/.local/einstein/tools/mathlib4-4.37.1"
git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4.git "$EINSTEIN_MATHLIB"
(
  cd "$EINSTEIN_MATHLIB" || exit 1
  test "$(git rev-parse HEAD)" = 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf || exit 1
  lake exe cache get Mathlib/Algebra/Order/Round.lean Mathlib/Algebra/Order/Archimedean/Real/Basic.lean Mathlib/Tactic/Linarith.lean
)
```

Replay the [rounding example](../../../formal/PrefixRound.lean) and
compare the printed types to the intended statements.

```sh
python docs/skills/lean-mathlib/scripts/replay.py formal/PrefixRound.lean Einstein.Prefix.staircase Einstein.Prefix.errorBound Einstein.Prefix.sharp
```

The wrapper uses Lake's environment for the [proof reviewer](../lean-proof-review/SKILL.md).
It expects a source file beside its toolchain pin and a prepared cache.
Record the exact revision, targets, axioms and any mathematical steps
that remain external. Do not weaken the checks to fit another version.
