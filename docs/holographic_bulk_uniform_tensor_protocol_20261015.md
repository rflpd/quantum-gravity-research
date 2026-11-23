# Constant Tensor and Directional Infrared Protocol

Use independent flat uniform metrics diag(exp(2sx),exp(2sy)), fixed scalar
J,chi, ell=.16, radial epsilon=.005, identity subtraction. Half-density
heat multiplier is exp[-a(exp(-2sx)kx^2+exp(-2sy)qy^2)], covariance is
Cfp(hypot(exp(-sx)kx,exp(-sy)qy)). Recompute the functional at finite
sx,sy to test its derivatives; do not infer the constant tensor from
the nonzero-mode reconstruction. Bxx=.5 dW/dsx, Byy=.5 dW/dsy in the
existing no-half metric-pairing convention. Uniform shear response is zero
by the odd transverse-momentum integrand for this y-only mask and base
translation-invariant covariance. Do not infer isotropy.

The local curvature-reference alternative has zero derivative in these
constant flat families. Other unselected local UV/reference terms may
change the result; this does not settle the physical scheme.

Configurations source16/grid1537/L10 baseline,source24/grid1537/L10,
source16/grid3075/L20. Compare Frobenius relative changes<1e-3. Require
baseline finite metric derivatives atstep1e-5 to agree<1e-7 and Bxx equal
the independent ket functional by x scaling<1e-8.

Compare tensors at |q|=.01,.001 along x,y,diagonal using the existing
mixed mode function, same baseline source/grid. Require finest directional
differences from the independent constant tensor<1e-3, report any failure
and all intermediate values. This samples local infrared continuity, not
a global regularity/decay proof. Small qy is not a torus Fourier frequency;
boundary effects and nonperiodic probe extension remain qualifications.
No new physical source scheme, gravitational inverse or entropy sum.
