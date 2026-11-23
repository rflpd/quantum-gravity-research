# Exact current-baseline noise capture passed

The five-case protocol in `pulsar_sep_noise_capture_protocol_20260925.md`
was frozen before execution. All five instrumented evaluations completed:
zero and quadrupole7 at relative shifts -1,+1,-0.5,+0.5. Each output is
byte-identical to its corresponding original nuisance-batch residual file.
All 12,474 pre-noise emission times and BATs are hexadecimal-identical
across the five cases. Thus the observed full timing response difference
is not accompanied by any changed pre-noise orbit/delay solution here.

Capture includes exact pre- and post-noise emission times, BATs, eight
noise parameters, spin coefficients, Doppler factor, reference, phase-zero
offset, spin period, actual centering weights, errors and pulse integers.
Only a separate instrumented compute object was rebuilt. All other core
objects and the fixed-pulse driver were reused. Original outputs and the
failed derivative qualification were not modified.

Artifacts: `data/derived/pulsar-sep-noise-capture-v1/` contains frozen
protocol copy, instrumentation diff, compile/link/evaluation logs, five
exact captures, paired residuals, and input/output SHA-256 receipt.
`scripts/pulsar_sep_noise_capture.py` refuses an existing output directory.
No evaluator processes remain. Disk reserve remains approximately119GiB.

Verification: all72 pulsar SEP regression tests passed in28.972seconds.
The capture test checks all source/output hashes, case count, unchanged
header and unselected noise fields, row identities, weights/errors/turns,
and byte-identical paired residuals. Scientific qualification remains failed.

Next execute the already specified independent 60/90-digit replay using
these captures. Compare two branches: (1) exact captured post-noise changes
through stable spin-phase differences, and (2) ideal stable sinusoidal
delay differences through the same algebra. This separates post-noise
phase subtraction from emission-time rounding and noise evaluation, within
the captured model. Preserve phase-zero and actual centering in both.
Compare full vectors with original perturbation-minus-zero residuals.

This is a numerical localization result, not a new physical effect. It
does not yet qualify quadrupole7 or oman, provide full nuisance projection,
resolve published-residual reproduction, or establish a gravity constraint.
