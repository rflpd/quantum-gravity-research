# Explicit-Gap Windowed Integral

## Scope And Execution

Six cases completed with `scripts/direct_wave_regular_integral.py`, using
the existing generic plunge at spin 0.7 and a shared DOP853 trajectory to
rstar=-80, rtol=3e-14. Below gap 0.01 (alternate 0.02), use the tested horizon
series and regular source. Elsewhere retain the checked piecewise radial
solution and original source. Panel quadrature splits both radial joins and
window transitions. Raw curvature convention unchanged; no fitted scaling.

```sh
timeout 120s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_regular_integral.py
```

Output is immutable: `data/derived/direct-wave-regular-integral-v1`.
All six array SHA256 hashes and recorded script hashes verified; exit code 0.
The script refuses to overwrite the existing directory. No live job remains.

## Results

At omega=-0.5, endpoint -75, degree 12, gap join 0.01, 128 panels per
segment (20,480 evaluations), the raw coefficient is
`9.64678752404827e-7 - 9.910005570202912e-7 i`.

Controlled changes (relative to the corresponding comparison result):

| Change | Absolute difference | Relative difference |
| --- | --- | --- |
| Endpoint -60 to -75, 64 panels | 3.160e-14 | 2.285e-8 |
| Join gap 0.01 to 0.02 | 9.629e-18 | 6.963e-12 |
| Degree 12 to 8 at join 0.01 | 0 at stored precision | 0 at stored precision |
| Panels 64 to 128 at endpoint -75 | 9.502e-15 | 6.871e-9 |

Thus the -60 endpoint was insufficient at the 1e-8 relative target. The
implemented late window is identically zero from -75 onwards, so -75 completes
that window, not the unwindowed physical source. The sampled absolute
integrand norm below -60 is 8.41e-14 in the finer case; this is a numerical
estimate, not a rigorous error bound. The near endpoint explicit gap reaches
2.492e-14 without requiring distinct representable radii for the series.

The positive-frequency omega=0.7 control at endpoint -75 gives
`0.017347617842317035 + 0.050966270949384974 i` (64 panels).
No independent sampling/trajectory sweep for that coefficient in this batch.

## Interpretation And Next Action

The near-horizon implementation now supports integration through the full
chosen window. Degree/join checks and one sampling refinement pass the working
1e-8 target for the weak coefficient. This does not settle trajectory errors:
earlier tolerance comparisons changed that coefficient at 2.6e-7 relative.
Nor does exact agreement at stored precision prove zero truncation error.

Next independently evaluate the phase integral/trajectory at higher precision
or with a different controlled quadrature, and repeat the full-window weak
coefficient. Do not lower ordinary-double solver tolerances indiscriminately.
Then expand frequency coverage only after an explicit accuracy decision.
No complete waveform, observational anomaly, quantum-gravity constraint,
or independently verified discovery has been established.
