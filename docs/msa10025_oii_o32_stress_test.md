# MSA 10025 O II / O32 Stress Test

Last updated: 2026-09-13.

This test asks whether the extreme O32 result for MSA 10025 is fragile.

O32 is defined here as:

```text
([O III]4959 + [O III]5007) / [O II]3727
```

The previous classifier gave:

```text
O32 ~= 45.47
```

That result depends on a weak O II window, so it needs stress testing.

## Script

```text
scripts/stress_test_msa10025_oii_o32.py
```

Outputs:

```text
data/index/msa10025_oii_o32_stress_test.csv
data/derived/msa10025_oii_o32_stress_test/o32_robustness.png
```

## Result

The sweep tested 13 line-window sizes and 4 minimum-SNR thresholds.

```text
total stress rows: 52
extreme or lower-limit O32 rows: 48
```

The smallest tested window already gives:

```text
window = 0.035 um
O II SNR ~= 2.98
O32 ~= 21.32 for min SNR <= 2.5
O32 becomes a lower-limit extreme case at min SNR = 3.0
```

## Interpretation

The exact O32 value is not stable enough to treat as a precise measurement.
But the qualitative result is stronger:

```text
[O III] is robustly strong.
[O II] is weak.
O32 remains extreme or becomes an extreme lower limit across most stress tests.
```

This supports keeping MSA 10025 in the extreme-ionization lane.

## Falsifier

MSA 10025 should be demoted if a better extraction or calibrated line model
finds strong [O II]3727 emission that brings O32 down into an ordinary range.
