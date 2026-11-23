# ORCA Propagation Source and Geometry Control

Previous turn made progress with an actual no-oscillation response fold.
This batch pins propagation source and checks its path discretization.
It does NOT run an oscillation solver or reproduce the collaboration fit.

## Source Acquisition

`scripts/orca_propagation_sources.py` acquired12 small files (30728bytes),
verified each Git blob hash. Receipts and source under
`data/raw/orca-propagation-sources-v1/`.
Repository: https://github.com/KM3NeT/Neurthino.jl
GitHub v1.0.1 tree: `5b832cbff77fa510f1ba8ea05beafad77c7e5fa4`.
This differs from the example notebook manifest tree
`cf4e0911547cb085265c56ac615ca0868063dfb5`. No identical dependency replay claim.
Julia is not on PATH. No upstream code executed. The14.56MB upstream reference
HDF5 was identified but not downloaded in this bounded source batch.

## Conventions Established From Source

- Earth radius6371km, piecewise PREM density in g/cm^3, detector depth in km.
- `prempath(samples=20)` uses20 endpoints and19 midpoint-density segments.
- Paths run from detector to Earth surface in stored geometric order.
  Propagation multiplication/order and InitFlav/FinalFlav conventions need
  explicit checks before transcribing or interpreting amplitudes.
- No atmospheric production-height segment is present in `prempath` itself.
- Matter routines default electron fraction Z/A=0.5; antineutrinos conjugate
  mixing and reverse the charged-current matter potential in the matrix API.
- Pinned tests contain vacuum, constant-density, path and antineutrino
  benchmarks, plus a reference HDF5 comparison. They have not been executed.

## Independent Geometry Diagnostic

`scripts/orca_path_control.py` extracts the11 density-layer polynomials from
the hash-verified source. At the80 actual true-cosine bin centres, it compares
equal-length midpoint integration with adaptive quadrature split at every
intersected layer boundary. It tests down/up/horizontal chord lengths
analytically. This uses SciPy quadrature, not a homemade oscillation engine.

`.venv/bin/python -W error scripts/orca_path_control.py` exited zero.
`data/derived/orca-path-control-v1/report.json` preserves all directions,
path lengths, column estimates, relative differences and source/runner hashes.

Maximum absolute relative error in integrated density:

| Path points | Segments | Maximum error |
| ---: | ---: | ---: |
| 20 | 19 | 0.027769491962899365 |
| 100 | 99 | 0.005462530205101771 |
| 1000 | 999 | 0.0005187354595281782 |

These are column-density errors only, NOT probability or event-spectrum error
bounds. Oscillation evolution depends on the ordered density profile, not
just its integral. This does not refute a published measurement: the reader
example is not proven identical to its fitting implementation.

## Next Action

Set up an isolated, pinned Julia runtime/dependency environment or qualify an
existing alternative propagation library. Execute vacuum/constant-matter/
antineutrino checks, then compare event spectra across path and energy
quadrature resolutions. Avoid further geometry-only scans: this diagnostic
has established why propagation convergence is required. Keep paper nuisance
and energy averaging requirements from prior notes. All jobs terminal; no
newphysics; overall research objective remains active.
