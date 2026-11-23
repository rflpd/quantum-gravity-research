# Actual finite replica scalar source family: reviewed checkpoint

2026-10-28. The previous actual-geodesic FIRST-VARIATION insertion now has
a controlled finite-n scalar family, for a sufficiently small two-sided
interval about n=1 and the original gapped Gaussian sources. This is an
internal mathematical checkpoint, not new physics, external peer review,
an entropy value or completion of the gravitational reconstruction goal.

## Result and why the coordinate normalization matters

The original boundary map a tanh(w/(2n)) has a moving Poincare coordinate
pole in a Gaussian tail for n different from1. Local metric regularity
does not by itself give a common source chart or global injectivity.
Apply ONE common target H3 isometry to every endpoint and both banks:

```text
h_n(zeta)=(a/n)coth[(w-i pi)/(2n)], h_1=zeta,
h_n=zeta+[a^2(n^-2-1)/3]/zeta+O((n-1)zeta^-3).
```

Keep the original unwrapped w, geodesic labels and source weights. The
normalization fixes the chart at infinity. Uniform analytic derivative
bounds on enlarged source banks make the exact bulk boundary-normal
map a uniformly small C1 perturbation of identity. Convexity gives global
injectivity on each bank; displacement bounds separate their images.
A contraction argument supplies one inverse neighborhood for all nearby n,
including the z=0 face. The interval exists; optimal endpoints are not
computed. A broader numerical LOCAL nonfocal interval is not promoted to
a global embedding interval.

For F_c=tau(z)f_c(X), tau=-w_radial', and the exact map Psi_n=(U,Z),
the original row becomes a flat Dirichlet source with coefficient

```text
F_c,n=[F_c sqrt(U/z)/det(DPsi_n)] composed with Psi_n^-1.
```

The original C2 radial profile gives tau in C1, enough for a strong first
derivative in ||F/exp(-b|X|^2)||_2. Gaussian domination, fixed boundary,
vanishing upper/lateral support joins, and the common inverse control the
moving source images. No second derivative or quadratic remainder is
claimed. The covariance form is bounded there by the explicit Schur
constant 1/2+R/(2b). Thus the actual scalar covariance is C1 and

```text
dot C_cd=2pi[B_D(dot F_c,F_d)+B_D(F_c,dot F_d)],
dot F=-div(F W)+(W^z/(2z))F, W=partial_n Psi_n at1.
```

The normalized velocity differs from the old geodesic first variation by
one common H3 Killing vector. Its TWO endpoint contributions cancel in
the physical covariance, including the square-root field factors. Neither
endpoint is separately deleted; the flat G_D alone is not isometry
invariant. The old reflected-bank contribution and fixed C0 are retained:
dot<Q_c>=dot C_cc/sqrt(2). No fixed-cone thermal insertion or second
geodesic row is added to this already transported smooth-family result.

## Evidence and complementary review scopes

The [parent argument](holographic_bulk_finite_replica_family_argument_20261028.md)
has SHA256 `3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0`.
The parent has read the following complete reviews and accepts their
composition in the stated scalar scope:

- [Local FG geometry](holographic_bulk_finite_replica_fg_geometry_review_20261028.md),
  SHA256 `f3f33cf4131a89f0a4eb05dae0c3febfe2520ab158923182028be1ce0d7012be`:
  exact Schwarzian/metric, sharp all-tail nonfocal bound, and the distinction
  between a coordinate pole, local nonfocality and global injectivity.
- [Normalized embedding](holographic_bulk_replica_normalized_embedding_review_20261028.md),
  SHA256 `5a700c228e5f6239c50dd2483b674d17c5e242e7657e21bbba048e9481307ff1`:
  FN1--2 and FN5, global source-bank injectivity, uniform inverse coverage
  and common-isometry cancellation. Does not certify the source estimates.
- [Source family](holographic_bulk_finite_replica_source_family_review_20261028.md),
  SHA256 `0832142164ab2d654e1cf82254ea7796dea5d114c765c9b11336e7c95acd1003`:
  FN3--5 conditional on the geometric theorem, explicit weighted bounds,
  strong first derivative, physical field weight and fixed C0. It did not
  independently re-audit the geometry. The preceding complementary review
  supplies that hypothesis; a local metric formula alone would not.

The scalar domain remains the inherited smooth-replica transported
normalizable domain. This result is not an identification of the original
regulated preparation with a published local CFT double-trace state, nor
a construction of the full physical gravitational cut.

[Fourteen exact algebra controls](../data/derived/holographic-finite-replica-family-20261028/checks-v1.json)
pass, including all six generic holomorphic-jet FG metric components,
normalization at infinity, source signs and the common bulk Killing field.
The reproducible script is
`python scripts/holographic_bulk_finite_replica_family_checks.py`.
These are algebra checks; analytic continuum statements rely on the proofs
and scoped internal reviews. The initial script was interrupted after its
generic complex polynomial factorization became unnecessarily expensive;
replacing full factorization with exact expanded-numerator cancellation
completed the same component checks. No failed identity was hidden.

The finite-map primary formula is
[Chen--Kaplan--Sharma, arXiv:1905.00015v1, equations3.10--3.11](https://arxiv.org/pdf/1905.00015v1).
Its PDF, extracted text and URL/hash receipt are archived in
`data/derived/holographic-finite-replica-geometry-20261028/sources/`.
The paper supplies the local formula, not this source-domain theorem.
Initial guessed version lookups failed; the archived and cited version is
explicitly v1. No claim about a newer revision is inferred from those failures.

## Next obligation and limits

Next derive and challenge the original ORDERED metric-mixed geodesic/source
response using this controlled scalar family. Keep independent metric and
scalar slots until the original attachment, preserve all tensor Jacobians,
ordering contacts, normal contacts and fixed C0, and establish the relevant
joint source/cap topology before exchanging mixed limits. Start with the
smallest actual row and specify its norm; do not jump from this scalar
theorem to a full replica or entropy coefficient.

The state dictionary, normalized state jets, physical gravitational
constraint/interface kernel, E/L selector, surface/current/counterterms,
and feasibility decision before missing real-scalar matter remain open.
The final comparison must remain unfitted. The full goal is ACTIVE and
INCOMPLETE. This batch advances a necessary source-domain step, not a
discovery of quantum gravity or evidence against general relativity.

## Resource and checkpoint record

The user reaffirmed the30% WEEKLY reserve. Stop physics at35% remaining
or unknown, including agents; no generic resume overrides this rule.
The live meter went from75% at18:54:53 to71% at19:20:17UTC. Both agents
and their monitors are closed. Parent monitor12292 was inspected through
19:20:14 and stopped at this checkpoint. No research process is implied
to continue after the checkpoint; the goal remains eligible for later work.

Parent direct-guard gaps18:56:00--19:01:12,19:03:04--19:06:39,
19:06:39--19:08:56 exceeded120seconds. A further gap from roughly19:11
to19:16:09 spanned compaction; its exact first timestamp was not retained
in the compacted tool output, so no precise duration is claimed. Subsequent
direct checks19:16:57,19:17:47,19:19:18,19:20:17 complied. The continuous
45-second watcher did not excuse these direct-check failures. Geometry
review records a170-second initial lapse and source review a133.4-second
lapse; the first local-geometry review complied. All sampled readings
were well above the stop threshold. These lapses must not be repeated:
keep reasoning blocks and tool batches short enough for direct checks.

The [new integrity receipt](../data/derived/holographic-bulk-finite-replica-family-audit-20261028/report-v1.json)
extends the383-file prior lineage and preserves four continuation-head
snapshots. Hash integrity protects provenance, not physical correctness.
