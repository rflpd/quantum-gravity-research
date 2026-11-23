# Sampling preflight serialization correction

2026-10-24. The first frozen sampler preflight exited1 while writing
preflight.json: `TypeError: Object of type bool_ is not JSON serializable`.
The numerical preflight completed far enough to save preflight-free.npz;
the report is truncated and is NOT a successful gate receipt. No interacting
F1 evaluation or sample selection occurred. Retain the script and both files
in data/derived/holographic-mixed-sampling-v1 unchanged.

A separate runner changes only output location, JSON serialization of NumPy
scalar types to their Python values, and provenance to include this adapter
and correction. It runs the same frozen preflight, seeds, counts, formulas
and thresholds into holographic-mixed-sampling-v2. Require exact elementwise
equality of both retained free arrays between the failed and corrected runs.
The scientific sampling protocol is unchanged; no gate is loosened. Use the
runner for subsequent pilot execution in v2. The truncated original record
must remain retained even if the corrected preflight succeeds.
