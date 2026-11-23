# Two-Sided Approach To Zero Frequency

## Executed Samples

Computed raw source coefficients at both signs of omega=0.04,0.02,0.01,
0.005,0.0025,0.00125. Twelve concurrent jobs, unchanged spin 0.7, m=2 and
three startup windows. No evaluation at omega=0 and no conjugate assumption
for the complete fixed-m spectrum. All twelve cases completed; the largest
source-sampling change was 4.333e-11 relative, passing the 1e-8 threshold.
All 24 source arrays, angular inputs and recorded dependencies hash-verified.

## Empirical Scaling

For successive frequency halvings define
`p = log(|Z(w/2)|/|Z(w)|)/log(1/2)`.
The final pair 0.0025->0.00125 gives:

| Startup ramp | Negative-frequency p | Positive-frequency p |
| --- | --- | --- |
| 30M | 3.98598 | 4.02520 |
| 60M | 3.99692 | 4.00651 |
| 90M | 3.94892 | 4.04449 |

The baseline magnitudes at +/-0.00125 are 1.5245e-13 and 1.5349e-13.
These finite samples are consistent with approximately fourth-power vanishing
toward zero. Slopes farther away vary, including because of source cancellation;
do not fit an exact power law over the entire sampled interval or use it as an
unconditional extrapolation bound. The calculation tests the local GR source
implementation, not evidence for a new law. The saved rational response model
already imposed a fourth-order zero, but this experiment computed the physical
source coefficients rather than imposing that zero on their output.

## What Is Not Established

No exact zero-frequency solution, analytic remainder bound or strain limit
has been derived. Neither phase continuity nor equality of the two-sided
scaled complex limits follows from magnitude slopes alone. The Fourier source
convention, chosen windows and shared radial implementation still matter.
Do not confuse a smooth curvature-like coefficient with a complete physical
strain reconstruction.

## Reproduction And Next Action

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_zero_approach.py
```

Immutable output `data/derived/direct-wave-zero-approach-v1` contains full
complex coefficients, source-sampling comparisons, empirical slopes, angular
inputs and arrays. All commands exited zero; no jobs or downloads remain.

Next integrate the two central half-bands with open Gauss nodes that avoid
omega=0, keeping separate signs and comparing orders. Include a shrinking
central exclusion or additional smaller-frequency samples to check that the
omitted center does not control the result. Do not simply interpolate across
zero or supply a fabricated static value. No new physics established.
