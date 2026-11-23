# Upper And Low-Positive Band Checks

## Execution Versus Accuracy

144 jobs completed: upper [1.3,1.7] with Gauss32/64 (96 nodes), and lower
[0.05,0.1] with Gauss16/32 (48 nodes), using 16 concurrent workers. All child
processes exited successfully. That does NOT mean all accuracy checks passed.
The supplemental `accuracy_audit.json` explicitly records this distinction.

All 288 source-array hashes verified; 144 angular input hashes, dependency
hashes and the combined response array independently checked. Same physical
setup, three startup ramps and existing source worker. No downloads.

## Baseline 60M Results

Relative to the previous [0.1,1.3] response:

| Added band | 240..280M contribution | 320..400M contribution |
| --- | --- | --- |
| [1.3,1.7], provisional | 1.509e-6 | 6.970e-5 |
| [0.05,0.1] | 3.204e-6 | 5.309e-4 |

The low-band source sampling change is <=1.420e-11, passing the 1e-8 target.
Its two frequency quadratures agree tightly (baseline late difference about
5.67e-14 relative to the addition). The low contribution is about 0.0531% of
the previous late response. This does not bound the still-omitted [0,0.05] band.

## Upper Band Fails Strict Accuracy

45 upper-frequency cases exceed the 1e-8 source-sampling threshold; maximum
relative change is 5.095e-7. The upper late baseline contribution changes by
11.06% between frequency quadrature orders; for the 30M source ramp the
relative change exceeds 100%. These small contributions are unresolved at
the strict relative accuracy target.

For context only, the baseline late quadrature change is 7.71e-6 relative to
the previous total response, and the 30M value is 1.31e-4. These small absolute
effects do not turn the failed relative checks into passes or prove a bound
on frequencies above 1.7. The stored `total_available` includes this provisional
upper estimate; it must not be treated as a validated expanded waveform.

## Reproduction And Records

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_outer_bands.py
```

Immutable output `data/derived/direct-wave-outer-bands-v1` contains separate
upper/lower inputs and source arrays, execution report, response estimates,
summary and explicit accuracy audit. `all_bands_complete=true` is execution
status only. All jobs terminal; parent exited zero. Existing output refuses
overwrite. No previous completed experiments changed.

## Next Decision

Retain the lower-band result. For the weak upper band, assess absolute source
and frequency error against an explicitly declared total-response error budget,
without erasing the failed strict-relative records. Do not spend indefinitely
on relative digits in a tiny contribution, but do not call it bounded without
evidence. Missing negative frequencies and [0,0.05] remain physical coverage
gaps. No ringdown anomaly, full waveform or new-physics finding established.
