# Local Parameter Export Roundtrip

## Test

Link a minimal diagnostic driver to the frozen GCC13/Boost1.55 core objects.
Evaluate the unchanged staged model, capture all43 indexed native parameters
using hexadecimal long-double output, then call the released Save_parfile.
In a separate process, reconstruct from that export and evaluate once with
the same timings, calibrations, numerical settings and parameter values.
No fit, parameter adjustment or repeated export cycles were used.

The first driver output was required to match the frozen Boost1.55 residual
TSV before the second process was started. No core/header changes were made.
The output directory was new and exclusive, so Save_parfile did not overwrite
any input or historical artifact.

## Observed Result

- All43 indexed native parameter encodings are identical before/after.
- No parsed parameter-file field changes; comments/whitespace are ignored.
- Full12474-row residual TSV bytes are identical.
- Maximum residual change and whitened difference norm are both zero.
- The same failed publication-reproduction result remains: norm0.2340353711,
  chi-squared drift-0.10406543655.

This closes the local export/reload hypothesis for this frozen state. It does
not prove lossless export for all possible parameter states, capture every
internal runtime variable, or recover the author's historical state. Do not
generalize the result into a universal serialization guarantee.

## Next Scientific Decision

Stop repeated compiler, Boost and export controls absent specific new evidence.
The reproduction mismatch is unresolved, not a GR violation. Next run one
predeclared symmetric SEP_D response diagnostic around zero with all nuisance
parameters fixed, solely to compare this specified model's response scale with the
observed reconstruction discrepancy. Choose and record the perturbation
before evaluation; check its symmetry/nonlinearity without a step-size sweep.
Do not fit the mismatch, quote a new SEP constraint, or relax reproduction
gates. This is a diagnostic of the obstacle's relevance to the intended test,
not a way around the obstacle or a claim of quantum-gravity evidence.

## Artifacts

`data/derived/pulsar-sep-roundtrip-v1/` contains the exported file, native
parameters, both residual tables, logs, hashes and audit. Scripts:
`scripts/pulsar_sep_roundtrip.cpp`, `scripts/pulsar_sep_roundtrip.py`, and
`scripts/pulsar_sep_roundtrip_audit.py`. Evaluation94249terminal0; no active
jobs. Original source/data and all failed/rejected controls are retained.
Full research objective remains active; no discovery established.

Verification:60pulsar regression tests passed in21.055s (89631terminal0),
including exact roundtrip audit replay. Scientific reproduction remains failed.
