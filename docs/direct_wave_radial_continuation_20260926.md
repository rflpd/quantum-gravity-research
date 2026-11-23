# Radial continuation and negative-frequency check

Date: 2026-09-26. Previous frequency batch was progress. This batch addresses
both failed radial preflights. No source integral rerun or new physics.

## Outward continuation

`scripts/direct_wave_radial_continuation.py` starts the s=-2 radial equation
from MST values AND derivatives at r=1.8,1.9,2.0. DOP853 uses tolerances1e-11
and1e-12, maximum step.02, and evaluates51 points on r=2.2..3.55. Angular
eigenvalues are from the previously checked qnm calculation. No amplitude fit.

At omega .7, all seed/tolerance variants agree within7.5e-13 in max-norm
value/derivative comparisons. Library TEUK and GSN agree with the continuation
within3.2e-13. W with GSN Up varies by5.3e-15 relative. Direct exterior MST
instead differs by83% in values and89% in derivatives. This identifies a
domain limitation of the tested MST evaluation, not a failure of the radial
equation. Outward continuation passes this exterior gate.

At omega -.5, direct negative-frequency MST seeds produce differences up to
1.32% across seed radii despite W conservation at9e-15. That attempt is REJECTED.
Conservation of W is necessary but cannot alone establish the correct boundary
solution. All variants and rejection are retained in
`data/derived/direct-wave-radial-continuation-v1/`.

## Negative-frequency alternative

For real omega, simultaneous `(m,omega)->(-m,-omega)` reverses K and conjugates
the radial potential while preserving lambda (the angular equation maps by
theta->pi-theta). The real-coordinate, unit-transmission ingoing boundary
condition transforms accordingly. Thus a positive-frequency m=-2 radial
solution can be conjugated to supply the negative-frequency m=2 seed.
This does NOT imply a fixed-m waveform reality relation.

`scripts/direct_wave_negative_symmetry.py` takes positive-frequency m=-2 MST
values and derivatives at the three seed radii, conjugates them, and integrates
the actual negative-frequency m=2 radial equation outward. Results:

- Seed-radius changes<6.3e-14 in the stated combined max-norm comparison.
- Agreement with native negative-frequency GSN In<1.1e-13.
- W variation with GSN Up<7.5e-15.
- Angular eigenvalues agree in the two parameterizations.

Results and arrays with hashes:
`data/derived/direct-wave-negative-symmetry-v1/`.
These support the conjugated-seed route at this parameter set, not every
frequency or an independent full-code validation. The original failed direct
negative-MST outputs remain unchanged.

Both scripts ran under external wall-time caps (40s/30s) and exited0 in less
than a second each. No new unit-test files; executed numerical variants and
script assertions provide these checks. All processes terminal.

## Next

Use the verified near-horizon representation and outward continuation as a
piecewise In evaluator, explicitly checking agreement in value and derivative
across its join. For negative frequency reverse m only in the auxiliary radial
solve, NOT in the physical m=2 source coefficients or trajectory phase.
Rerun the two rejected source frequencies with sampling/cutoff controls before
promoting this to a spectrum method. Existing successful source coefficients
should also be regression controls. No Gaussian/FFT changes are needed.

This is progress in GR numerical infrastructure, not a theory discovery.
Broad objective incomplete.
