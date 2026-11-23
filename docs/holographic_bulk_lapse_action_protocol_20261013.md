# Lapse-dependent action verification protocol

Check ds^2=z^-2[N^2 dz^2+exp(2a)dx^2+exp(2b)dy^2] directly.
Use the fixed EH+GHY+lower-area action and G=1, per unit tangential area.
Derive scalar curvature and lower-oriented K from Christoffels, with
arbitrary positive N(z). Verify EH density minus the proposed ADM density
equals 2*d_z(area*K_lower). Include both actual outward GHY orientations.

Numerical benchmark: wall=0.2, widths=0.4,0.2,0.1, u=(z-wall)/width,
A=-(1-u)^3/width, f=(boundary_value+u)*(1-u)^3, g=0;
a=epsilon*A+eta*f, b=epsilon*A, N=1-epsilon*z*A'.
Use boundary_value=0,1. Upper values and first derivatives vanish.
The C2-supported profiles test the identity but are not actual-source
profiles or cutoff functions constant in a lower-wall neighborhood.

With 50 decimal digits, centered mixed differences of the unreduced action
use steps 1e-5, 5e-6, 2.5e-6. Full predicted Hessian is zero. Require
finest absolute error <1e-5 and each refinement to reduce it by at least
factor 2, unless both errors are below 1e-30. Also compare unreduced and
ADM actions at epsilon=0.0001, eta=-0.0002 to absolute tolerance 1e-40.
The missing-lapse action has predicted Hessian
-integral A'*f'/z /(8*pi); require its magnitude >1e-4 and finest
relative error <1e-5. Verify the baseline action 1/(8*pi*upper^2).

Keep report, source hashes, samples and any failed gates. Fresh replay
uses the existing report replay helper. No fitted coefficients or source
Einstein equation define the action. This validates the starting action
and one homogeneous sector, not the actual-source weak limit, general
boundary-varying gauge invariance, state matching or modular/QES entropy.
