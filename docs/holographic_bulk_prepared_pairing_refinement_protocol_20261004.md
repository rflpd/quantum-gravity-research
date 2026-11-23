# Prepared Pairing: Resolved-Onset Quadrature

October 4, 2026. The original report failed finite-volume, spatial
refinement and boundary refinement gates. It remains frozen and is replayed
as a failing result. This supplement changes only quadrature partitioning
and resolution, not the integration region, source, normalization, or
acceptance thresholds. It imports the frozen analytic-jet implementation.

The source radial root first enters its temporal support at radius .7.
Third metric jets involve fifth derivatives of that flat bump. The
single Gauss rule at 24/40/64 nodes does not resolve cancellation through
that onset: its finite source refinement is already much smaller than
its spatial error. Use z panels [.65,.675,.7,.7125,.725,.75,.8,.9,1.05]
and x panels [1.8,1.9,2,2.1,2.2], with 12,20,32 Gauss points per panel.
Probe order384 and prepared96 are fixed; use probe512/prepared128 for
the independent source control at order32. Full volume and four faces
remain independently integrated. Original 1e-6 identity/refinement
thresholds apply. This is one bounded refinement, not unlimited grids.

For the exhausted lower face use x panels at spacing .1 from 0 to 4,
12 and20 nodes per panel, probe768/prepared96. At20 points use
probe1024/prepared128 as the independent source control. Keep epsilon
.2,.1,.05,.025 and the original 1e-5 relative refinement threshold.
The absolute flux integral remains recorded but is NOT a fitted error
bound for the signed result. A failed numerical gate is not upgraded by
the separate analytic estimate.

Store a new report, retain v1 provenance and replay both reports. The
full initial-slice zero, if accepted, rests on the analytically reviewed
support/falloff argument, not an extrapolation from these finite samples.
