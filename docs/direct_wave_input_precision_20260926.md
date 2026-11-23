# Orbital Input Precision And Sampling

## Method

Rebuilt ISCO constants and the generic-energy outer turning point using
mpmath at 60 and 90 digits. Held the binary float spin 0.7 and binary float
energy multiplier (1+1e-5) fixed to isolate arithmetic in derived inputs.
Computed the cubic quotient by synthetic division at high precision, checked
its remainder, then rounded derived constants once for the existing pipeline.
The two precision levels produce identical rounded input dictionaries.
This is not an all-arbitrary-precision source integration.

Compared original/rebuilt inputs using the independently checked panel
trajectory and 128/256 source panels per segment: four completed cases,
20,480/40,960 evaluations each, omega=-0.5, spin 0.7, endpoint -75,
degree 12 horizon expansion, join gap 0.01.

## Results

| Check | Relative coefficient change |
| --- | --- |
| Original inputs, 128 to 256 panels | 5.710e-9 |
| Rebuilt inputs, 128 to 256 panels | 5.168e-9 |
| Input rebuild, 128 panels | 1.158e-9 |
| Input rebuild, 256 panels | 1.849e-9 |

All tested changes are below the working 1e-8 relative threshold, individually;
this is empirical convergence, not a rigorous combined uncertainty bound.
Rebuilding changes the turning radius by 2.993e-13, while rounded energy and
angular momentum remain unchanged. The finer rebuilt coefficient is
`9.646796978767382e-7 - 9.910002444477975e-7 i` in the unchanged raw convention.

The earlier 7.24e-7 trajectory-method discrepancy is much larger than these
tested input and sampling changes. Together with the arbitrary-precision
trajectory check, this supports replacing the ODE track with panel quadrature
in subsequent source calculations. It is not evidence against GR.

## Reproduction And Records

```sh
timeout 260s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_input_precision.py
```

The parent constructs inputs in `.venv`; four bounded children use the
existing `.tools/pybhpt` environment. All returned zero, no stderr. Output
`data/derived/direct-wave-input-precision-v1` contains both construction
precision levels, rounded input dictionaries, per-case JSON/arrays and report.
Recorded script and all four array SHA256 hashes verified. Existing output
cannot be overwritten by rerunning the parent. No batch jobs left running.

## Next

Proceed to a bounded real-frequency extension using panel trajectories,
near-horizon expansion, full late window, and per-frequency radial checks.
Validate a broader angular parameter range before using it. Include sampling
controls, avoid omega=0 until its analytic limit is handled, and keep unresolved
external normalization conventions explicit. Do not claim a reconstructed
waveform from isolated coefficients. The quantum-gravity goal remains open;
no discovery or observational constraint has been established.
