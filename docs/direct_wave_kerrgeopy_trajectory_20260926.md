# Independent Analytic Trajectory Check Passes

## What Was Executed

Previous turn established the comparator scope and release-phase mapping.
This turn actually executed the pinned KerrGeoPy plunge trajectory, not merely
our transcription of a formula. Commit:
`58dac1d06edaeb6774d8e0775ead2b34bae573e1` (package metadata version 0.9.3).

Acquired 11 package/metadata files plus the recursive tree, total 355613 bytes.
Each source file was verified against its Git blob SHA-1 and recorded SHA-256.
Only the pinned source directory was added to this process's import path;
no pip install or modification of existing environments. The loaded module
path is asserted and recorded. Dependencies and versions are in the report.

Called `kerrgeopy.plunge.plunging_trajectory` with the unchanged local
a=.7, E=.8964042362004235, L=2.586500326227738, Q=0, and initial phases
(0,pi,0,0). No Q perturbation, fitted time shift or fitted phase offset.
Initial coordinates are t=phi=0, theta=pi/2, r=3.545495568261575.

At each target radius, solved only for Mino time on the inward exterior
branch, then compared t and phi with the local direct-quadrature trajectory.
Targets span r=rt-.001 through rp+1e-5, including 3.5,3.4,3.2,3,2.5,2,1.8
and horizon gaps .01,.001,.0001,.00001. Exactly 12 points were tested.

## Results

All 12 points pass the thresholds declared in the runner before execution:

| Quantity | Maximum absolute difference | Threshold |
| --- | --- | --- |
| Coordinate time | 3.781e-9 M | 1e-7 M |
| Azimuth | 7.617e-10 rad | 1e-8 rad |
| Radius at root solve | 4.108e-14 M | 1e-10 M |
| Equatorial polar angle | 0 | 1e-12 rad |

For the sampled points, 2*abs(delta_t)+2*abs(delta_phi) is at most 9.086e-9.
This bounds the corresponding phase-argument difference omega*delta_t-2*delta_phi
over |omega|<=2 at those points. It is not a uniform trajectory bound or a
bound on the integrated radiation error.

The source import emitted 12 invalid-escape-sequence warnings from docstrings,
all retained in the report. No numerical runtime warning was recorded.
The two existing local trajectory unit tests also pass.

## Meaning And Limits

This is an independently implemented analytic check of the exterior GR
trajectory, supporting one component of the calculation. The independent
code computes its own radial roots, explaining the small release-radius
difference from the earlier local algebra preflight. No constants were tuned
to remove that difference.

The check stops at horizon gap 1e-5. It does NOT cover the full source taper
down to tortoise radius -75 or establish near-horizon numerical accuracy.
It does not test the radial Teukolsky solution, particle-source normalization,
angular reconstruction, radiation boundary conditions or emitted waveform.
No new physics and no independent full-waveform validation.

## Next Checkpoint

Retain this component pass and do not resample the full frequency spectrum.
Next audit/execute a pinned independent radial implementation at a small
set of positive and negative real frequencies, with explicitly matched
ingoing/outgoing normalization and phase conventions. Label any agreement
radial-only. A full matched source-to-waveform comparison still requires
independent source construction and the same trajectory/windows; existing
bound-orbit routines are not a substitute.

## Reproduction And Provenance

```sh
.venv/bin/python scripts/direct_wave_kerrgeopy_acquire.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg .venv/bin/python scripts/direct_wave_kerrgeopy_trajectory_check.py
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_quadrature_track.py
```

Raw: `data/raw/direct-wave-kerrgeopy-runtime-v1`.
Derived: `data/derived/direct-wave-kerrgeopy-trajectory-v1/report.json`.
Both runners refuse to overwrite completed output; fresh reproductions need
versioned output paths. Package source, receipts, dependencies, parameters,
warnings, per-point coordinates, numerical thresholds and hashes retained.
All processes terminal; broader research goal incomplete.
