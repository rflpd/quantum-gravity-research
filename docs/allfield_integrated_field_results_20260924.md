# Integrated explicit field-response check

Date: 2026-09-24. Previous batch: progress on the fixed-proper-time curved
bulk/current identity. This batch evaluates one explicit F-direction response
after proper-time integration, with field-step and both quadrature controls.

## Scope and implementation

Frozen contract: `docs/allfield_integrated_field_contract_20260924.md`.
Runner: `scripts/allfield_integrated_field.py`.
Receipt: `data/derived/allfield-integrated-field-v1/checks.json`.

Use the generic invertible Euclidean F,D,H,R,V fixture from the direct-matrix
field-response audit. Hold independent raw D,H,R and metric fixed; shift
F -> F +/- epsilon V. Recompute the determinant, field blocks and ALL retained
operator coefficients for each shifted field. Project contractions once per
panel job, then integrate the original kernel with exp(-t)/t^3. The common
physical loop prefactor and dimensionful conversion are excluded.

This defines a partial derivative of the raw operator-basis action, not a
globally consistent field perturbation on a black-hole solution. It is only
one direction of integrated C_F, not a complete coefficient tensor/current.

Run50 tasks across32 single-native-thread process workers.50digits, t panels
[0,.01,.1,1,5,20,60]. The four(t order,u order,epsilon) settings are
(16,16,1e-4),(24,16,1e-4),(24,16,5e-5),(24,24,5e-5). This separates outer
quadrature, field-step and inner-quadrature changes. Additional plus/minus
fine-order jobs estimate the60..90 tail response. No tolerance changes.

## Results

All encoded checks pass. Wall time39.096seconds. The fine response is

    d integral K[F]/d epsilon = -0.1997066329223339211575503320271373111393

up to an imaginary arithmetic residual of7.52e-51. Normalized changes:

    t quadrature = 2.058420073012899e-16
    field step = 1.342228428941470e-10
    u quadrature = 6.210706850896842e-18
    finite tail response = 8.020323086010260e-28.

The normalization max(1,|fine response|) equals1, so these are absolute errors
for this fixture, not fractional errors relative to its magnitude. The sign
and magnitude are not physical energy, absorption or a novel observable.
The imaginary residual is not evidence of particle production.

## What was not proved

A finite quadrature sum commutes algebraically with a finite difference.
That equality alone is NOT an independent test of variation/integration
interchange. This batch supplies separate numerical convergence evidence for
the integrated directional response, not a theorem about the infinite integral.
The60..90 result also does not rigorously bound90..infinity or omitted physics.

A sufficient local interchange argument would require an integrable uniform
bound on the relevant field derivatives of exp(-t)K/t^3 across a neighborhood
of the background, and analogous bounds for the covariant current derivatives.
The retained weak expansion has removable small-t behavior after subtraction,
but no full such bound/certificate was established here. Lorentzian electric
poles or changing quantum states are outside this Euclidean check entirely.

## Reproduction and next gate

Run (refuses overwrite):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_field`.
Offline hash and decision replay:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_field -v`.
Offline source hashes and decisions replayed successfully in0.003seconds;
this is not independent numerical reintegration. No full-suite run.

Next integrated COUPLED current in the verified curved sector, with controls
on the current/variation operations themselves rather than more raw scalar
field directions. Proper-time tail and derivative interchange limitations
must remain explicit. Corrected background, physical mode/constraint system,
order reduction, EFT remainder and a qualified observable still gate production.
Production stays NO-GO. No discovery/downloads/new source acquisitions;
ledger4,375,978,153bytes unchanged. No jobs remain; full objective active.
