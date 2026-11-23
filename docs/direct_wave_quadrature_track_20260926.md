# Direct Trajectory Quadrature

## Purpose And Method

The regular plunge derivatives dt/dy, dphi/dy, dtau/dy are state-independent.
Integrate them directly on fixed panels with Gauss-Legendre quadrature instead
of integrating an ODE and evaluating its dense interpolant. Partial-panel
quadrature provides values at arbitrary source nodes. Use numpy.longdouble
for derivative evaluation and accumulation (63 mantissa bits on this machine);
Gauss nodes/weights originate in double precision and returned states are
double. This is not arbitrary precision. Physical constants and turning-point
polynomial coefficients remain the same double-precision inputs as before.

Files: `scripts/direct_wave_quadrature_track.py` and
`scripts/direct_wave_quadrature_track_gate.py`.

## Executed Results

Two complete windowed omega=-0.5 source runs, spin 0.7, endpoint -75,
gap join 0.01, horizon degree 12, 128 source panels per segment:

- Track spacing 0.01 / Gauss order 16:
  `9.646797032369837e-7 - 9.910002422404626e-7 i`.
- Track spacing 0.005 / Gauss order 32:
  `9.646797030725916e-7 - 9.910002422833725e-7 i`.

Relative coefficient change under track refinement: 1.2285e-10.
Across 4001 trajectory points, track refinement changes t,phi,tau by at most
5.685e-14, 7.106e-15, 1.422e-14 respectively in the returned double states.
Comparison with DOP853 rtol=3e-14 changes t by up to 2.291e-11 and changes
the weak coefficient by 7.2409e-7 relative. The 1e-8 cross-method coefficient
target therefore FAILS, despite successful quadrature self-refinement.

Two new unit tests pass: rates agree with the previous derivative function
within 2e-12 relative, initial value/domain/shape checks, and track refinement.
No full-suite claim. Both source runs completed and all recorded script/input
and array hashes were independently checked.

## Reproduction

```sh
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_quadrature_track.py
timeout 120s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_quadrature_track_gate.py
```

The gate refuses to overwrite `data/derived/direct-wave-quadrature-track-v1`.
All executed commands returned zero; no live batch process remains.

## Decision

Direct quadrature is a promising replacement, but self-convergence alone does
not settle the discrepancy. This change combines a different integration
method with extended-precision derivative evaluation. Next compare selected
trajectory/phase values with arbitrary-precision quadrature holding input
constants fixed, separating arithmetic and integrator errors. Then test the
effect of the double-derived turning-point constants separately if material.
Keep both results; do not average them or call either a discovered anomaly.
This is numerical work on a GR benchmark, not new physics or a waveform fit.
