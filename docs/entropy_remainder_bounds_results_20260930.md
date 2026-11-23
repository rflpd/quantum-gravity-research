# Entropy remainder qualification result

September30,2026. Goal ACTIVE, unchanged, not complete. This follows the
[requirements audit](holographic_quantum_requirements_audit_20260930.md)
and [candidate question](holographic_entropy_remainder_candidate_20260930.md).
The candidate document's unproved BKM lead is now resolved as KNOWN prior
art; this separate note supersedes that lead without changing frozen files.

## What changed

We located and archived Gao and Rouze's
[published paper](https://link.springer.com/article/10.1007/s00205-022-01785-1).
Lemma2.2 and Remark2.3 give the broad bound D<=2D2 in our convention for
finite faithful density matrices. It is a known result, not a discovery,
and an O(R^6) enclosure does not establish the desired O(R^9) remainder.
The [protocol](entropy_remainder_bounds_protocol_20260930.md) records a
conditional tighter corollary and a direct derivation of an oscillator
obstruction. Its distinction between finite matrices and the continuum
wedge must be preserved in future summaries.

For a finite number of untruncated thermal oscillator modes and a nonzero
linear excitation X, the diagonal ratio of X sigma X^dagger to sigma grows
linearly with occupation number. Hence no finite uniform relative-operator
bound holds. An arbitrarily weak mixture with sigma still has that problem.
This is an analytic obstruction in the oscillator setting, not a proof
about every continuum wedge regulator. It rules out casually assuming the
smallness hypothesis needed by the conditional corollary.

Importantly, this is NOT a no-go theorem for entropy control. A commuting
photon-added thermal mixture admits a direct cubic remainder bound using
its finite absolute third moment, despite its unbounded relative ratio.
The protocol gives its Taylor proof; the calculation checks three mixture
strengths. The toy is not our noncommuting wedge state, and its mixture
parameter must not be silently identified with the physical radius.

## Computation

All8 fixed checks and6 focused unit tests pass. Twelve complex density
matrix cases in dimensions2,3,5 satisfy the conditional inequalities.
Direct relative entropy and the independently integrated Hessian differ
by at most9.541e-16 absolute. Diagonal-only shortcuts fail the controls.
The full JSON report replays exactly.

| Toy mixture | Actual omitted term, approximately | Analytic cubic bound |
| --- | --- | --- |
| .1 | .001099411126 | .002047325103 |
| .05 | .000156042498 | .000229686057 |
| .025 | .000020983430 | .000027257287 |

The analytic sum-tail bound is below8.632e-31 in all three cases. Numerical
evaluation uses80-digit mpmath, not rigorous interval arithmetic. The
Taylor argument, not displayed decimal agreement, proves the toy bound.

The earlier quantum evidence audit also replayed EXACTLY:18/18 checks and
65 selected holographic tests. These65 exclude the6 new focused entropy
tests; do not report a fresh combined71-test invocation that was not run.
The original quench tuple/list replay failure remains retained and expected
by the separate audit. No old pinned script or report was edited.

## Reproduce and provenance

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/entropy_remainder_bounds.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_entropy_remainder_bounds.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_holographic_quantum_goal.py --verify
```

Report: data/derived/entropy-remainder-bounds-v1/report.json
SHA256:6eb3bfe21ea70dc933e7408ea1ec67f71a002d6e4c5f411b6c522aecf6e8647e

Code SHA256:de12dcc01d086190837bbf2854e234ad86bd48300d8e5547121996a97706f8f0

Protocol SHA256:58b036ec1f785540d375846a5551accb88fc8b68332fd7409f23485f662f4ebf

Quantum audit report SHA256:
63f7be00a24d73ae1d1192b7ab283065847793fc7a875d14cc0bf387303e4900

Source: data/raw/entropy-remainder-bounds-v1/gao-rouze-2022.pdf,738066bytes.
SHA256:2965c83c7fa9112c14ecec498c0d78873ab09615d24b619ce8bf1339e6de43d5

Extraction: data/derived/entropy-remainder-bounds-v1/gao-rouze-2022.txt.
SHA256:579485415c841bcf07abc82b354432f37f5662ecf0483ecd4e9cbe1c6c1f1efe

The source receipt preserves the publisher's cookie-warning query-string
redirect. Returned content was a valid PDF, correct title and lemma were
checked in its extraction, and pdftotext reported no warnings. URL success
alone was not used as source validation.

## Next bounded batch

1. Seek existing noncommuting weighted third-order remainder estimates,
   with explicit domain and integrability assumptions. A classical third
   absolute moment cannot simply be substituted for an operator quantity.
2. Derive the relevant resolvent/modular third-order expression for the
   same transformed scalar state. Identify a positive integrable majorant,
   or exhibit the exact assumption that fails.
3. Address occupation, frequency and spatial/continuum cutoffs separately.
   Passing finitely many oscillator truncations does not give a uniform
   field-theory certificate. Do not certify the full wedge from this toy.
4. If no suitable majorant is established, retain that failure and qualify
   whether a rigorously controlled finite-mode approximation can supply a
   useful enclosure. Do not substitute more coefficient precision.

The community-open status of the precise wedge remainder remains
unqualified. There is no novelty, empirical confirmation, many-worlds
evidence or theory-of-everything result. Distinct calculations here were
performed by the same agent, not external independent replication.
