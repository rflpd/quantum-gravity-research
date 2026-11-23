# Heat-source outer metric protocol

Freeze before production. Same finite-wall heat source and fixed minimal
mass as the heat-wall argument, G=1, wall=.04. Source Fourier convention
Jhat(P)=integral exp(-iP.x)J(x)d2x. Work in the longitudinal/transverse
basis of P. Heat weights each scalar leg with exp(-ell^2*k^2/2).

For k=u+P/2,l=u-P/2,r=|k|,s=|l|,Q=r+s,d=k.l, integrate the canonical
stress radially to obtain the outer coefficients qmetric=z^2*C2+C0+R(z).
Use the globally compatible boundary constraints for initial q'(wall),
not the source-separated singular I4 expression. Independently compare
sigma=C2_LL/p^2 with its reduced integrand

    16pi^2/sqrt(2) * [wall*(1/2-2*u_L^2/Q^2)-2*u_L^2/Q^3].

All integrals include d2u/(2pi)^2 and exp[-ell^2*(u^2+p^2/4)].
Numerical p=.5,1,2 with ell=.16,.08, plus p=1,ell=.04. Angular orders
96 and64, radial adaptive quad_vec on t=ell*u in[0,10], split at
ell*p/2 and ell*p. Preserve quadrature error estimates (not rigorous bounds).
Test remainder at z=wall+8/p and wall+16/p. Actual source Fourier weights
at P=(.5,0),(1,0),(0,1),(1,1) use64x128 and96x192 source grids.

Frozen gates: coefficient angular refinement <1e-6 relative to coefficient
norm; C2_TT and C0_TT+2*C2_LL/p^2 norm-scaled errors <1e-8;
reduced sigma agreement <1e-8 relative; outer remainder decreases and is
<1e-4 of norm(z^2*C2+C0) at the deeper sample (normalization uses sum of
norms to avoid cancellation); source Fourier relative refinement <1e-7;
zero-p sigma agrees to1e-9 with pi/sqrt(2)*(wall/ell^2-sqrt(pi)/(2ell));
omitting initial data leaves nonzero C2_TT with norm-scaled error >1e-3.

Symbolic/independent tests: radial stress primitives versus direct radial
quadrature, coefficient reduction, explicit radial-gauge Lie derivative,
and zero-p limit. The outer remainder is an analytic consequence of the
radial integral, not an independent physical solution. A growing vacuum
coordinate term is not automatically an admissible gauge transformation
on the global geometry. No uniform small-p, global regularity, source
counterterm, actual modular/QES or entropy completion claim.
