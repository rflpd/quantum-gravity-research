# Six-field Euclidean input contract

Reuse all six restored fields h0,h1,p0,p1,G,s, including existing validations.
The ansatz does not perturb g00. Change its background g00,g00 derivatives
to positive Euclidean signature, leaving the real Euclidean field amplitudes
unchanged. Check positive definiteness. This is NOT a Wick transform of real
Lorentzian amplitudes or an electric proper-time contour prescription.

For a complete scalar gauge jet lambda(t,r) through derivative order four,
p0=-lambda_t,p1=-lambda_r,s=lambda,h0=h1=G=0. Verify the associated potential
jets equal derivatives of Lambda=lambda(t,r)*Y(theta). All F,D,H must remain
unchanged under adding this gauge jet at fixed metric, including nonzero G.

Use the two existing fixture families scaled to small real Euclidean metric
amplitudes. Gauge amplitudes and all gauge jets are converted consistently
using the frozen e=.3,mu1000,chi_h1,eta.5 model. r2,theta1,t_proper=.7,u12,
55digits. Two independent tasks/two single-native-thread workers,1MiB output,
100GiB reserve. No grid, downloads, installs, deletion or frozen-file edits.

Require relative F,D,H,R and full-kernel change<1e-35, with each reference
norm floored at1e-40, not1. Removing the angular potential s from the gauge
shift must change both D and the kernel by>1e-4 relative. Save failures and
input hashes, refuse overwrite. Tests must separately check the complete
coordinate gauge derivative tensors and the four-field reduction.

This validates U(1) gauge input, not diffeomorphism Ward identities, corrected
background, constraints, complete Hessian, continuation, flux or discovery.
