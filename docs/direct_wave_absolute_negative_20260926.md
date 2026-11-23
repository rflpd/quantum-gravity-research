# Absolute Budget And Negative-Band Coverage

## Upper-Band Impact Audit

Declared an additional diagnostic budget of 0.1% of the previous total response
in each of four time intervals. The earlier 45 strict-relative source failures
remain failures. Used saved upper-band coefficients at both source resolutions.
Positive quadrature weights give the finite-sum inequality
`|sum w deltaZ exp(-i omega u)| <= sum w |deltaZ|`.
Multiplying the right side by sqrt(interval length) bounds the L2 change of
that discrete sum. It is not a bound on unknown continuum integration error.

The discrete source-change envelope is ~2.5e-16 absolute for each startup
ramp. Adding its interval-normalized bound to the measured Gauss32/64 response
change gives a maximum 1.310e-4 of the previous total response (30M ramp,
320..400M). All tested intervals meet the additional 1e-3 impact criterion.
This supports prioritizing missing frequency coverage over relative digits in
the tiny upper contribution. It does not relabel strict-relative failures or
bound frequencies above 1.7. The upper contribution remains provisional.

## Negative-Frequency Experiment

Explicitly calculated fixed-m=2 frequencies in [-0.3,-0.05], Gauss32/64,
96 jobs using 16 concurrent workers. No fixed-m reality shortcut was applied.
All jobs completed and all source-sampling changes passed 1e-8; maximum
2.097e-9. The negative-frequency radial seed uses the previously validated
simultaneous m/frequency reversal and conjugation, not a claim that full
fixed-m positive and negative source coefficients are conjugates.

Compared with positive [0.05,1.3], excluding the provisional upper addition:

| Baseline 60M interval | Negative addition / positive response | Gauss change / addition |
| --- | --- | --- |
| 100..200M | 4.059e-6 | 1.973e-11 |
| 240..280M | 6.596e-7 | 6.175e-11 |
| 280..320M | 1.891e-6 | 4.380e-8 |
| 320..400M | 7.048e-5 | 0.001014 |
| 0..400M | 1.369e-5 | 1.974e-5 |

The baseline late contribution is about 0.00705%. The 30M startup ramp gives
0.4755% late contribution; do not generalize baseline smallness to all source
preparations. No claim about the entire negative-frequency spectrum follows.
The central gap [-0.05,0.05] and the outer negative band remain absent.

## Provenance

```sh
.venv/bin/python scripts/direct_wave_absolute_budget.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_negative_band.py
```

Immutable directories `data/derived/direct-wave-absolute-budget-v1` and
`data/derived/direct-wave-negative-band-v1`. All 192 new source-array hashes
verified, plus 96 angular seeds, recorded dependencies and final response
array. Both commands exited zero; no running jobs or new downloads.

## Next

Check coefficient behavior approaching zero from both frequency signs, keeping
omega=0 itself outside the current radial API. Use those data to design a
controlled central-gap treatment, rather than guessing an interpolation or
assuming a strain limit from a curvature coefficient. The saved response is
still filtered, incomplete in frequency and not independently validated against
an external physical waveform. No new physics established.
