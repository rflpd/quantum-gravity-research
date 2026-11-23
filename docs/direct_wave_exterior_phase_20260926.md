# Exterior Discrepancy Attribution

## Outcome

The negative-frequency exterior discrepancy is dominated by orbital phase.
An additional high-precision geodesic increment check finds small errors in
both saved trajectories. Neither saved trajectory should simply be declared
the correct reference. This batch diagnoses the existing complete-source gate
failure; it does not repair it, establish new physics, or validate a waveform.
The previous tail integration batch made progress and remains unchanged.

## Saved-factor audit

`scripts/direct_wave_exterior_factor_audit.py` reconstructs the resolved exterior
integral from five factors: source, Jacobian, window, orbital phase and inverse
Wronskian. All32 local/independent combinations are evaluated. Shapley weights
average marginal differences over swap orders, yielding a complex attribution
whose sum equals the observed discrepancy. Mixed-component integrals are
diagnostics, not independently computed physical results. Attribution is not
a proof of which implementation is correct.

Extended-precision multiplication/summation replays saved endpoint integrals
within1.730e-16 (fixed1e-15 replay gate); attribution closure is within1.519e-27
(fixed1e-17 gate). Both integrity gates pass.

Negative-frequency magnitudes of attributed integral differences:

| Factor | Magnitude |
| --- | ---: |
| Orbital phase | 2.269e-12 |
| Jacobian | 1.295e-13 |
| Inverse Wronskian | 7.436e-14 |
| Window | 2.735e-14 |
| Source including radial solution | 1.300e-14 |

Complex contributions, not magnitudes, add to the observed2.276e-12 discrepancy.
Positive-frequency phase attribution is also largest,3.446e-11. The observed
time/phi difference varies with radius, so a constant phase-offset fit would
not constitute a justified repair.

## Independent increment diagnostic

`scripts/direct_wave_exterior_phase_increment_audit.py` uses unfactored Kerr
geodesic rates at60/90 decimal digits, preserving the exact values of the fixed
binary64 a,E,L inputs. It integrates from a saved node at r=3.499992480708935
to six other saved radii down to1.8000173739566059. It compares increments,
subtracting each trajectory's own value at the same starting radius. This
removes unknown absolute origins only for diagnosis; no physical correction
or fitted offset is applied to stored results.

The two precision levels agree absolutely to3.224e-58, passing1e-45.
Toward the inner end:

- Independent saved increments differ by about-4.90e-10 M in time and-7.09e-11
  radians in phi from the high-precision integral.
- Local saved increments differ by about-2.38e-10 M and-3.45e-11 radians.
- For omega=-0.5,m=2, phase-increment errors reach approximately3.868e-10
  and1.882e-10 radians respectively.

These satisfy the earlier coarse coordinate tolerances but can matter to a
heavily cancelling total. The diagnostic does not prove that these increment
errors alone explain every source-total discrepancy. It does not establish
absolute phase at release or distinguish all causes such as rounded root/
factored-potential inputs versus evaluation arithmetic.

## Next batch

Audit the high-precision radial potential and factored-potential representation
through the slow exterior motion, including how turning roots and coefficients
were rounded. Construct a trajectory refinement with internally consistent
high-precision inputs and verified release-phase origin before replacing any
component. Recompute the affected source contributions independently, retain
the original1e-6 aggregate failure, and use the cancellation-aware error budget.
Do not refine radial solves or tail quadrature merely to improve a phase error.

Reproduce using the two named Python scripts in `.venv`; their output folders
`direct-wave-exterior-factor-audit-v1` and
`direct-wave-exterior-phase-increment-v1` refuse overwrite and record hashes.
All jobs completed. Broad research goal remains active and incomplete.
