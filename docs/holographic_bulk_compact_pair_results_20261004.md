# Exact Compact Probe Results

October 4, 2026. The full reconstruction goal remains ACTIVE. This batch
adds an exact causal external probe, a qualified finite-region test, a
joint cap/initial-slice argument, and a source-centered numerical repair.
It does not complete the selected graviton diagram or establish new physics.

## What Changed

The [protocol](holographic_bulk_compact_pair_protocol_20261004.md) uses a
smooth compact external boundary source in the original right wedge.
Its exact advanced scalar and analytic jet are computed from the future
root of the delta-double-prime kernel. No finite scalar contour width is
introduced. This avoids the known lost-contact approximation without
changing the actual Euclidean prepared state.
The dimension-three scalar here is the auxiliary/composite source leg;
it is not a new fundamental matter field or a change of the fixed model.

At three fixed cap observations, the direct finite Lorentzian volume
agrees with all six directed faces. The finest first-observation tensor
norm discrepancy is1.41282e-7; every component passes1e-4. Independent
source refinement changes volume/boundary by1.08714e-5/1.38671e-5;
vertex refinement changes them by5.39583e-6/8.49729e-8. Thus the direct
agreement alone is not a precision certificate. Omitting the initial
face changes the result by12.44%. Reflection error is2.23e-15.

The first volume component in the analytic Lorentz observation basis is
`0.266712149362598-0.121887640641206i`, with no canonical G multiplier.
These intermediate components are not observables or entropy values.

The independent delta-root differentiation agrees at three nonzero
points to3.06e-16 or better. Scalar trace and coordinate/derivative checks
pass. The small-depth coefficient approaches `-pi*j_P/2`; a nonzero
subleading differential coefficient is included. The qualified
[compact report](../data/derived/holographic-bulk-compact-pair-v3/report.json)
passes13gates and full replay.

## Analytic Review

The [finalized review](holographic_bulk_compact_pair_review_20261004.md)
corrects the explanation of the radial sign: infinity is the UPPER
radial face; the minus sign follows from advanced-source normalization.
The initial face is lower. The proposed signs themselves survive.

For fixed positive cap width, joint bounds justify inserting
`A_eta=H[F]+J_eta` into the unbounded initial-slice pairing. This was not
licensed by the earlier fixed-observation theorem. The full Euclidean
TT kernel has an integrable1/d short-distance singularity. Combined with
a two-depth boundary estimate and source-free initial collar, this also
justifies removing eta from the INITIAL PAIRING, whose paired J term
vanishes in that limit.

The review defines an ordered Lorentz-first functional, not an arbitrary
common-regulator six-dimensional limit. The cap-bilinear uniform endpoint
jet estimate remains open. The project audit is not external expert
review; originality is unestablished.

## A Failed Grid and Its Repair

The [radial-collapse protocol](holographic_bulk_compact_collapse_protocol_20261004.md)
compares the complete outer face with a directly evaluated, unfitted
`-H[P_j]`. At r32 its apparent target difference is about.039, but face
refinement changes the radial answer by.001701, failing1e-4. The initial
face is worse: order128-to192 changes it by2.3066 in relative norm.
Internal source refinement is about4.12e-11 and does NOT rescue that
failure. The [failed report](../data/derived/holographic-bulk-compact-collapse-v2/report.json)
is retained and its failure reproduces. CLI exit1 is intentional after
successful replay because its qualification gate remains false.

The [polar-coordinate repair](holographic_bulk_compact_polar_protocol_20261004.md)
uses source-centered light-cone coordinates at the SAME finite initial
slice and radial cutoff. It integrates the time-source derivatives on
their natural compact interval instead of resolving thin curved regions
indirectly. Independent coordinate, Jacobian, cutoff and per-source
gradient tests protect normalization and orientation.

At r32 the source192/angular48 initial-face tt component is
`-0.01891281284956125+0.02775918863597214i`.
Source128-to192 and angular32-to48 relative changes are
2.59173e-9 and1.15371e-12. The r16-to32 and r32-to64 cutoff changes are
4.99995e-5 and1.93640e-6, distinct from quadrature errors. No infinite-radius
value or certified error bar is fitted. The
[polar report](../data/derived/holographic-bulk-compact-polar-v1/report.json)
passes4gates and full replay. This repairs the initial-face computation,
NOT the separate radial-face qualification failure.

## Failure Preservation and Replay Policy

- Pair v1: native tuples did not match JSON lists in replay metadata.
- Pair v2: one derived component error changed by1.01e-16, exceeding
  the old comparator's inappropriate1e-18 absolute floor for that
  cancellation diagnostic. Raw component replay checks did not fail.
- Pair v3: metadata is JSON-native; only explicitly named diagnostics
  have a1e-14 roundoff floor. Raw physical arrays retain the old
  relative2e-10/absolute1e-18 policy, and hashes/metadata stay exact.
  Regression tests reject substantive diagnostic changes, raw-array
  changes and provenance changes. Physics gates were not loosened.
- Collapse v1: a NumPy boolean caused serialization failure. Its
  partially written report and exact script snapshot are retained,
  explicitly NOT treated as a valid JSON report. Current writers serialize
  completely before opening the exclusive output file.
- Collapse v2: serialization repaired; scientific refinement still FAILS.
- Coarse source and face orders, including nonmonotonic apparent agreement,
  remain in their reports. The existing .venv lacks SymPy; execution uses
  the already working system python3, with no package changes.

Pair v1/v2 original script and test contents are available as
`source_snapshot.py` and `tests_snapshot.py` in their respective report
directories. The test snapshots were reconstructed from the recorded
patches and verified byte-for-byte against the original report SHA values.
To audit superseded provenance, resolve those two original logical paths
to their same-version snapshots. Do not compare them to the current files
and conclude an unexplained data loss. Existing frozen earlier research
files were not edited or deleted.

## Reproduction

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_pair.py --verify --workers 8
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_collapse.py --verify --workers 13
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_polar.py --verify --workers 12
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_compact*py'
```

The second command intentionally returns1 after verifying the retained
failed experiment. The other report commands and21focused tests pass.
A final263-test bulk regression run passes, including those21focused tests;
these counts are not additive. All parent sessions are terminal and the
reviewer is finalized and closed. The earlier broad548-test checkpoint
is historical, not rerun in full here.

SHA-256 receipts:

```text
pair-v3 d73d751b044a75c9e167e43e18ae4e9bcbd73fce1d050b3c1809fcde4a3dfb2a
collapse-v2 f7cebc88d9153596560d336db80156827de3c13d418f3720d7c255623a764574
polar-v1 f5709b6f7fe6d230d7cb25b27ed03a813025b8124c9a51864e3ce128a149ca2f
review ecaed3012c340779a666acb690f061d4bc2b13a64be6833d18777c7931f3f70a
```

## Next Decision

Prove or refute the compact external scalar's uniform endpoint jet bound,
then assess the original two-vertex common limit. The
[next-step derivation](holographic_bulk_compact_scalar_next_20261004.md)
states a concrete Cauchy-transform route for independent challenge.
Repair or replace the failed radial-face quadrature before quoting a
qualified full compact numerical collapse. The actual modular weights,
infinite range, endpieces, physical surface term, Q=L A, same-order ledger,
state mapping and feasibility gates remain required by the full goal.
The selected mechanism is already in
[Bhattacharya and Parrikar, sections4.2-4.3](https://arxiv.org/html/2512.11754v2),
rechecked October4. This batch is reproduction/method development, not
a claim of a newly discovered gravitational effect.
