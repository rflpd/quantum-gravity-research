# Two-Setting Identifiability And Amplitude Boundary

## Frozen Design

Arm separations8cm and10cm, unchanged source masses/centers, hold times0,2,4,8s.
Ramp speed remains.10/1.67m/s, so each arm separation has its own ramp duration.
No settings optimized and no empirical errors supplied. Midpoint offsets are
parameterized in mm; readout offsets in radians. Projection norms are Euclidean
diagnostics, not calibrated significance or attainable experimental sensitivity.

## Results

| Midpoint nuisance | Readout nuisance | Rank with amplitude | Projected amplitude-column norm |
|---|---|---:|---:|
|shared|shared|3|.04488953|
|shared|per setting|4|.03450877|
|per setting|shared|4|.00482503|
|per setting|per setting|4|9.73e-16|

Thus changing separation can break the earlier local degeneracy in this
restricted model if at least one nuisance is shared across settings. When
both are independently free, the signal remains absorbed by nuisance changes.
This does not establish achievable precision or justify assuming shared errors.

More fundamentally, a common fractional mass-scale nuisance absorbs the entire
diagnostic amplitude sensitivity in ALL four cases: projected norms<=1.79e-15.
The reason is exact, not numerical: the external-potential phase is linear in
the two source masses. Multiplying both by1+a has exactly the same effect as
multiplying the full phase by1+a for any trajectory in this fixed-source model.
The frozen +/-1% finite controls match within2.23e-16rad. A coupling/probe-mass
scale uncertainty can play the same algebraic role. This does NOT assert that
source masses actually have1% errors, or that independent weighing is impossible.

Consequently no collection of spatial settings alone distinguishes a constant
phase rescaling from an unrestricted common mass scale. External calibration
or a theory-specific non-amplitude dependence is necessary. Known ordinary
parameter degeneracies must not be mislabelled as new physics.

## Verification

Independent quadrature of potential differences agrees within6.67e-16rad.
Midpoint derivative checks agree within1.29e-10relative. The10cm function
matches the previous implementation within1.39e-17rad. All ten asymmetric-phase
tests pass, including additional hold-time checks and invalid-length rejection.
Prior design hashes and current code/protocol/test hashes verified. Artifacts:
data/derived/asymmetric-two-setting-v1/{design.json,checks.json}.
No downloads, solver, data fitting, external review or active jobs.

## Decision And Next Gate

Close the generic phase-rescaling design branch; do not add arm separations or
repeat hold-time sampling to overcome an exact mass-scale degeneracy. Keep the
reproduction and calibration limitations as requirements for future work.
The broader objective remains unresolved, and no empirical channel/gravity
discovery route has qualified.

Next bounded theory-facing task: inspect the already captured proposal's
Tilloy-Diosi example and original model source, identifying its linked phase
and dephasing predictions, regularization assumptions and physical dimensions.
Require a genuinely different predicted dependence before any new simulation
or acquisition. Compare with ordinary geometry/contrast nuisance directions;
do not treat a free damping or amplitude parameter as a theory or as observed
evidence. Reuse prior local audits first to avoid repeating closed work.
