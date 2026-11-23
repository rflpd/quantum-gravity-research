# Negative-Band Panel Check

## Question And Scope

Does splitting [-1.3,-0.3] resolve the late-time inverse-transform discrepancy?
This is a numerical GR plunge control, not quantum-gravity evidence or an
observational black-hole search. Physical source, spin, normalization, clocks,
and 30/60/90M startup ramps are unchanged.

The preceding user-facing status turn was a restatement, not research progress.
This batch re-read the authoritative state and executed the next pending test.

## Execution

New panels [-1.3,-0.8] and [-0.8,-0.3], each with Gauss32 and Gauss64:
192 frequency jobs, 16 concurrent workers, one BLAS/OpenMP thread per child.
All jobs exited successfully; 384 source-array and 192 angular-input hashes
were verified. Parent response hash and local script dependency hashes retained.
Two trajectory integration unit tests passed. No downloads or deletions.

## Findings

All ratios below use interval L2 norms divided by the previous response
covering nominal [-0.3,1.3], not by the tiny negative-band addition.

For the baseline 60M ramp over 320..400M:

| Diagnostic | Ratio |
| --- | --- |
| Fine negative-band addition / previous response | 7.04017e-5 |
| Split Gauss32-to64 change / previous response | 2.70820e-3 |
| Split Gauss64 vs global Gauss128 / previous response | 6.47805e-11 |
| Discrete source-resolution-change envelope / previous response | 1.60660e-11 |

Thus the declared 0.1% impact gate still FAILS: coarse-to-fine change is
0.2708% for 60M, 3.3215% for 30M, and 0.06042% for 90M. The 280..320M
joint gate also fails because the 30M change is 0.1256%.

However, two differently placed fine grids agree closely: global Gauss128
and two Gauss64 panels have the same total number of frequencies but different
nodes. Their maximum late disagreement across ramps is 9.822e-10 of the
previous response. This is useful corroboration of the fine estimate, not
independent physics validation or a rigorous true-error bound. It does not
erase the failed coarse-to-fine checks.

123 source cases exceed the strict relative 1e-8 sampling target, maximum
1.453e-6. Their tiny finite-sum resolution-change impact does not establish
the true source error. These failures remain in the summary.

## Exact Integral Control

For a constant spectrum on [-1.3,-0.3], the exact inverse is
exp(0.8 i t) * sin(0.5 t)/(0.5 t), with value one at zero.
The saved control uses 1601 time samples from 0 to 400M, an absolute 1e-8 gate,
and the same transform implementation as the physical computation.

| Frequency grid | Maximum absolute error |
| --- | --- |
| Global Gauss64 | 0.4043 |
| Global Gauss128 | 5.439e-14 |
| Two Gauss32 panels | 0.4759 |
| Two Gauss64 panels | 7.583e-8 |
| Two Gauss96 panels | 5.232e-15 |

The initial four-time inline check of two Gauss64 panels failed its 1e-8
assertion; the full saved diagnostic retains that failure. The control
supports oscillatory under-resolution as an explanation, but its error is
not a bound for the frequency-dependent physical spectrum.

## Reproduce And Continue

```sh
.venv/bin/python scripts/direct_wave_negative_split.py
.venv/bin/python scripts/direct_wave_negative_quadrature_control.py
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_quadrature_track.py
```

Both runners intentionally refuse to overwrite existing output directories:
`data/derived/direct-wave-negative-split-v1` and
`data/derived/direct-wave-negative-quadrature-control-v1`.
For a fresh reproduction, use a new output directory in a versioned script.

Next: compute Gauss96 per half-panel and compare directly to split Gauss64
and global Gauss128, using the unchanged 0.1% total-impact criterion, all
three ramps, and the decisive 320..400M interval. Do not move the threshold
or reclassify existing failures as passes. After this numerical check, missing
outer tails, observer angular reconstruction and an independent physical
waveform benchmark remain before anomaly testing. No new physics established.
