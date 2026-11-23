# Radial action collar Schur complement

Derive the wall slope from the existing EH/GHY radial Hessian and the
canonical smooth scalar force, retaining the scalar interface endpoint.
Fix q(epsilon)=a, q(w)=b. Do not identify conformal q(0)=0 with q(w)=0.
Test the independent unreduced quadratic radial action by varying b for
trace, traceless and shear probes with fixed source and lower datum.
Use w=.08, epsilon=.02,.01, G=1, Gauss orders64,96, central step1e-5.
The source test includes a1/z term, as in the actual boundary layer, plus
nonconstant matrix forcing. Require relative action derivative error<1e-7.
Test the actual mode's wall data against the action-derived relation at
the three internal momenta of the frozen Dirichlet report, ell=.16 and
external P=(1,.7), requiring residual<1e-10.

This is a radial variational identity plus a wall-constraint comparison,
not independent global state selection or a full normal-contact action.
Keep any failure report. No entropy target or fitted coefficient enters.
