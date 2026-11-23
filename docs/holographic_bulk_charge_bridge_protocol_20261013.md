# Zero-heat Euclidean-to-Lorentzian constraint charge test

Before calculation: independently integrate Euclidean Bzy=Kz*Ky over
the boundary plane half-space y>=0, retaining ket and reflected bra.
Integrating the Euclidean radial momentum constraint over x gives
derivative_y integral Pi_xx dx = -16*pi*G integral Tzy dx.
With a decaying plane branch this determines integral Pi_xx at y=0.
Compare its charge (16*pi*G*w)^-1 integral Pi_xx dx to the already
frozen Lorentzian excised source energy. Do not impose the answer as a
boundary datum. This comparison is zero heat only and checks an
integrated constraint, not the full physical inverse or time momentum.

Verify the spatial curvature variation independently from Christoffel
symbols for z^-2 diag(1,1+epsilon*q(z,x)). Require exact symbolic
delta R=z*q_z-z^2*q_zz. Check the Euclidean integral analytically and
with independent quadrature at a=.3,.6,1.2 and w=.02,.08 to relative
1e-9. Convolve the Euclidean expression with source96 and compare to
the frozen energy report at all three walls to relative 1e-10.
Retain possible inner-boundary charge explicitly. No passing numerical
test is allowed to identify radial slope with canonical time momentum.
