# Complete sampling report-writer correction

2026-10-24. Preserve the original v1 failed preflight and serialization-only
runner. The v2 runner wrote a complete passing preflight.json but then exited1
when the separate console json.dumps encountered the same NumPy bool scalar.
It did not execute interacting F1. Thus v2 has a valid saved preflight gate
report but a failed command exit; neither failure is hidden.

The v3 source is a separate copy of the original frozen sampler. Its only
changes are: output directory v3; NumPy scalar conversion for BOTH file and
console JSON; provenance adds the new script and this note; the preflight
provenance key follows the actual output directory instead of a hardcoded v1
path. That last bookkeeping issue would otherwise misidentify the preflight
hash after moving outputs. No sample law, seed, count, tolerance, geometry,
physical formula or evaluator setting changes.

Repeat the cheap preflight in the fresh v3 directory, require exact equality
of both free arrays across v1/v2/v3, and compare the complete v2/v3 statistical
and geometry results exactly. Retain a correction receipt. Then use v3 for
the originally predeclared interacting pilot. v1/v2 remain unchanged and
must not be marked successful terminal commands. This is a report/provenance
repair, not a revised statistical experiment or a changed scientific gate.
