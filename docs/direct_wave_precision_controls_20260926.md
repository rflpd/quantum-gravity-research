# Negative-frequency precision controls

Date: 2026-09-26. Previous panel batch was progress. This batch isolates
numerical sensitivities at omega=-.5,spin .7. No waveform or discovery.

## Controlled changes

`scripts/direct_wave_precision_controls.py` runs seven test cases in45second
subprocesses. It uses explicit test-scoped overrides of the panel driver's
trajectory function and the radial module's solve_ivp call; older source files
and completed outputs remain unchanged. Overrides are recorded per case.

Every trajectory is integrated to rstar=-70; the quadrature may stop at-50 or-60.
Trajectory rtol varies1e-11,1e-13,3e-14. Radial rtol varies1e-12 to3e-14 and
maximum step.02 to.01. Fine quadrature uses32,64,128 panels per segment and
order32, giving4096,8192,16384 evaluations. Physical parameters and windows
are fixed. No arbitrary phase or amplitude adjustment.

All seven cases completed, no timeouts. Output:
`data/derived/direct-wave-precision-controls-v1/`. All seven array hashes
verified. Report hashes the harness and the modules whose functions it wraps.

## Differences

| Change | Absolute coefficient difference | Relative difference |
| --- | --- | --- |
| Trajectory1e-11 to1e-13 | 1.49e-12 | 1.08e-6 |
| Trajectory1e-13 to3e-14 | 3.55e-13 | 2.56e-7 |
| Radial tightening at fixed tight trajectory | 2.61e-16 | 1.88e-10 |
| Fine panels64 to128 | 5.31e-15 | 3.84e-9 |
| Cutoff-50 to-60, same tolerances/panels | 8.15e-12 | 5.89e-6 |

Finest-50 coefficient:9.646705775570238e-7-9.910005974076395e-7i.
Tight-60 coefficient:9.64678723390424e-7-9.910005647076683e-7i.
Differences are numerical sensitivity measures, not error bars or bounds.

Quadrature refinement now passes the1e-8 working relative target at fixed
inputs. Trajectory tolerance and endpoint sensitivities do NOT. The radial
solver refinement has little effect in these tests; that does not certify
its absolute error. Shared trajectory endpoints prevent an avoidable source
of variation but do not eliminate cancellation or the actual late contribution.
No global convergence claim for the negative coefficient.

## Next decision

Do not keep reducing solver tolerances beyond practical double precision.
The current source operator multiplies separately singular radial factors
near the horizon. Derive a regular form using Rin=Delta^2*exp(-i*k*rstar)*H,
with smooth H, then test it against the existing operator in an overlap region.
This permits a controlled late integral using the explicit stored horizon gap,
without duplicate-radius workarounds or divergent intermediate factors.
Validate an asymptotic remainder or precision comparison before treating that
tail as known. Separately use a higher-accuracy trajectory-phase reference if
the remaining1e-8-relative negative-point target is scientifically necessary.
Do not silently relax the threshold or interpret cancellation error as physics.

No new unit-test file; seven numerical sensitivity cases executed. All parent
and child processes terminal. Broad research objective incomplete.
