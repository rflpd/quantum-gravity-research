# Spatial-first weak angular selection protocol

Previous status-only turn made no research progress. This calculation tests
the next available analytic selection step, not a new physical inverse.

Freeze A>0, alpha>0, |b|=1, 0<rho<1, C=3/sqrt(2), q=rho exp(i theta),
W=qb/(qb-1)^2. The particular boosted metric is -12 C q^3/(Aq-p)^5.
The negative vertical contour and four spatial integrations by parts give

    I = T + C alpha^4/2 integral W q^3 J(Aq) dtheta
    T = -6 pi C b/A^4
    J(c) = -exp(-alpha c) E1(-alpha c).

E1 is principal, preserving both sides of its cut. Its implied J boundary
value is exp(-alpha x) Ei(alpha x) minus/plus i*pi*exp(-alpha x)
on the upper/lower side. Four boundary jets at p=0 are retained; only
the 6/(Aq)^4 term survives angular integration, producing T.

Independent prediction, g=-2pi b p^3/[A^2(A-bp)^2], a=A rho:

    I = T - C alpha^4/2 integral_0^a g(p) exp(-alpha p) dp.

For compact-interior tests, four integrations by parts leave a simple
pole jointly locally L1 in (p,theta), permitting Fubini and selecting
-C/2 Dp^4[g Theta(a-p)] on the open wedge. Joint L1 does not itself
assert uniform fixed-angle bounds. Tests smooth to the right boundary
have the extra T*phi(0); zero extension across p=0 changes this contact.

Predeclared samples: A=2,3.5; alpha=.4,1.3; phase=.3,1.1;
rho=.1,.4. Angular Gauss-Legendre orders128,256; real-p order96.
Compare routes and refinement at relative target scale1e-9. Independently
check J by real-p adaptive quadrature at c=.2+/-.3i,-.4+.2i with
absolute tolerance1e-10. Boundary-omission control must fail by >.9
target units. At least one sample must distinguish first extension by
>1e-5 target units. Record all failures without threshold changes.

This only selects among extensions after specifying spatial-first weak
analytic boundary values for the PARTICULAR correlator. It does not
establish the constrained physical mixed inverse, its Ward identities,
full source-smeared QES contraction, matter term or full entropy.

Read-only internal analytic review: Boyle,
01a13558-91c4-7612-b243-4733588f967b, verified signs, Fubini after
derivative transfer, E1 branches, boundary jets and difference contacts.
No external review or reviewer numerical execution is claimed.
