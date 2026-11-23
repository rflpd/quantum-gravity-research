# Off-Grid Band And First Time Response

## Off-Grid Corroboration

Computed 32- and 64-node Gauss-Legendre frequency quadratures on [0.1,0.9].
These are new frequencies, not interpolation of the uniform grid. Each uses
unchanged angular, radial, horizon and 64/128 source-panel checks. The host
reported 32 logical CPUs and 54GiB available memory. Used 16 concurrent job
workers with one BLAS/OMP/MKL thread per child, not 16x32 nested threads.
All 96 jobs completed successfully, with 192 arrays hash-verified. Angular
seeds and recorded dependency hashes independently checked after the batch.

| Diagnostic | Gauss 32 | Gauss 64 |
| --- | --- | --- |
| Baseline norm | 0.517604612 | 0.513897090 |
| 30M difference/baseline | 0.291097392 | 0.293197442 |
| 90M difference/baseline | 0.151541940 | 0.152635288 |

Successive changes are 0.716..0.722%, below the 1% gate. Gauss 64 agrees
with the finest uniform-grid values within 3.277e-6 relative for all three.
This supplies the planned off-grid numerical corroboration for these fixed-band
diagnostics. It is not independent physical validation of the underlying model.

## Band-Limited Time Test

Applied the raw inverse `integral_[0.1,0.9] d_omega Z exp(-i omega u)` to
each ramp spectrum. No extra 1/(2pi), observer angular factor, negative-band
completion or strain conversion. Time uses unshifted release origin; it is
not aligned to an NR peak. Compared uniform spacings 0.0125/0.00625 and
off-grid Gauss 64 on 801 times from 0 to 400M.

Full-interval convergence FAILS. Baseline uniform refinement changes the
time response by 23.8% in sampled L2 norm; Gauss versus fine uniform changes
it by 12.6%. Band-norm convergence did not guarantee time-domain accuracy.

For the baseline, interval-specific relative errors are:

| Interval | Uniform refinement | Gauss versus fine uniform |
| --- | --- | --- |
| 0..100M | 0.4831 | 0.009623 |
| 100..200M | 0.0002008 | 2.075e-6 |
| 200..300M | 0.06588 | 4.528e-6 |
| 300..400M | 7.989 | 6.503 |

On 100..200M, the fine-grid 30M/90M startup differences relative to the
60M response are about 0.000447/0.002373. This is a candidate restricted
interval, not a clean-signal guarantee: bandwidth, edge-window dependence,
time-grid convergence and omitted-frequency effects remain untested.
Do not quote unstable late intervals as echoes or anomalous damping. Selecting
this interval after inspection is exploratory, not a preregistered validation.

## Records And Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_offgrid_band.py
.venv/bin/python scripts/direct_wave_band_time.py
```

Immutable outputs: `data/derived/direct-wave-offgrid-band-v1` and
`data/derived/direct-wave-band-time-v1`. All jobs terminal; both parent commands
exited zero. Angular children capped at 60 seconds, source children at 120;
timeouts would kill/reap the relevant child. No downloads or modified old data.
Time-response arrays and dependency hashes verified.

## Next

Investigate transform aliasing and edge effects on saved spectra before adding
more physical source samples. Compare a declared 100..200M candidate interval
under time-grid refinement, frequency integration rules and explicit band-edge
tapers; keep the failed full interval as a negative control. A hard finite band
is itself a filter, so its ringing is not evidence of black-hole physics.
Full waveform and external physical comparison remain outstanding. No discovery.
