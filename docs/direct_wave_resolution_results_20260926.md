# Two-resolution direct-wave comparison

Date: 2026-09-26. Previous goal turn: progress (verified acquisition and
independent-filter documentation). This batch: strict decode, fixed filter,
and comparison completed. No new physics finding.

## Execution and provenance

Parameterized existing `direct_wave_decode.py` and `direct_wave_pair_filter.py`
to use explicit raw, decoded and output directories. Decoder additionally
checks every raw receipt SHA256 before loading. Strict codec validation and
both frame-path controls retained, with network disabled. Installation report
is copied from the preserved original decoded output rather than temporary
storage. No previous derived output was overwritten.

Executed in `.tools/direct-wave` with OPENBLAS_NUM_THREADS=1,
OMP_NUM_THREADS=1, PYTHON_JULIAPKG_OFFLINE=yes:

    from scripts.direct_wave_decode import main
    main(raw='data/raw/direct-wave-resolution-v1',
         output='data/derived/direct-wave-resolution-decoded-v1')

    from scripts.direct_wave_pair_filter import main
    main(output='data/derived/direct-wave-resolution-filter-v1',
         configurations=((.05,819.2,40,140),),
         decoded='data/derived/direct-wave-resolution-decoded-v1',
         raw='data/raw/direct-wave-resolution-v1')

Then `.venv/bin/python -m scripts.direct_wave_resolution_compare`.
Comparison report with input report hashes:
`data/derived/direct-wave-resolution-comparison-v1/report.json`.
Two time-filter unit tests rerun and passing; these do not validate SXS physics.

0305 Lev5: 13849 times, 77 modes, frame paths identical, rotation norm error
2.005e-15. 0178 Lev4: 19554 times, 77 modes, paths identical, norm error
1.147e-15. Decoded NPZ hashes and runtime versions retained in decode report.

## Frozen early interval results

Same N2 extrapolation, [-20,-10) relative to each level's full-norm peak,
dt0.05, padding819.2, taper40, end140. Each level uses its own remnant metadata
and recomputed QNM poles. Time quantiles are not confidence intervals.

| Simulation | High/low levels | High frequency ratio | Low frequency ratio | High damping ratio | Low damping ratio |
| --- | --- | --- | --- | --- | --- |
| 0305 | 6/5 | 1.01872499 | 1.01900831 | 0.91267922 | 0.91456703 |
| 0178 | 5/4 | 0.72864552 | 0.72871255 | 0.81363313 | 0.81513306 |

Frequency ratios divide by 2Omega_H; damping ratios divide by kappa.
Low-minus-high peak shifts are +6.77294 and -1.13634 native time units;
aligning each level at its own peak is part of the fixed method, not evidence
of an absolute-time agreement. Remnant mass/spin changes are in the report.

For high spin, frequency ratio changes by only 6.7034e-5 (about 0.0092%
relative), versus a discrepancy from unity of about 0.271. This two-level
test therefore does not explain the simple horizon-frequency mismatch.
It does not estimate formal convergence order or bound all waveform errors.
No independent observation, new GR violation or exact paper reproduction.

## Next gates

Prioritize exact mode and source-model conventions before expanding data.
The stored high-spin l=m=2 n=5 pole has real part about0.58475, whereas n=4
and n=6 are about0.82336 and0.81503. This is an observed non-monotonic sequence
in the package output, not a diagnosed bug: audit the intended overtone
branch/label convention against the target analysis before interpreting it.
Both numerical filters and both resolutions share that spectral prescription.
Do not silently substitute poles to improve agreement.

Then compare the full evolving source/transfer interpretation with the
simple frequency comparison. N3 extrapolation and mirror-mode conventions
remain untested. Avoid further arbitrary window/spin sweeps or real-event
posterior claims. All jobs terminal; ultimate goal incomplete.
