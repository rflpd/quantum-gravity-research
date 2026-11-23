# Two Fixed Spatial Settings

Freeze arm separations.08,.10m, same source centers/masses as the3mm benchmark,
same midpoint, holds0,2,4,8s. Keep ramp speed.10/1.67m/s, so ramp times depend
on arm separation. This is a design-identifiability check, not a measured setup.
No optimization over settings. Classical cancellation remains nominally zero.

Use full potential-difference phase with analytic ramps. Check independent
quadrature and the old.10m function. Compute sensitivity to a fractional phase
rescaling and midpoint error by complex step, verify midpoint derivative by
central differences. Contrast four cases: shared/shared midpoint/readout,
shared/separate, separate/shared and separate/separate. Express midpoint in mm.
Record singular values and the rescaling column projected orthogonally off
nuisance columns. Rank threshold1e-10relative, zero residual threshold1e-12.
No noise weighting or empirical sensitivity claims.

Essential extra control: add a common fractional source-mass scale error.
Because phase is linear in both source masses, its sensitivity equals the
tested rescaling at every spatial setting. Check finite+/-1% rescaling of both
masses without moving sources; this should mimic the diagnostic exactly.
This nuisance is not a claim of actual1% mass uncertainty. It is a structural
audit of what external calibration would be required. Generalized coupling or
probe-mass scale uncertainty has the same mathematical role in this model.
Use1e-10rad phase comparison and1e-7relative derivative comparison tolerances.
