# Exact-input phase replay isolates a small numerical effect

Previous completed batch: progress (precision assessment). Initial capture
82713terminal0 produced identical baseline bytes, but its fractional-stage
instrumentation read turns before assignment. Retain phase-v1 and its script
as superseded diagnostic artifacts, NOT valid scientific input. Corrected
phase-v2 writes zero placeholders in fractional initialization without reading
turn storage; final-stage turns remain actual values. This was our capture
bug, not an allegation against the published model.99553terminal0.

Corrected capture patch and inputs under data/derived/pulsar-sep-phase-v2.
Only one translation unit recompiled; original source and objects untouched.
Parameters/runtime unchanged. Corrected residual TSV byte-identical to the
original failed baseline. Hexadecimal %La exports preserve native values.
Both stages retained; independent arithmetic replay uses final phase-2 only.

Independent native C++ replay matches all12474captured native residuals exactly
(zero mismatches). It preserves supplied expression order, including different
Doppler-factor placement in phase0, and existing weighted centering. It does
not repair or reinterpret those expressions. Python Decimal replay promotes
the exact hexadecimal input values, then computes that same formula at80and
120digits. Cross-precision maximum difference2.6772e-66us.

Maximum high-precision versus native phase-only difference0.0247323544ns
(24.73ps), weighted norm0.00050362497. This is a measured difference of this
component at fixed rounded upstream inputs, not merely the prior scale
estimate. It exceeds the frozen8.0291e-5norm gate (~6.27x), but is far smaller
than full reference mismatch norm0.2346268 and maximum18.94ns. By the triangle
inequality replacing this component alone cannot reduce that norm by more
than0.000503625. It cannot resolve the failed reproduction.

Captured weights sum0.9999988381426874, not exactly1. Replay intentionally
uses them without renormalization, matching the existing code's mean removal.
Do not change weights to force agreement. This sum is not by itself evidence
of a biased published fit. Native replay and high-precision replay share the
same weights, turn numbers and emission times; upstream integration, timing
calibration, parsing and physical equations were not independently recomputed.

Receipts:data/derived/pulsar-sep-phase-replay-v1/checks.json, native.log.
Scripts:pulsar_sep_phase_capture_v2.py/.inc, pulsar_sep_phase_native.cpp,
pulsar_sep_phase_replay.py. No new data downloaded or packages installed.
No discovery or successful published reproduction. No active jobs.

Next: close final-phase arithmetic as the dominant19ns explanation. Cost a
bounded upstream reference check: capture fixed emission-time/interpolation
inputs before RN_PL and compare an independent interpolation evaluator or
orbit integration component at unchanged native boundary inputs. Prefer an
existing library; identify exact source boundary and expected gain first.
Keep calibration uncertainty separate. Do not globally change scalar types,
resume unbounded grid refinement, fit physical parameters or loosen the
failed reproduction criteria. Full research goal remains active.

Verification:40pulsar tests pass in14.116s (14671terminal0), including exact
hex-value cases, both Decimal replays and fractional-stage placeholder checks.
