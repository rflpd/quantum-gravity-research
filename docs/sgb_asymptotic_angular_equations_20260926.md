# Leading Angular Asymptotic Equations

## Calculation

Construct the linearized Christoffel and Einstein tensors directly around
Schwarzschild with arbitrary angular coefficients, using u=cos(theta):

    H1=t(u)/r, H3=c(u)+d(u)/r, H4=c(u)+e(u)/r.

Terms at higher inverse-radius orders do not affect the displayed leading
diagonal equations. Extract mixed tt/rr/uu/phiphi at r^-2, and ru/ur at r^-3
and r^-1 respectively, followed by the next order. Indices in the report use
the project's lower-first, upper-second mixed-tensor convention.

This calculation explicitly treats the diagonal sector around Schwarzschild.
For Kerr, spin corrections enter the diagonal background at relative r^-2;
the tphi background and its perturbation are O(r^-1), with inverse angular
factors suppressing their diagonal contractions. Power counting therefore
places their diagonal effects beyond these two orders. A fresh numerical
large-radius check using the full Kerr operator is still required before
promoting these rows in the rotating solver. This is not a full symbolic Kerr
derivation or an audit of the tphi asymptotic equations.

The scalar stress begins at r^-4 in the diagonal components and the
curvature-Hessian source decays faster. The displayed leading equations are
therefore homogeneous for the decaying scalar branch under study.

## Derived Relations

At leading order, the mixed ur equation gives c'(u)/2=0: c=C is constant.
Retain the existing peeling condition d=-C. At next order, the uu equation is

    u*t'(u)-t(u)-C=0.

Its solution is t=-C+A*u. Reflection symmetry excludes A. Smoothness through
the equator also excludes patching different constants on each hemisphere.
Then the mixed equation reduces to

    (u^2-1)*e'(u)+u*(e(u)+C)=0,

with e=-C+B/sqrt(1-u^2). Axis regularity excludes B. Substituting t=e=-C
annuls every extracted next-order component, not just those used to derive it.

Thus candidate additional asymptotic rows are

    H3(0,u) = constant, not fixed to zero
    r_plus * dH1/dx(0,u) + H3(0,u) = 0
    r_plus * dH4/dx(0,u) + H3(0,u) = 0.

These are equation-derived consistency conditions in the stated asymptotic
class, not new physical laws. The existing static analytic gauge solution
satisfies all three relations exactly.

## Checks And Reproduction

Even-Legendre kernels at ell_max=0,2,4,8 contain only the branch t=e=-C.
The leading c kernel through ell8 contains only a constant. General branch
identities above were also checked symbolically, so the conclusion is not
based solely on the finite polynomial tests.

An initial assertion exposed a SymPy 1.12 sign inconsistency:
lim[u->1-] 1/sqrt(1-u^2) returned -infinity. Substituting u=1-distance with
positive distance first gives +infinity, consistent with the positive interior
function. Both outputs are retained. Divergence, not its sign, excludes the
axis branch; no physical conclusion depends on accepting the incorrect sign.

Run `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_asymptotic_angular_equations.py`.
Add `--verify` for exact symbolic report replay. Report and static/script hashes:
`data/derived/sgb-asymptotic-angular-equations-v1/report.json`.

## Next

Validate these asymptotic coefficients against the full Kerr numerical operator
at increasing radii for angular polynomial probes. Then create a new constrained
fit variant, keeping the scale C free and retaining current unstable fits as
controls. Compare field, derivative, charge-coefficient and off-grid residual
stability across resolutions and weights. No rotating metric is qualified yet,
and there is no new-physics result.
