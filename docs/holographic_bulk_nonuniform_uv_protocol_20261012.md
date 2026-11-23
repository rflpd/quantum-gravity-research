# Nonuniform UV coefficients: unfitted plane check

The actual-source main report passes6/6 and retains only identity
subtraction. Independent analytic review derived the additional power
and logarithmic terms, plus an exact elliptic-coordinate expression for
the plane shape integral. This follow-up checks those formulas against
the production transverse reduction; it does not estimate coefficients
from data or change the main report.

Use p=.5,1,2, ell=.16,.08,.04,.02, wall=.04. Compute unrestricted-plane
heat and conformal terms independently from radial/heat-time Bessel-I
integrals, with Gaussian radial u in[0,10] and heat time v in[0,.5], orders
96/144. Shape uses its exact Bessel-I/K expression. Compare all components
against direct2D folded momentum quadrature using the production transverse
kernels and a separate outer ky quadrature, orders96/144. Freeze relative
gates: heat/conformal cross-method<1e-8; shape cross-method<1e-5;
independent radial refinement<1e-8; direct plane refinement<1e-5.

Analytic divergent response per source Fourier weight, before sqrt(2)*pi:
1/(4sqrt(pi)ell^3)-wall*p^2/(16pi*ell^2)+p^2/(32sqrt(pi)ell)
-wall*p^4*log(1/(mu*ell))/(128pi). Use mu=1, unfitted.
Record subtracted plane values and the predicted finite limit
-wall*p^4/(256pi)*(log(16*mu^2/p^2)-EulerGamma-3).
Do not gate on apparent convergence from a handful of cutoffs.

Apply these independently fixed subtractions to saved actual-source p=1
components and to their saved y-domain refinement. Report cancellation-
sensitive absolute differences separately without promoting raw-component
gates to a proof of a full renormalized answer. Changing mu to2 must
produce the predicted local shift, absolute agreement<1e-8.
Save report with immediate hashes and full replay; retain failures.
Radial-contact shape transport and nonlinear counterterm completion remain
outside this finite-part, linearized subtraction audit.
