# Independent amplitude comparison and contact identification

October 1, 2026. Previous goal turn: PROGRESS. This batch reconstructs the
gravitational pole data from the Ward stress block and a separately audited
Mack/Polyakov prescription. It advances the active quantum-correction goal
without changing the minimal physical action or claiming new physics.

## What changed scientifically

The earlier amplitude comparison now has independent input. The complete
regulated Polyakov construction gives

```text
K_P=-21/4,
a_P in [-14.4195633011,-14.4193772556],
I_P=a_P-(5-8log(2))K_P
   in [-17.2817448846,-17.2815588391].
```

I_P is algebraically identical to the minimal-EFT invariant, not merely
numerically close. Both remain separated from the stipulated formal VMFT
target by the certified positive interval
[23.6248521157,23.6250381612]. No coefficient was adjusted to obtain this
match. The intervals reuse the already checked rational enclosure of a
shared Barnes integral; they are not new independent quadrature evidence.

The individual K and a values differ because the Polyakov prescription
has one specific constant contact difference from the minimal action:

```text
M_P-M_min=24/pi^2,
equivalent added potential G lambda phi^4/4!: lambda=-12pi,
delta K=-3/4,
delta a=-15/4+6log(2).
```

This identifies the prescription difference without fitting a scalar datum.
The physical baseline has NOT acquired that contact interaction. Reversing
the prescription difference would add +12pi to the Polyakov convention.
Neither convention reproduces both formal VMFT data through a single
derivative-free contact, because their common invariant already excludes
that possibility. More general derivative contacts or field content remain
outside this comparison.

## Why this is an independent input check

The [argument](holographic_polyakov_argument_20261001.md) derives every
positive-level pole residue from the exact two-dimensional Ward block using
a logarithmic integral and two beta integrals. The inverse transform fixes
all signs and factors of two. The cyclic amplitude is assembled directly
from these poles with the prescription in
[1912.07998v2](https://arxiv.org/abs/1912.07998v2), (1.16),(1.20).
The old 1404 exchange amplitude enters only as a downstream comparison.

The generic-dimensional route independently derives the monic Mack
polynomial before taking conservation. The earlier source
[1804.09334v2](https://arxiv.org/abs/1804.09334v2), (3.8), supplies the
normalization omitted from the literal later Appendix A finite sum. Reading
that unnormalized sum at conservation would incorrectly give zero. We
record this precise source-normalization issue without making an external
publication-error announcement.

The [limit review](holographic_polyakov_limit_review_20261001.md) proves
the full channelwise inverse limit, not just convergence at a few Mellin
points. A uniform pole-series bound and exponential Gamma decay control the
unbounded fixed contour. The complete leading residue handles the shrinking
contour separately. Dropping its order-h^2 trace term before integration
leaves an uncanceled divergence; the negative control fails as required.
The result is locally uniform for positive cross-ratios, not uniform at OPE
endpoints or a finite-G remainder theorem. A single straight contour for all
three original channels would be invalid and is not used.

Scalar projection uses the earlier verified Barnes/contour machinery with
the new independently reconstructed input. This is independent amplitude
evidence, not an entirely independent mathematical or software stack. The
[residue review](holographic_polyakov_residue_review_20261001.md) separately
checks the stress reconstruction and scalar projection. Neither agent review
is external peer review.

## Frozen protocol and retained problems

The [protocol](holographic_polyakov_protocol_20261001.md) was written before
parent numerical comparisons. It kept the regulated-limit component
unqualified until its independent proof was supplied; that gate is now
qualified within the stated channelwise scope. No report flag was upgraded
solely on the strength of numerical agreement.

Retained problems and resolutions:

- The naive unnormalized Mack sum vanished. The monic prefactor was recovered
  from the earlier primary source and cancellation was performed before
  conservation. The wrong zero remains an explicit control.
- A symbolic assertion initially rejected 5-log(256) versus 5-8log(2).
  Simplifying their difference verified equality; the assertion was repaired
  without altering the physical expression. No report existed at that point.
- The limit reviewer found that reduced_amplitude accepted nonfinite Mellin
  inputs and lacked the cyclic helper's explicit pole rejection. Both checks
  were added, with negative tests. Valid numerical rows were unaffected.
- The residue reviewer noted that the stress-root helper did not define a
  continuation beyond its reviewed analytic disk. The helper now rejects
  that region, and the new negative test checks the boundary explicitly.
- Reading an unfinished review file returned file-not-found; its live agent
  was polled, not restarted. A reviewer documentation patch had an atomic
  context mismatch; it was corrected and recorded in that review.

## Reproduction

```sh
python3 -B scripts/holographic_polyakov_sources.py
python3 -B scripts/holographic_mack_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_polyakov_reconstruction.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_polyakov_reconstruction.py' -v
```

The new pinned Mack PDF is 3,817,514 bytes, SHA256
`5f900d3f1ff5a8deaa7776d161e7cce93ef8df4292d527414b873bfd1d5bbc35`.
Its text and PDF receipts are in `data/{raw,derived}/holographic-mack-audit-v1`.
Existing Polyakov source PDFs and all prior reports are retained unchanged.

Frozen report: `data/derived/holographic-polyakov-reconstruction-v1/report.json`.
SHA256: `cead637480a5f1381557c92f5b0f4aa3bf35f164d25135cbcb259bea323febb1`.
It records the protocol, argument, implementation, both completed reviews
and primary-source receipts. Review hashes are
`4d1e2af6afb4bc8199381675c82b11f5c62c77167d017a845eff34573d592ff8`
and `2ac1616f302d1feb52f5e196853d950781c2da7da346520f152b34e20dfcd8cd`.
Both reviewers finalized their files and were closed before report creation.
Standalone replay and all 12 focused tests passed, including an exact
1e-80 perturbation rejection. No finite decimal coefficient was fitted.
The complete regression run passed 234 holographic, 67 entropy and 10
citation tests: 311 distinct tests. The focused 12 are included in 234,
not additional to that total. All command sessions are terminal.

## What remains

The computational comparison is now substantially better challenged.
It still does not establish that the VMFT/minimal-model matching question
is a previously unrecognized community-open problem. Next work should
audit the precise target assumptions and forward literature using this
completed comparison, then perform a fresh requirement-by-requirement
goal audit. Do not substitute another coefficient sweep for that gate.

The broad aim of quantum/gravitational consistency remains intact. No
guarantee of unification, black-hole observation, many-worlds evidence,
full finite-G entropy, or microscopic string completion follows here.
