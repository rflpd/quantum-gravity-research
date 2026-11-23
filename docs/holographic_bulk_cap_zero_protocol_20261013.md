# Cap metric zero-momentum protocol

Derive the Cartesian P->0 limits of C0,C2 and Pi at fixed ell=.16,
wall=.08 using the full actual cap weight. Compute the exact zero-mode
loop with coarse radial16/angular48/source24 and fine24/64/source24;
refine source32 separately. Require coefficient-norm refinements <1e-4.
Compare Cartesian C0 at |P|=.1,.05 in direction (1,.7) to the analytic
zero-loop tensor; require decreasing difference and finest <.1 relative.
Do not fit a nonanalytic exponent or replace the exact zero constraints
with a limit without specifying the Fourier function class.

Retain the same momentum cutoff192 and stable cap transform. Record
off-diagonal reflection residual and anisotropic diagonal difference;
the latter is resolved only if ten times the quadrature/source change
is smaller. Analytic domination must handle rho->0 as well as infinity.
Test the arbitrary traceless zero-mode wall slope separately, so regular
continuation is not confused with eliminating delta(P) homogeneous modes.
