# Actual High-Frequency Extension

## Calculation

Added physical source frequencies in [0.9,1.3] using 32- and 64-node
Gauss-Legendre rules. All 96 jobs completed with 16 concurrent workers,
one numerical thread per child. Retained source-panel, angular, radial join,
horizon-overlap and W checks through the unchanged worker. Maximum source
sampling change was 1.297e-10 relative; 192 source-array hashes verified.

Added the extension inverse transform to the existing Gauss128 [0.1,0.9]
response, without extra response factors or fitted normalization. Same raw
inverse convention, same release clock, same three startup windows. The new
retained positive band is [0.1,1.3], not a complete observer waveform.

## Baseline Results

For the 60M startup ramp, relative L2 norms:

| Time interval | Added contribution / previous response | Extension quadrature change / expanded response |
| --- | --- | --- |
| 100..200M | 0.0003153 | 1.21e-15 |
| 240..280M | 0.0008611 | 1.80e-9 |
| 280..320M | 0.002682 | 3.81e-7 |
| 320..400M | 0.04055 | 4.06e-5 |
| 0..400M | 0.0006888 | 1.60e-7 |

The late tail changes by about 4.1%, much larger than the tested extension
quadrature error. The peak-region change is about 0.086%. The sampled peak
time moves from 255.75 to 256.0M for all three ramps (time step 0.25M).
These are changes between filtered model responses, not deviations from GR.

The 30M ramp's late extension alone changes by 1.74% between Gauss orders,
so that small contribution is not converged to 1% relative to itself. Its
quadrature change relative to the total expanded response is 0.0705%.
Both normalizations are retained; do not disguise a failed relative check by
silently changing the denominator. The 60M late extension change relative to
itself is 0.1007%. No rigorous combined error bound is inferred.

## Interpretation

The previous upper cutoff omitted a contribution that matters in the weak
late tail even though it hardly changes the full-interval norm. Band-edge
sensitivity was therefore not only an integration artifact. This still does
not establish bandwidth convergence: frequencies above 1.3 and below 0.1,
including the negative band and zero-frequency limit, remain omitted.

## Reproduction And Records

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_high_band.py
```

Immutable output `data/derived/direct-wave-high-band-v1` stores angular
inputs, source arrays, batch report, added/combined time responses and summary.
All 96 angular hashes, recorded dependency hashes and final response-array
hash independently checked. Parent and children exited zero; no jobs remain.
No downloads or modifications to earlier completed experiments.

## Next

Test a further upper band [1.3,1.7] to see whether its added tail contribution
decreases, and separately measure the missing low-positive band before claiming
a bandwidth-stable tail. Maintain the peak and late intervals as distinct
diagnostics. Do not begin an anomalous-ringdown interpretation while the
frequency cutoff still materially changes the target signal. No discovery.
