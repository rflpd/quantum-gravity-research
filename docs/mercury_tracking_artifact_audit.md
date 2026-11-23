# Mercury Tracking Artifact Audit

Date: 2026-09-14. Plan step 3: reference-model debugging. No fitted orbit,
new-physics detection, or string-theory constraint is claimed.

## Result 1: The Gigahertz Outlier Has A Tracking Explanation

Downloaded the earlier-stage station-65 TNF product for the same February pass:

- Archive: https://pds-ppi.igpp.ucla.edu/data/mess-rs-raw/data-tnf/2015/150350725sc236dss65_tnf.xml
- Binary: 15,548,858 bytes; publisher MD5 `c446022946d902379a46c29a16e468fa` verified.
- SHA-256: `a769fd2d1e1536e5ea76434810a283b6d5521f3984dd2270ed0082e041dff084`.
- Coverage: 2015-02-04 07:25:57 to 14:45:00 UTC.
- Manifest: `data/index/messenger_tnf_pilot_manifest.json`.

ODF record 4218 has a five-second count interval, independently decoded from
label-defined Item 21, centered at 14:28:09.500 UTC. The interval endpoints
14:28:07 and 14:28:12 match TNF downlink-phase records 21253 and 21257.
Between them, TNF jumps from 14:28:07 to 14:28:09: the 14:28:08 record is absent.
The phase increases by approximately one second's carrier cycles across those
two elapsed seconds. At 14:28:09, reported Doppler noise is 2,472,874.5 Hz;
the label describes an allowed range of 0 to 1,000 Hz. The pass median is
0.050389 Hz. Noise metadata is not the same quantity as our orbit-model residual.

The endpoint phase accumulation is 33,730,032,821.601265 cycles. A local
trapezoidal integral of the TNF endpoint frequencies gives
42,161,332,821.481415 cycles. Their deficit, divided by the five-second interval,
is 1,686,259,999.976030 Hz. The ODF reference-model residual is
1,686,260,000.005154 Hz: a difference of approximately 0.0291 Hz.

This is strong evidence that the enormous ODF residual is a tracking/processing
discontinuity. It is not a complete TNF-to-ODF reconstruction, a determination of
the hardware failure, or an independent telescope confirmation. The local
trapezoid is a diagnostic approximation, not a proposed correction to the data.
Do not subtract an inferred cycle count from the observation and call it repaired.

All 21,658 downlink-phase records were examined for noise outside the label's
range. Four records meet that condition; only the event above overlaps an
archived pilot Doppler observation at station 65. A 119-record neighborhood,
17 fields per record, agrees exactly between PDS4 Tools and a separate
XML-offset-based `struct` decode. Integer phase differences are calculated
before conversion to floating point, preserving fractional cycles.

Artifacts: `data/derived/messenger_reference_residuals/tnf_phase_audit.json`
and `tnf_phase_outlier_window.csv`. Raw files remain untouched. These are
retrospective quality checks, not a blinded selection rule. No observations
were automatically excluded from a science sample.

## Result 2: A Timing Approximation Produces Two False Spikes

The original ionosphere table ends one station-C60 interval at 10:48:00 UTC
and starts the next at 10:48:00.001. TudatPy 1.0.0's released source uses a
TT-to-UTC routine on the station TDB time in this correction. Independently,
Astropy gives TDB minus TT as 0.000872305 seconds at this epoch; the warning
overrun is 0.000872016 seconds. They agree to about 0.29 microseconds, within
the warning's printed precision. The approximation lands in the table gap,
where the implementation warns and returns zero for the polynomial correction.

Pinned release source, verified against Git blob and recorded with SHA-256:
https://github.com/tudat-team/tudatpy/blob/2300d7fe3d7db4db9a78dd4a9a4a713f614da22d/src/tudat/astro/observation_models/corrections/atmosphereCorrection.cpp

A derived, explicitly diagnostic copy extends the preceding interval by 1 ms.
Coefficients are unchanged, so polynomial normalization also changes very
slightly within that interval. This is not a validated time-conversion fix.
Both original and diagnostic models were rerun on exactly the same 4,721
uncompressed observations, with identical times, values and link identifiers.

| Observation UTC | Original residual (Hz) | Diagnostic residual (Hz) |
| --- | ---: | ---: |
| 2015-02-04 10:47:57.500 | -1.79338360 | 0.02012634 |
| 2015-02-04 10:48:02.500 | 1.82993317 | 0.01642227 |

The other 4,719 saved residuals are unchanged at the numerical precision of the
run. The six boundary warnings disappear in the diagnostic. This isolates the
paired spike to correction handling; it does not validate all timing, spacecraft
forces or other residuals. The gigahertz outlier is retained in both runs.

Audit: `data/index/messenger_media_boundary_audit.json`.
Comparison and figure: `data/derived/messenger_reference_residuals/`
`boundary_diagnostic_comparison.json` and `boundary_diagnostic.png`.

## Reproduction

Run from `/home/rfl/jwst`, using the environments documented in
`mercury_reference_model_results.md`:

```bash
.venv/bin/python scripts/fetch_messenger_tnf_pilot.py
.venv/bin/python scripts/audit_messenger_tnf_phase.py
.venv/bin/python scripts/audit_messenger_media_boundary.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --media --compression-ratio 1 > data/derived/messenger_reference_residuals/feb_media_c1.log 2>&1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --media --compression-ratio 1 --ionosphere-boundary-diagnostic > data/derived/messenger_reference_residuals/feb_boundary_diagnostic.log 2>&1
.venv/bin/python scripts/audit_messenger_media_boundary.py --compare
.venv/bin/python -m unittest discover -s tests -p 'test_messenger_*.py'
```

The TNF audit requires the original uncompressed reference CSV; generate it
with the original-control command first if rebuilding from only raw products.
The raw archive initially timed out during TLS negotiation; retry succeeded.
Checksum verification, not a successful HTTP connection, establishes completion.

A local source/results checkpoint is stored as
`data/verification/mercury_artifact_checkpoint_20260914.tar.gz`, with an adjacent
SHA-256 file. It preserves this stage's scripts, tests, documentation, small
decoded products, manifests and reference-model outputs. Large raw inputs remain
outside the snapshot and are identified by the included download manifests.

## Remaining Gate

Nine focused tests cover interval parsing, diagnostic scope, observation identity,
phase precision/rollover and invalid inputs. Both actual reference runs completed.
Six existing dilaton-map tests are separate algebra checks, not observational tests.

Next: validate full station TDB-to-UTC conversion and a documented boundary
policy, implement spacecraft antenna phase centers/attitude, and reproduce a
short-arc orbit fit with nuisance parameters. Other residual excursions remain;
resolving these two artifacts does not make the full February arc science-ready.
Then assess parameter identifiability and freeze genuinely unexamined arcs before
testing any extra-force or dilaton model. Steps 4-10 remain incomplete.
