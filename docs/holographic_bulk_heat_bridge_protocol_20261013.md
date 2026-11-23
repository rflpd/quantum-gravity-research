# Boundary to physical-graph heat bridge

Freeze the new conformal heat and old nonuniform graph calculations.
For unrestricted plane heat, compare scalar O squared response
D_new=ell^-3 d(ell p) against -2pi*(H+C)-2c, where
c=-sqrt(pi)/(4ell^3). The second term removes external source-volume
variation. Use ell=.15,.3,.6 and p=.5,1,2; absolute discrepancy <1e-9.
This verifies an operator/measure dictionary, not a new curvature term.

After the declared radial contact subtraction the physical graph adds
2pi*zeta*B to D_new. With boundary-only curvature subtraction, examine
zeta=a ell^2 for a=.5,1,2, ell=.08,.04,.02,.01. The wall excess alone
must approach a*p^2/8 (p=1) to relative<.001 at finest cutoff. This is
a negative control, not a physical signal. Check that varying a changes
the spurious limit. For actual reflected source multiply by
Jomega=2 sum w cos(x), grids64x128/96x192 relative change<1e-7.

Use independently fixed old graph counterterms, mu=1:
subtract zeta*p^2/(8ell^2)+zeta*p^4 log(1/ell)/64 from the wall excess.
The combined boundary-plus-wall response on the same paths must decrease
in magnitude and have finest absolute value<.001. No coefficients fitted.
Keep both residual pieces visible. This does not prove convergence on
arbitrary probes, a full tensor identity, off-shell differentiability or
physical homogeneous-mode selection. Preserve new exclusive report, input
hashes and full replay. Independent analytic challenge required.
