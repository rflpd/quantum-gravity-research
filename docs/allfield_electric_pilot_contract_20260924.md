# Spherical electric curvature Hessian pilot

Fixed r=2,theta=1,eta=.5,mu1000,chi_h1,e=.3. Existing Euclidean spherical
mode primitive with G=s=0 held fixed, p0,r=a/(e/mu^2), other perturbation jets
zero. Scale ALL gauge jets, background and variation, by e/mu^2. Vary F,D,H
together; do not hold gradient tensors fixed. No claim of full constraints,
Wick continuation, horizon flux or on-shell loop-corrected perturbation.

At proper time t=.7 compute d^2 K/da^2 including sqrt(g) and all retained
curvature/gradient terms. Compare direct projected zero-block differentiation
with the independent full-matrix evaluator at nonzero a. For S(h)=K(h)+K(-h),
[S(2h)-S(h)]/(3h^2)=K''(0)+5h^2 K''''(0)/12+O(h^4). This never calls the
inverse-matrix route at singular F. It is a numerical approach to the limit,
not a theorem about differentiability or a general zero-frequency oracle.

60digits, h=.001,.0005, u12/20 (refine u at fine h). Repeat as a weak-field
control with all gauge jets scaled bylambda=.001; divide Hessians bylambda^2.
Reference is2*t^3*sqrt(g)*C_SI evaluated on the variation tensors, where
C_SI=-RF^2/72+RicFF/180+RiemFF/36-D^2/180+F box F/36.
Use the published weak limit, not an integration-by-parts-reduced density.

Twelve independent tasks, at most12 worker processes with one native thread
each. No t/angle integration, parameter scan or downloads.1MiB output and
100GiB free-space reserve. This is the entire bounded pilot, not approval for
a dense48-slot Hessian. Preserve failure and source hashes; refuse overwrite.

Relative errors normalize by max(abs(projected/lambda^2),abs(weak reference),
1e-60), NOT by1. Require route, h change and both u changes<1e-5; imaginary
error<1e-30. Weaklambda control must match SI within1e-4 relative. Setting
both D,H tozero must change the Hessian by>1e-4 in the same normalization.
An equal p0,r=p1,t cancellation is only an F01 control, not proof that all
field derivative jets are gauge. No physical discovery interpretation.
