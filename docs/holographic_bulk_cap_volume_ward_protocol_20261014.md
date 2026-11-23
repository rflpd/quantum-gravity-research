# Independent Mean-Stress Volume Pairing Protocol

Use the actual source density from the frozen join-Ward script at
source48,heat72,boundary128, ell=.16. Construct W=integral rho L_D and
its physical AdS scalar derivatives directly in the bulk. Use the fixed
nonzero joining profile u, minimal m^2=-3/4, and
delta T_ab=-2sqrt(2) B_ab(W,u). This is the conditional mean cross sector;
do not call it the entire scalar stress or a gravitational solution.

On z in(.2,.8), x in(-.6,.6), y in(-.4,0), choose xi^x=v(z,x)h(y).
Use the established compact C3 spatial vector. Let h=0 for y<=-.3,
h=1 for y>=-.1, and h=6t^5-15t^4+10t^3 for t=(y+.3)/.2 in between.
This is C2 and identically zero near the lower face. Split quadrature
at y=-.1 and omit the identically zero interval below-.3.

Independently integrate the three volume terms

    -z^-1 [delta T_zx h v_z+delta T_xx h v_x+delta T_yx v h'].

Compare their sum to minus the scalar action pairing in the frozen
join-Ward report, without fitting coefficients or using the target to
define the bulk stress. The expected sign is positive. Compute product
Gauss-Legendre orders12,18,24 in each interval/direction. Require finest
relative error and18->24 relative change<1e-5. Record each directional
term separately. As a negative control remove the -3/4 mass term from
the tensor but leave the fields unchanged; require relative error>.001.

The source and bulk integration share the fixed scalar profile and source
helpers with the boundary computation; they do not share the action
integrand. No claim of statistical independence or total error certification.
The fluctuation sector's zero integrated response follows separately from
conservation and zero mixed join flux; it is not numerically computed here.
All failed gates must be preserved. This test does not solve gravity,
specify its measure, or establish the actual modular surface contribution.
