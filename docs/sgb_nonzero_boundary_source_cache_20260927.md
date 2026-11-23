# Full Nonzero-Boundary Source Cache

## Completed Batch

The preceding six-point pilot made concrete progress. This batch expanded the
unchanged quadratic-field source construction to all2313 training locations,
then replayed every point. The exact true-horizon dependence remains stored as
rational pairs A,B and rational d, representing A+B*sqrt(d), not a rounded
horizon or a rational-only surrogate.

- All2313 points pass100/120-digit checks with60-digit source agreement.
- All259056 direct metric-entry/derivative reconstruction identities pass.
- All six pilot records match exactly; no failed or zero-source-only points.
- Maximum normalized metric-derivative difference:4.753594e-101, rounded upward.
- Maximum normalized source difference:8.003049e-94, rounded upward.
- Normalization is abs(actual-exact)/(1+abs(exact)); gate fixed at1e-70.
- Build73877 and full fresh reconstruction replay5022 exit0. Every point JSON,
  source-array entry and full report matches exactly.

Source construction/replay used32 configured workers. This is not a measured
total hardware-thread count. All required sessions are terminal.

## Exact Binary64 Rounding Certificates

All18504 source components were evaluated at100/120 digits, converted to
binary64 and compared with the60-digit cache converted to binary64: all agree.
More strongly, every conversion was certified against exact midpoint bounds
between the candidate float and its two neighbors.

For A+B*sqrt(d), exact comparison with a rational midpoint reduces to rational
sign tests and, where needed, comparing B^2*d with A^2 after accounting for
signs. No floating square root enters this certificate. Midpoint equality is
accepted only for the even significand. The positive nonsquare rational d was
checked with integer-square-root tests on its reduced numerator/denominator.

Eleven controls cover rational values, positive/negative radicals, zero,
both neighboring ties-to-even, wrong adjacent floats and NaN rejection.
All pass; zero source conversion failures. Build87994 and full replay72431
exit0 with exact report and binary64-array equality. Extreme finite/overflow
boundaries are deliberately unsupported; none occur in these sources.

This certifies conversion of the RAW algebraic source values only. It is not
an exact-rounding certificate for later weighting operations, a numerical
fit, physical accuracy or general solver convergence.

## Frozen Fit Protocol And Weight Audit

`docs/sgb_nonzero_boundary_fit_protocol.json` was frozen before any new fit:
all three retained resolutions, both arms, two repeats each, unchanged weights,
fixed gelsy1e-11, proper-map100/120-digit recovery and original18+frozen30 field
diagnostics. Six boundary angles will also compare fitted c/null/kappa/omega
against1,0,1/10,-(1-1/R)/2. Do not force those target constants onto fitted fields.

Pre-fit inherited-weight audit and replay pass. Weighted source-component L2
ratios relative to the OLD polynomial target are:

| Mixed component | New / old |
| --- | ---: |
| 00 |0.6676557460|
| 03 |1.0679804892|
| 11 |0.7005846318|
| 22 |0.0930877849|
| 12 |0.2979171736|
| 21 |0.0830743119|
| 33 |0.3402163883|
| 30 |4.7294145741|

Weights remain fixed. These scales are descriptive, not an observational noise
model or invariant norm. Cross-target absolute residuals are not equivalently
normalized measures of accuracy. The full report retains raw and weighted
component maxima as well. No new source fits have run in this batch.

## Artifacts

Scripts: `sgb_nonzero_boundary_source_cache.py`, `sgb_quadratic_rounding.py`,
`sgb_nonzero_boundary_rounding.py`, `sgb_nonzero_boundary_weight_audit.py`, all
under `scripts/`. Outputs under `data/derived/`:

- `sgb-nonzero-boundary-source-cache-v1`: point JSONs/checksums, exact algebraic
  pairs,60-digit values, manifest/report and successful replay receipt.
- `sgb-nonzero-boundary-rounding-v1`: all18504 certified binary64 source values,
  certificate report, controls and provenance.
- `sgb-nonzero-boundary-weight-audit-v1`: complete pre-fit component scales.

Source archive SHA256:
`8ab96e4f3a616dd8bb4e0e69b5cab56dbd73b5977a47e5ba10618b6c0f2f02f7`.
Source report SHA256:
`ee30faf5c2d9b8a8266b2e0c33772eee52af8e822b858de51949a3fdc7435824`.
Rounding report SHA256:
`6fdb98d72f53b80e5810d5be65443837060d5b69033465a4310992aa1d785011`.
Weight report SHA256:
`3862df8ec210bb0b88b307b4a9a0555648a0eba33365114672065209be53525b`.
Fit protocol SHA256:
`775a444f07e59d313a13328caaa5f8e843adb891e423e05795bfaff6bf8b925a`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_source_cache.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_rounding.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_weight_audit.py --verify
```

Next execute the frozen12 fits, recover fields and compare both interior and
nonzero boundary functionals. No proof of exact rounded-map representation,
general boundary qualification, physical-source prediction, new physics or
GR/quantum bridge exists yet. c is not established electric/ADM charge.
Reserved24 remain untouched and all earlier failures remain retained.
