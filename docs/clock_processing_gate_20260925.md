# Clock Processing Source Gate

## New Evidence

The literal header script name is publicly present in
[INRIM/tock-2025-analysis](https://github.com/INRIM/tock-2025-analysis).
Pinned commit55a0cff6a87d5db7ea18ea55606895c62802acf6 explicitly targets2025,
including its configured dates. It is NOT established as the producer of the
2023 archive. A filename match is insufficient provenance. Its06 script chains
links and normalizes nominal ratios, then exports with the tintervals writer.
Its07 script is a separate processing stage with redshift corrections, daily
averages and exclusions; its existence does not show these were applied to our
archive. No downloaded code was executed or imported.

Five source/commit files retained with URL/time/SHA256 receipts in
`data/raw/clock-processing-source-v1/`, fetched by
`scripts/clock_processing_source.py`, total29930bytes.

The related [tintervals implementation](https://raw.githubusercontent.com/INRIM/tintervals/2064db12777df78bc87f68f7710a47176192c2e1/src/tintervals/rocitlinks.py)
at commit2064db12777df78bc87f68f7710a47176192c2e1 was inspected as text/AST.
Original retained as `rocitlinks_2064db1.py`, SHA256
`1f508671bd0f16d6446992c965e0c128b673f76841f7ec35c3f7c3f5dd6c7bbe`.
Acquired2026-09-25 via the pinned raw URL above, bounded1MiB/30s.

## What The Library Actually Does

- `save_link_to_dir` formats MJD with six decimal places.
- It writes `interval` only when link.step differs from1; omission can therefore
  be an intentional serializer default, not evidence of an unknown grid step.
- `load_link_from_dir` defaults to retaining positive flags and rounding time
  tags to seconds; it can remove duplicate tags. We have not run that loader.
- `chain` intersects internal timestamps and propagates the minimum flag,
  combining scaled comparator outputs. It does not establish independent errors.

These source facts are consistent with our observed file structure. They do
not prove which historical code version or settings were used. In particular,
step1 is not proof of a rectangular one-second measurement kernel; serialization
and physical counter weighting remain distinct. The saved rounded timestamps
may permit recovery of an intended integer-second grid if that grid is separately
established; do not infer physical timing uncertainty solely from text precision.

## Paper Cross-Check

[The2026 paper](https://arxiv.org/html/2604.27963v1) states that PTB's E2/E3
transitions share the same physics package and were operated interleaved.
Their local comparison is not a pair of independent instruments. It also says
the concurrent ICON campaign reused NPL/PTB Sr measurements, so those releases
would not provide an independent replication sample. PTB-Sr3's known offset
was not expected to significantly alter its instability; our conservative
discovery quarantine is not a claim that all its data are scientifically useless.

## Decision And Next Bound

The prior timing turn was progress. This source audit changes its interpretation:
do not treat86.4ms serialization precision as established acquisition error,
and do not discard flag1 data contrary to the release's convention. Exact2023
producer version, physical counter weighting and interleaved servo response
remain unresolved. No amplitudes analyzed and no additional campaign acquired.

Next test identifiability at the network level before spending more effort on
small implementation details: build the channel/clock incidence matrix from
metadata, distinguish same-species and differential-species responses, and
establish which proposed couplings are absorbed by unrestricted per-clock
oscillations. If independent noise/calibration is essential, state that precisely
instead of assuming more pairs create independent evidence. This algebraic gate
does not require guessing counter defaults. Only after it passes should exact
processing reconstruction or a calibrated low-frequency signal fit proceed.
No jobs remain running; no new physics or published-result refutation.
