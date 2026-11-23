# Full Non-Polynomial Source Cache

## Completed Batch

The preceding source pilot was concrete progress. This batch extended its
unchanged direct symbolic/rational construction to all2313 existing training
coordinates. Each point retains independent mpmath differentiation and
complex-step production comparisons at100/120 digits. No spectral coefficient
vector or matrix-times-coefficients source was introduced.

- All2313 points passed the frozen60-digit agreement and1e-70 normalized
  error gates; no failures and no zero-source-only controls.
- All six pilot records match exactly.
- Maximum normalized mapped-metric-derivative difference:3.735181612e-98.
- Maximum normalized source difference:1.948755652e-99.
- Normalized differences mean abs(actual-exact)/(1+abs(exact)), not pure
  relative errors for tiny source components.
- Full fresh2313-point replay passed: every point JSON, source-array entry
  and complete report matched exactly. This was not a hash-only verification.

Build session80409 and replay41067 both exited0. Both used32 configured worker
processes, with BLAS thread environment settings of1; total hardware-thread
occupancy was not measured. No source-fit job was launched in this batch.

## Frozen Fit Protocol

`docs/sgb_nonpolynomial_fit_protocol.json` was written before any fit to this
target. Retain all three existing resolutions, both raw/corrected arms and two
repetitions per arm. Use existing designs/weights and fixed gelsy cutoff1e-11.
Require the source replay receipt and existing design audits before solving.
Recover parameters at100/120 digits, then compare against the new analytic
target at all original18 and frozen30 diagnostic points. Preserve all ranks,
precision disagreements and non-monotonic outcomes. Reserved24 remain unused.

## Weight Audit

Before fitting, `scripts/sgb_nonpolynomial_weight_audit.py` checked exact rational
source rounding against the60-digit cached values, then computed per-component
raw maxima and weighted maxima/L2 norms using the unchanged inherited weights.
The audit and full report replay both passed (sessions22954 and91703).

Ratios of new to old polynomial source component weighted L2 magnitudes:

| Mixed component | New / old |
| --- | ---: |
| 00 | 0.3020618723 |
| 03 | 0.3637601642 |
| 11 | 0.2926154837 |
| 22 | 0.1959637382 |
| 12 | 0.2077851791 |
| 21 | 0.1793348748 |
| 33 | 0.1951628583 |
| 30 | 0.4389035753 |

Weighted-maximum ratios range0.13798..0.63925. The new source has smaller
component magnitudes but this says nothing by itself about approximation
difficulty. Keep weights fixed for controlled within-target comparisons.
Do not compare absolute residuals across targets as equally normalized tests.
The inherited weights are neither an observational noise model nor an invariant
tensor norm; this audit does not validate them as an optimal fitting objective.

## Reproducibility

Cache script: `scripts/sgb_nonpolynomial_source_cache.py`.
Directory: `data/derived/sgb-nonpolynomial-source-cache-v1/` contains all point
JSONs/checksums, manifest, exact rational and decimal source arrays, report and
manual successful replay receipt. Checkpoints allow interrupted builds to
resume after hash checks; completed builds require read-only verification.

Source archive SHA256:
`b5b2f3555d3fed5c425ad33efbbf6b0b83ac58cef0e94441819b07445762097d`.
Source report SHA256:
`e7134c73b18dd670c6b3c620c5d4b5e6183a7a3cbde86c195ebc2ad1cd7107d3`.
Weight report: `data/derived/sgb-nonpolynomial-weight-audit-v1/report.json`, SHA256:
`41ad695bcf47194a5cc13b3a0167443bcfac65f53ab855e91cb740ea3fe0d358`.
Frozen fit protocol SHA256:
`505bf7d92251d736c1faa3c695fabaec3f518dd229a48cda9bb31d2c247511ed`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_source_cache.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_weight_audit.py --verify
```

Next execute the frozen12 fits and their recovery/analytic-target diagnostics.
This full source cache qualifies test inputs under the recorded checks, not
solver convergence, physical-source solutions or general boundary handling.
Nonzero boundary/charge controls remain outstanding. No new physics or
observational discovery, and no GR/quantum bridge has been established.
