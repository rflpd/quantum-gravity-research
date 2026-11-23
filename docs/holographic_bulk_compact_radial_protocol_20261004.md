# Bounded Radial-Face Repair Protocol

Frozen before qualification on October 4, 2026. This is a new numerical
probe; all prior inputs and failed reports remain unchanged. The exact
advanced compact external source, its normalization, the complete Wightman
TT kernel, and positive-width cap observation `(0.7, 2.4, 0.35)` are fixed.
The cap source is NOT integrated. No coefficient or target is fitted.

For fixed outer Rindler radius R > 2.3/0.7, integrate source time
s in (0.7,1.3), source position b in (1.7,2.3), and angle theta between
`asin(1/R)+asin(b/(s*R))` and `pi+asin(1/R)-asin(b/(s*R))`.
Set A=R^2 sin(theta)^2, B=b cos(theta)+s, C=b^2-s^2 and use the
positive root of `A sigma^2-2 B sigma-C=0`. Use `C/(sqrt(B^2+A*C)-B)`
when B<0 to avoid cancellation. Then
`t=s-sigma, z=sigma sin(theta), x=b+sigma cos(theta)`,
`T=atanh(t/x), Y=log(R*z)`.

The absolute Jacobian is `sigma^2/[z*(b*x-s*t)]`. The directed radial
measure is positive `R*Jacobian db ds dtheta`. Multiply the spatial bump
once; the time bump and its derivatives enter the exact per-source
gradient. Transform this ordinary plane gradient using the unchanged
pair.plane_coordinates Jacobian, form face_tensor with axis 1, and raise
both kernel source indices with the unchanged ward.metric.

## Predetermined Numerical Gates

Use Gauss-Legendre rules separately on s, b and the affine angular interval.
The source order applies to both s and b. Retain coarse r32 rows
`(source,angular)=(24,32),(32,32),(48,64),(64,96),(96,128)`.
At EACH R in 8,16,32,64 compute the full rectangle
`(128,192),(192,192),(128,256),(192,256)`.
The qualified row, if any, is (192,256). Compare source 128 to 192 at
both angular orders and angular 192 to 256 at both source orders.
Every relative six-component tensor-norm difference must be <1e-4.
Also record component changes; require <1e-4 relative to each final
component's magnitude (floor 1e-12). Nonzero final norm must exceed 1e-5.
Retain all coarse rows and their differences, including actual failures.
Do not revise this schedule or tolerance in response to results.

Compare the unfitted `-collapse.boundary_hessian(observation, order)` at
orders 64 and 96; require relative refinement <1e-10. Report each finite
radius's difference from order-96 target and adjacent-radius changes
separately from quadrature diagnostics. These are not infinite-radius
error bounds, and target agreement is not a normalization control.
Preserve the prior failed ordinary radial rows and their refinement,
and compare them to the new result at the same cutoff.

Independent tests cover the radial equation, both t=0 endpoints,
inside/outside t>=0 cutoff, coordinate inversion, finite-difference
Jacobian, ordinary plane gradient at nonzero t, recovery of the existing
integrated gradient, positive orientation, and replay strictness.

## Artifact Discipline

Use at most 12 workers with BLAS/OpenMP threads set to one; default four
workers leaves capacity for the parent's eight workers. Process pools
must join before completion. Record SHA-256 receipts of frozen inputs
before and after computation and reject changes. Use only JSON-native
types and reject nonfinite serialization. Serialize fully and compare a
JSON roundtrip with holographic_report_replay.verify before exclusive
report creation. First write a separate dry-run report; perform a full
independent replay against it before the final exclusive freeze. The
existing replay helper's roundoff floor applies only to its named
diagnostics; raw arrays and hash metadata retain strict comparisons.
Unqualified results are valid retained experiments, with nonzero CLI exit.

This work establishes at most bounded radial quadrature qualification.
It makes no claim of full compact collapse, cap-eta removal, full modular
integration, entropy, unification, selected-diagram completion, or new
physics. Scalar endpoint controls belong to the parent and are untouched.
