# Startup source control

## Scope

Extend the passed [1.8,3.5] exterior control to the startup segment from release
to r=3.5. Same M=1,a=.7,s=-2,l=m=2,omega=+/- .5, rebuilt constants, mass one,
time/phase origins and60M startup window. The near-horizon region is still
excluded. The preceding refined exterior batch made progress; no discovery.

## Regular coordinate comparison

At the turning point dr/dlambda=0, so comparing t at an inverted common radius
amplifies root rounding differences. Instead use equal Mino time lambda,
defined on the equatorial trajectory by dlambda=dtau/r^2. Locally integrate
`(dtau/dy)/r(y)^2` from y=0, then invert this monotonic map. Independently
evaluate the pinned KerrGeoPy functions at that lambda, without fitting an
offset. The source measure is `dt/dlambda = r^2 dt/dtau = T`, which stays
finite at release. The radius and time conventions remain explicit.

`scripts/direct_wave_startup_geometry.py` uses Gauss32/64,96 total open nodes.
Local endpoint lambda=2.098407833004995 corresponds to local r=3.5; the
independent endpoint radius differs by1.02141e-13. The independent time there
is48.0765432461M, before completion of the60M ramp.

Initial radii: local3.545495568261349, independent3.545495568261575. Initial
independent time and phase are exactly0 at recorded precision. The initial
radius mismatch is recorded, not fitted away or silently equated.

Equal-Mino maximum coordinate differences:

- radius2.26485e-13M;
- time2.94875e-12M;
- phi1.45661e-13rad;
- theta0;
- endpoint Mino difference2.64855e-12.

Existing fixed thresholds1e-10radius,1e-7time,1e-8phi,1e-12theta pass.
Mino integration32/64 endpoint difference is zero at stored precision.
Direct70-digit radial-potential evaluation is positive at every local and
independent node, with minima about2.854e-10. No radicand clipping or complex
continuation is used. No warnings emitted.

The separately recorded fixed-radius diagnostic has max time difference
3.07556e-7 and phi4.16702e-8, exceeding those coordinate tolerances. This is
retained evidence of an ill-conditioned comparison near release, not evidence
that the two physical trajectories disagree at equal regular parameter.

## Local measure check

`direct_wave_startup_local.py` assembles the existing reduced source in Mino
time using local trajectory coordinates/radii and `r^2*(dt/dy)/(dtau/dy)`.
Gauss32/64 changes are5.72630e-14 (+.5) and3.95530e-14 (-.5).

`direct_wave_startup_measure_control.py` separately integrates the same local
source directly in y. Its differences from the Mino result are2.29711e-14
and2.96482e-13; both pass the predeclared1e-10 measure-control gate, as do its
32/64 convergence checks. This is a local consistency check, not independent
source validation. Two existing trajectory quadrature regression tests pass.

## Independent radial/source comparison

Two bounded concurrent single-thread Julia jobs use the unchanged physical
radial settings: linear method, explicitVern9, rstar[-40,400],tolerance1e-12,
asymptotic orders12. They sample fresh values at the independent radii.
`direct_wave_startup_compare.py` assembles the unreduced source with independent
KerrGeoPy phases/times, direct T Jacobian and explicit polynomial window.
It compares against local values at the same Mino nodes, not identical radii;
the tiny radius differences are independently constrained above.

Fixed source gates remain1e-6 for pointwise/integral differences, quadrature
changes and Wronskian difference. Shared angular inputs and GR equations remain
shared; this is not an unrelated external full-waveform solver.

Both Julia jobs completed normally, and the executed independent comparison
passes every unchanged1e-6 source gate:

| omega | Fine integral relative difference | Independent quadrature change | Max pointwise difference |
| --- | --- | --- | --- |
| +.5 | 1.39816e-12 | 3.75362e-14 | 1.66684e-10 |
| -.5 | 2.18858e-12 | 8.49883e-14 | 9.97593e-11 |

Wronskian differences<=1.79839e-12, Mino Jacobian differences<=7.10543e-14,
window absolute differences<=7.78267e-14. No fitted offsets, loosened
tolerances or discarded failed physical cases. The ill-conditioned fixed-radius
diagnostic remains in the geometry record with its distinct scope.

This closes the startup control at these two frequencies. Along with the
earlier exterior interval, it verifies two pieces of the same windowed source,
not the complete source or a waveform. All jobs are terminal; no discovery.

## Next bounded action

Extend from r=1.8 down to horizon gap1e-5, using a logarithmic gap grid to resolve
the phase and explicit source measure. Compare fresh independent trajectory
and radial values with the production regularized source, not merely another
unregularized transcription. Check radial-solver domain and angular/normalization
conventions unchanged. Retain per-segment absolute errors because the complete
negative-frequency coefficient is strongly cancelling.

The gap<1e-5 part remains material according to the prior sampled-domain audit;
passing the next segment will not justify omitting it. Continue to smaller gaps
with separately verified coordinate/asymptotic behavior and an explicit tail
error assessment before making any complete-source claim. Do not repeat the
passed startup or exterior controls without a newly identified requirement.

## Records

Artifacts: `data/derived/direct-wave-startup-{geometry,local,radial,comparison,measure-control}-v1/`.
Reports hash scripts, inputs and receipts. Original scripts and experiments
remain immutable. Fresh reproductions require new versioned output paths.

```sh
.venv/bin/python scripts/direct_wave_startup_geometry.py
.tools/pybhpt/bin/python scripts/direct_wave_startup_local.py
.tools/pybhpt/bin/python scripts/direct_wave_startup_measure_control.py
.venv/bin/python scripts/direct_wave_startup_radial_run.py
.venv/bin/python scripts/direct_wave_startup_compare.py
```

Use BLAS/OMP threads1 for the Python jobs. The Julia runner sets its environment
and600s per-job limit, killing/reaping timed-out groups. The broader goal remains
active; full-source and waveform claims require the missing near-horizon domain
and explicit cancellation-sensitive error accounting.
