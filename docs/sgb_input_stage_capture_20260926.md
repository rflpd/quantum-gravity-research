# Retained Input-Stage Precision Failure

The corrected audit starts from the actual rounded fitted targets and
expanded operators. Both match the degree26 captured inputs exactly at
all13 prescribed points. Added target-rounding and fresh-source deltas
are separate, with the signed telescoping closure checked.

Per-point90/110 results are retained before the global acceptance check.
There are160 failures of exact40-digit string agreement:80 operator-delta
and80 source-delta entries, all at the10 added points. The other five
stages agree, and all stages at the three original-cache points agree.
Largest absolute90/110 gap is2.257533587e-84. Many failed values themselves
are of order1e-70 to1e-81: subtracting nearly equal quantities consumes
the working precision needed for40 significant digits of the difference.
This is a numerical diagnosis, not evidence of a physical anomaly.

Full replay matches every saved point and report exactly, including the
same160 failures; exit status remains1 because the acceptance gate fails.
Do not describe that as a successful precision audit.

## Captured Scales

Max absolute110-digit stage values, for diagnostic context only:

| Stage | Maximum |
| --- | --- |
| Stored fitted expanded residual | 4.86801e-8 |
| Basis/expansion delta | 2.88775e-10 |
| Cached operator delta | 8.28558e-12 |
| Added target-rounding delta | 6.06455e-15 |
| Cached versus fresh source delta | 9.16979e-13 |
| Coordinate consistency delta | 7.23986e-11 |
| Fresh consistent residual | 4.87047e-8 |

These are maxima over different points/components, so they must not be
summed as an error budget. Fixed-field effects do not establish how input
changes would alter a refit. No globally dominant cause is qualified while
the prescribed full precision agreement remains unmet.

## Artifacts And Next Step

Script: `scripts/sgb_input_stage_capture.py`.
Directory: `data/derived/sgb-input-stage-capture-v2/`, containing report.json
and13 point JSON files with both precision vectors, closure errors and
explicit failure locations and gaps. Source/input hashes are retained.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_input_stage_capture.py --verify
```

This completed, reproduced the failure and exited1. Original v1 remains
unchanged. Next evaluate the corrected stages at140/160 digits in a new
version, retaining the same40-digit agreement and closure requirements.
The captured cancellation sizes justify higher precision rather than a
looser gate. Keep starting inputs identical and preserve the90/110 result
as a control. No new fit, qualified metric or new physics.
