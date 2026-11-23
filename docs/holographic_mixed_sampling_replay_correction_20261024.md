# Saved-sample replay writer correction

2026-10-24. The first replay completed its calculations but exited1 when
JSON encountered a NumPy boolean in the geometry gate. Preserve the first
replay script and truncated replay.json. This failure does not alter the
successful preflight or interacting pilot, which had already completed.

A separate replay_v2 script changes only serialization/provenance and its
output filename. It uses holographic_json_records.py to encode NumPy scalar
metadata BEFORE opening an output, with nonfinite values rejected. This
shared writer is available to future scripts so the same report-writer
defect need not be rediscovered. Prior frozen scientific code is not changed.
No source samples or F1 evaluations are rerun; the saved observations,
statistics, geometry, thresholds and hashes are replayed unchanged.
