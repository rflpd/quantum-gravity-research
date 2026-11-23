# MSA 10025 vs MSA 100004 Residual Check

Last updated: 2026-09-13.

This is the first Mercury-style falsification pass on the Abell 2744 bridge
targets.

## Why These Two

MSA 10025 and MSA 100004 are both high-redshift Abell 2744 candidates in the
local candidate set:

```text
MSA 10025:  z=7.882
MSA 100004: z=7.884
```

Before the 2D check:

- MSA 10025 was the strongest local high-redshift tension object.
- MSA 100004 was the strongest explanation-instability object: dusty compact
  growth and frontier red assembly were nearly tied.

The question was whether the near-tie in MSA 100004 reflected real spectral
physics or weak/unstable 1D evidence.

## Extra Products Downloaded

For MSA 100004:

```text
data/raw/msa100004-spectrum-products/downloaded_msa100004_products.csv
```

For MSA 10025:

```text
data/raw/msa10025-spectrum-products/downloaded_msa10025_products.csv
```

Each bundle includes x1d, s2d, cal, and crf products from JWST proposal 2756.
The downloads are small enough to keep locally for now.

## 2D Trace Test

Script:

```text
scripts/check_2d_spectrum_trace.py
```

Summary table:

```text
data/index/spectrum_2d_trace_evidence.csv
```

MSA 100004:

```text
H-beta:    SNR_2D = -6.03963
[O III]4959: SNR_2D = -7.4353
[O III]5007: SNR_2D = -6.92772
read: 2d-trace-not-supported
```

MSA 10025:

```text
H-beta:       SNR_2D = 3.77066
[O III]4959: SNR_2D = 16.8071
[O III]5007: SNR_2D = 17.49
read: 2d-trace-supported
```

## Interpretation

MSA 100004 is demoted. It remains useful as a high-redshift red/compact control,
but the expected H-beta/[O III] trace is not supported in the 2D spectrum by
this first-pass check.

MSA 10025 remains the stronger local bridge-pressure target. Its expected
H-beta/[O III] complex is supported directly in the 2D spectrum, so the spectral
part of its tension is not merely a 1D extraction artifact.

This is not a black-hole discovery. It is a good example of the Mercury method:

```text
model ambiguity -> rawer-data residual test -> promote or demote
```

## Updated Residual Table

The Mercury-style residual table now includes 2D trace evidence:

```text
data/index/mercury_style_bridge_residuals.csv
```

After adding 2D trace support:

```text
MSA 10025: 2d-supported-frontier-residual
MSA 100004: near-tie-falsified-by-2d-trace
```

## Next Step

MSA 10025 should get the next deeper fit:

1. compare narrow-line vs broadened-line models;
2. test whether the line ratios are normal star formation, dense gas, shock,
   or AGN-like;
3. re-check X-ray non-detection as a physical feature, not a discard;
4. look for repeated spectra or imaging that could constrain variability.
