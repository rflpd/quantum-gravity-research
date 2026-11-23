# Normalized population control results

## Outcome

Evaluated the predeclared artificial normalized population against actual
injection draw densities. This advances beyond the preceding self-density
bookkeeping test. It does not establish an astrophysical population, production
analysis reproduction, quantum-gravity constraint or discovery.

Scope: `docs/gw_population_control_scope_20260924.md`.
Code: `scripts/gw_population_control.py`.
Immutable output: `data/derived/gw-population-control-v1/result.json`, with
source, script and scope SHA256 values. Original source is unchanged and
rehashes to the previously verified release checksum.

## Measurements

- Stored injections: 2,504,653.
- Within the predeclared target support: 192,788.
- Within support and selected by diagnostic cuts: 138,799.
- Independent quadrature normalization: 0.9999999999999998.
- Selection estimate for this artificial population and diagnostic cuts:
  0.11604327101587357 (approximately 11.60%, conditional on support assumptions).
- Weight-concentration ESS: 1555.6416146671334, NOT calibrated estimator variance.
- Largest selected importance weight: 1.1359757096166703% of the total.
- Direct long-double versus log-space sum relative error: 8.324992171321322e-15.
- Maximum polar versus Cartesian log-density-ratio discrepancy:
  3.552713678800501e-15.

The substantial difference between selected count and weight-concentration ESS
is a practical warning: row count alone overstates information. A single row
contributes over 1% of the estimated selection. Do not turn the ESS into an
uncertainty bar without accounting for the mixture sampling design.

The Cartesian target is evaluated independently as the product, for each spin,
of `1/(4*pi*0.8*a^2)`. The proposal is transformed with the polar Jacobian.
This checks coordinate algebra using the same rows, not an independent injection
campaign. No Cartesian source file was downloaded.

## Verification and limits

Two unit tests pass (independent normalization and support/density checks).
The full run asserts normalization, coordinate agreement and independent-sum
agreement. Full-file replay reproduces retained JSON exactly.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_population_control.py --test
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_population_control.py --verify
```

Extrinsic variables retain the injection distribution; no inclination factor
was added to the intrinsic mass/redshift/spin ratio. The cuts remain diagnostic
SNR>10 OR any FAR<0.25/year. Exact authors' production cuts and proposal support
are not certified. Presence of stored rows cannot establish complete proposal
support, particularly for omitted injections. No fitted parameters or scan over
control distributions, additional downloads, installs, deletion or sampler runs.
Cumulative acquisition remains 3,590,815,143 bytes.

## Next action

Trace the largest contributions to specific injection rows and observing-run
branches; examine whether their leverage comes from target/proposal mismatch,
mixture weights, or proximity to support boundaries. Preserve the frozen
control and do not clip weights or tune its support to improve diagnostics.
Obtain the release's proposal-support and mixture-variance definitions before
using this calculation in population inference. The ultimate discovery goal
remains open; known heavy-curvature results are unchanged.
