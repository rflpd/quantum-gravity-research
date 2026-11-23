# Angular support contract

Hypothesis: the zero-perturbation quadratic density in ell=2,m=0 fields on
the spherical magnetic background, divided by sin(theta), is an even quartic
in x=cos(theta). Rotational equivariance gives2 tensor product2 with L<=4;
the m1=m2=0 Clebsch-Gordan coefficient vanishes for odd L. Angular covariant
derivatives preserve the representation. This argument concerns the
covariant quadratic scalar, not individual coordinate components or finite
nonlinear perturbation amplitudes. See NIST DLMF34.3.5 and34.3(vii).

Reuse the three original dense physical-slot probe directions, with their
frozen units/background, r2,t=.7,u12,60digits. Fit only at x=0,1/2,4/5.
Validate at held-out +/-1/3,+/-2/3, the previous theta=1 anchor, and all
nonzero nodes of Gauss-Legendre3 and5. Reuse x=0 once.14 unique angles/probe,
42 tasks,32 single-native-thread workers,2MiB budget,100GiB reserve.

Require relative held-out fit error<1e-25 (normalize by max sampled norm,
floor1e-60). Three-point/five-point/analytic polynomial integrals must agree
within1e-25 relative, and the theta1 anchor match the retained Hessian within
1e-25. Include2*pi azimuth factor and divide coordinate density bysin(theta)
before integrating over dx. Omitting that division must alter the integral
by>1e-3 relative. Freeze failures, hashes and checkpoint every node.

No full matrix angular grid or proper-time integration. Finite directional
tests are not independent entrywise validation of all561 Hessian entries.
Do not turn a failure into a fit with extra powers or retune thresholds.
No new observations, downloads, installs, deletion or discovery claim.
