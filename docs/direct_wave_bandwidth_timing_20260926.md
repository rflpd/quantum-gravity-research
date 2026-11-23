# Bandwidth Sensitivity And Timing Markers

## Executed Check

Reused fine uniform and Gauss128 spectra. Compared the original hard band
[0.1,0.9], the same band with width-0.05 smooth edges, and nested smooth bands
[0.15,0.9], [0.1,0.85], [0.15,0.85], [0.2,0.8]. All three startup ramps retained.
No interpolation of sharp interior cuts: the nested windows are degree-seven
smoothsteps evaluated directly at both grids' frequency nodes.

Time intervals 100..200,240..280,280..320,320..400 were chosen as exploratory
diagnostics after seeing the preceding response. They are not preregistered
physical event windows. Responses remain raw positive-band quantities without
observer angular factors, strain conversion or completion outside the band.

## Peak Versus Tail

- Hard-band peak occurs at 255.75M for all three startup ramps. It stays at
  255.75M under the first four smooth-band variants and shifts to 255.5M for
  [0.2,0.8], at the sampled time resolution of 0.25M.
- On 240..280M, the largest nested-band change is 0.620%; corresponding
  uniform/Gauss discrepancy is 2.64e-5 relative. This peak interval is reasonably
  stable under these particular removal tests, not proven complete in bandwidth.
- On 320..400M, merely smoothing the original edges changes the response by
  7.589%, with cross-grid difference 0.0774%. Reducing the upper edge to 0.85
  changes it by 9.94%, with cross-grid difference 0.0794% when the lower edge
  remains 0.1. These effects exceed numerical disagreement substantially.
- The narrowest-band late change is 24.8%, but its cross-grid error is also
  6.86%; do not treat that percentage as accurately resolved. Other lower-edge
  shifts approach 1% late cross-grid error. All these failures are retained.

Thus fixed-band late numerical agreement is not enough for physical tail
interpretation. A hard finite band can produce its own ringing. Shrinking a
band tests sensitivity but does not bound contributions from frequencies we
have never included. Do not fit late anomalies from this filtered response.

## Source Timing

Geometric source markers, with outgoing coordinate defined only as t-rstar:

| Radius | Source t | t-rstar |
| --- | --- | --- |
| 3.0 | 214.249 | 212.432 |
| 2.5 | 241.161 | 240.944 |
| 2.0 | 252.797 | 255.405 |
| 1.8 | 257.927 | 263.573 |

The peak is temporally consistent with the deeper plunge in this coordinate
comparison. This is not a demonstrated scattering-delay map or identification
of a mode excitation event. The radius markers were illustrative, not fitted
or independent evidence. In particular, do not equate t-rstar with the exact
arrival time of all components of a scattered gravitational wave.

## Reproduction And Next Action

```sh
env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_bandwidth_timing.py
```

Immutable output `data/derived/direct-wave-bandwidth-timing-v1` includes six
response arrays and numerical diagnostics. All six array and recorded input/
script hashes verified; process exited zero and no jobs remain running.

Next extend actual spectral coverage above 0.9 with source/radial checks and
compare responses over overlapping bands, rather than only removing existing
frequencies. Low and negative frequencies still require separate treatment.
Retain the peak interval as a control, and the sensitive late tail as the
bandwidth diagnostic. No complete waveform or new physics established.
