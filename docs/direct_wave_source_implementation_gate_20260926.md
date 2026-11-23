# Plunge source implementation gate

Date: 2026-09-26. No discovery or new event fit. Previous status-only turn
was no progress; this batch adds a code review and an independently checked
release-condition calculation. The broad research goal remains incomplete.

## Sources and scope

- Primary paper: https://arxiv.org/html/2609.09531v1, retained as
  `data/raw/direct-wave-response-gate-v1/paper.html` and `paper.pdf`.
  PDF page 17 visually checked for release conditions and response grid.
- GeneralizedSasakiNakamura.jl commit
  `c21fd88704aec780543a7af3b98c9d6b5b0b4f2e`:
  https://github.com/ricokaloklo/GeneralizedSasakiNakamura.jl/tree/c21fd88704aec780543a7af3b98c9d6b5b0b4f2e
  Commit, recursive tree, README and selected source files retained with
  acquisition receipts in `data/raw/direct-wave-gsn*-v1/` directories.
  Static review only; Julia package not installed or executed.

## Implementation boundary

The README describes homogeneous radial solutions and inhomogeneous bound-orbit
waveforms. `ConvolutionIntegrals.jl` lines 249-262 explicitly construct
`kerr_geo_orbit(a,p,e,x)` and a frequency from integer combinations of radial,
polar and azimuthal orbital frequencies. This is not the continuous-frequency
one-way plunge integral. `SolutionsY.jl` alone is not that plunge source either.
This review does NOT establish that a plunge implementation exists nowhere.
Homogeneous solutions could still be reused in a separately validated source
implementation. No drop-in reproduction route has been established here.

The paper's source uses L=L_ISCO, E=E_ISCO*(1+1e-5), starts at zero radial
velocity at an outer turning point, and ends at tortoise radius -110, with
32000 uniform tortoise-radius samples and no radiation reaction. The earlier
local `direct_wave_plunge.motion` uses an EXACT-ISCO-energy radial identity;
changing its energy dictionary is not a valid implementation of this trajectory.

The source spectrum uses |M omega| <= 2 and spacing .00125 (.00122 for spin .8),
a Gaussian exp[-(M omega/2)^2], zero-frequency interpolation, and padding factor
40. This is different from the response-only calculation's |M omega| <= 20,
spacing .005 and taper from 15 to 20. Full source windows, angular conventions,
normalization, source integration and independent waveform validation still
need implementation. Do not substitute a filtered analytic h_DW for this source.

## Release-condition check

Script: `scripts/direct_wave_release_gate.py`.
Output: `data/derived/direct-wave-release-gate-v1/report.json`.
Equatorial unit-mass timelike radial potential in M=1 units:

```
R(r) = [E(r^2+a^2)-aL]^2 - (r^2-2r+a^2)[r^2+(L-aE)^2].
```

Solve R=0 outside the ISCO with the paper's E,L. Direct bracketed roots and
cubic polynomial roots agree within 8.2e-13 M; 1000 interior points per spin
have R>0. A separate 60-digit mpmath test uses the ISCO marginal-stability
equation and alternative ISCO E,L identities, agreeing in r/r_ISCO to 1e-10.

| Spin | Computed r/r_ISCO | Printed |
| --- | --- | --- |
| .5 | 1.049528809 | 1.048 |
| .6 | 1.047403653 | 1.046 |
| .7 | 1.044904606 | 1.044 |
| .8 | 1.041776580 | 1.041 |
| .9 | 1.037273691 | 1.036 |

All differences exceed nearest rounding to three decimal places. The printed
radii instead imply fractional energy excesses about 9.05e-6 to 9.48e-6 with
L fixed. The initial script asserted rounding agreement and failed; it was
changed to REPORT disagreement, not to adjust the physical parameters. No
completed output was overwritten. Both HTML and PDF state the same conditions.

This small mismatch does not establish a waveform error, a paper-level failure,
or new physics. Underlying release parameters/code have not been established;
the effect on the waveform is unmeasured. Do not tune parameters to conceal it.

## Verification and decision

Executed successfully:

```
.tools/direct-wave/bin/python scripts/direct_wave_release_gate.py
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_release_gate.py
```

The second command passes one test covering all five spins. The first writes
an immutable output directory and refuses to overwrite it. Scope is release
conditions, NOT an independent Teukolsky/source/waveform validation.

Next bounded action: inspect the paper's explicit source integrand and cited
implementation conventions, and determine whether a single-spin independent
calculation can be made with a testable normalization. If viable, implement
the generic-energy geodesic separately and verify conservation/turning-point
handling before any source integration. Otherwise close this branch as a
reproduction-limited GR control; do not spend more batches fitting arbitrary
templates or claim progress toward quantum gravity from algebra checks alone.
All commands in this batch are terminal. No background research job is running.
