# Curved varying-field mixed current: boundary representation check

Date: 2026-09-24. Previous batch made progress with the flat mixed Green
identity. Inspection confirms that old September19 work already computed
local curved action Hessians, so this batch evaluates the newly assembled
covariant boundary current instead of repeating those Hessians.

## Implementation and fixed check

`scripts/weak_loop_curved_current.py` reuses the existing consistent coordinate
metric/A jet geometry from `nled_jet_response.py`, without changing frozen
dependencies. It evaluates the weak-loop Theta in both SI and reduced Q=0
representations. Coordinate tangent fields are transformed to the local
orthonormal frame, with covariant derivatives of h and delta F included.
The resulting vector is transformed back to coordinates and multiplied by
sqrt(g) BEFORE taking its field-space variation.

The metric connection, frame, raised indices, curvature, field derivatives
and volume density are all recalculated on each perturbed coordinate jet.
The local covariant derivative of Z(F) uses its exact quadratic directional
derivative along nabla F. The reduced and SI formulas share H=K+boxF/15,
but differ in their gradient boundary terms and connection potential.

Define the vector density Jdens^mu=sqrt(g) F^{ab}nabla^mu F_ab/36. Check

    Theta_SI_density(delta)-Theta_reduced_density(delta) = delta Jdens
    omega_density(h,a)=delta_a Theta_density(h)-delta_h Theta_density(a)
    omega_SI_density = omega_reduced_density.

The first comparison uses direct finite differences of Jdens independently
of the Theta difference. The second antisymmetrizes the full potentials.
Perturbations commute as additive changes to coordinate primitive jets.

Inputs, steps and thresholds were encoded in the test before execution:
Euclidean magnetic RN coordinate jet at r=3/2, eta=1/2, chi=1/10, mass scale1.
The metric tangent adds g/5 (including its first and second derivatives) to
the existing off-diagonal metric mode; this creates nonzero volume variation.
The gauge tangent uses the existing transverse mode with delta A_phi=2/7
at the evaluation point. See `fixture()` for all primitive components.

Use60-digit mpmath, central steps1e-10 and5e-11, absolute residual threshold
1e-18 for boundary-map, current-representation and step comparisons. Require
both nonzero current and a volume-omission effect larger than1e-8. These are
local algebraic probes, not an on-shell self-consistent matter solution or
a parameter choice certified within a heavy-mass expansion.

## Results

At step5e-11 the coordinate current density, excluding the common loop
prefactor, is approximately

    (-0.005164914735483111518203237,
     -0.001990985384943447789287321,
     -0.0008855636673729514789307881, 0).

Maximum component differences:

- SI versus reduced current:3.552545579939572499e-24.
- Half-step versus full-step current:2.5750983649774944892e-23.
- Omitting volume variation:0.00037925925925925925926.

The direct boundary-map checks also pass the1e-18 threshold. All13 focused
test methods pass together in5.792seconds. No full-project suite run.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_weak_loop_curved_current tests.test_weak_loop_mixed_current tests.test_weak_loop_curvature tests.test_weak_loop_boundary tests.test_gradient_metric_connection tests.test_gradient_em_current -v`.

## What this establishes and what it does not

This is a nontrivial curved varying-field boundary-map and volume check for
one mixed perturbation pair, extending the previous flat constant-field
calibration. The printed current is a mathematical diagnostic, NOT an
energy flux, measured signal or new prediction for an astrophysical object.

The two representations share their curvature term. Consequently their
agreement CANNOT independently validate that term on curved backgrounds.
The flat mixed Green-identity check remains useful but does not fill this
gap. The complete curved bulk-Euler/current comparison promised by the
broader plan is therefore still incomplete. No claim of on-shell conservation,
all-field Hessian validation, or correct physical normalization follows.

Next calculation: independently compare the curved current divergence with
the coupled weak-action Euler variations, including curvature commutators.
This needs higher consistent background/tangent jets than the present local
potential evaluator. Do not substitute more representation checks for it.
Lorentzian continuation and physical mode projection also remain necessary;
the current helper uses the existing Euclidean Cholesky geometry only.
The full all-field action, corrected background, constraints, order reduction,
EFT remainder and qualified observable still gate production. NO-GO remains.
No discovery, downloads, new scientific source acquisition or ongoing jobs.
Source ledger unchanged at4,375,978,153bytes; research objective active.
