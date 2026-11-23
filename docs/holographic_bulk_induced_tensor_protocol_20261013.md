# Full induced symmetric tensor at finite heat and wall

For v=2A, define X=2ki Aij lj+(p²/2)trA. Show symbolically that
F[A]/Q-trA*Q/2=-X/Q. The full growing metric acts only on A_TT,
where L is aligned with nonzero P. Both heat legs give intrinsic kernel
-X*(r exp(-ell²r²)-t exp(-ell²t²))/(r²-t²).

Directly integrate LL and TT kernels separately, then subtract the
independently computed growing term from TT. Compare LL to
F0=1/(8sqrt(pi)ell³), and TT to H+C-wB-F0, ell=.08,.16,.3,
p=.5,1,2,w=.04. Absolute error<1e-8; angular96/144 refinement<1e-8.
For LT, use complete angular integration at representative radii and
require absolute<1e-10 (odd reflection control, not continuum proof).
At the symbolic level verify p_i Pi_ij=p_j F0 before identity subtraction
and zero after it; retain normalization δg=2A, not δg=A.
Check induced-curvature counterterm variation uses only A_TT and reduces
to the prior trace formula. This tests unrestricted-plane radial-gauge
boundary response, not full physical mixed inverse or nonlinear reference.
