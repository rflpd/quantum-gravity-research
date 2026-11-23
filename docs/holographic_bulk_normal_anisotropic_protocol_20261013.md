# Trace-free nonuniform normal-jet diagnostic

Independent polarization beyond the uniform finite-part alignment.
At the fixed wall, let delta gbar_ij=2*a(s)*E_ij*cos(px), a=s*exp(-3s),
E=diag(1,-1), with gbar_zz unchanged. The induced metric is unchanged.
Minimal scalar transformation gives delta I=-integral a*E_ij*d_i psi*d_j psi.
For k-l=(p,0), the DN variation is -2*k.E.l/(|k|+|l|+3)^2.

Center k=u+P/2,l=u-P/2. The plane heat trace per unit J_cos is

    exp(-ell^2*p^2/4)/(2pi) integral_0^infinity du u exp(-ell^2*u^2)
       mean_theta[-2*(u^2*cos(2theta)-p^2/4)/(rplus+rminus+3)^2].

The leading angular harmonic integrates to zero exactly. Subtract it
analytically before numerical angular quadrature to avoid false ell^-2
roundoff. At large u the mean is 3*p^2/(32*u^2)+O(u^-3), predicting
the logarithmic coefficient 3*p^2/(64pi), not a fitted value.

Use p=.5,1,2; ell .01,.003,.001,.0003,.0001. Angular Gauss order96,
with order64 comparison. Radial quadrature in ell*u, split at ell*p,
ell*3,.1,1,10. Require angular change<1e-7 absolute and finest logarithmic
slope within1% of prediction. Independent moderate-u direct versus
stabilized angular integral (<1e-10 absolute), p0 zero response and
large-u coefficient (<1e-4 relative at u1e6) are focused tests.

This tests whether a uniform-sector curvature-jet representative is
complete. It does not construct all counterterms, certify full Ward data
or identify the physical graviton. Do not change frozen uniform reports.
