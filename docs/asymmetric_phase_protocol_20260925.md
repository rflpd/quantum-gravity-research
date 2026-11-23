# Fixed Asymmetric Source Phase Audit

Source: captured arxiv2502.03489v2, equations11-16. No empirical fit or geometry
search. Two explicitly conflicting source readings: left surface gap1mm versus
3mm; R1=.0063m, L=.1m, M1=.02kg, M2=.04kg, d1=L/2+R1+gap,
d2=sqrt(2)d1. Use133u, u=1.66053906660e-27kg, G=6.67430e-11 SI,
hbar=1.054571817e-34 SI. These fixed constants are sufficient for a rounded
benchmark, not a precision metrology uncertainty budget.

Symmetric linear ramps T=1.67s each and hold H=4s. Integral of arm separation
is L(H+T). Center fixed, sources static, spherical exterior potential assumed.
Classical phase = A(M1/d1^2-M2/d2^2), A=GmL(H+T)/hbar.
Full phase = H*omegaQ(L) -4GmT/(hbar L) *
 [M1 log(1-L^2/(4d1^2))-M2 log(1-L^2/(4d2^2))].
Compare against quadrature of potential differences along the ramps and hold.

Analytic classical-phase gradient in order(M1,M2,d1,d2):
A*(1/d1^2,-1/d2^2,-2M1/d1^3,2M2/d2^3).
Midpoint displacement changes d1 by+z and d2 by-z; derivative is g_d1-g_d2.
Check central finite differences, one parameter at a time, relative step1e-5.
Derivative relative tolerance1e-7; phase equality1e-10rad, cancellation1e-12rad.
Report full-phase gradient too, from complex-step1e-20 and independent central
differences. Report one-at-a-time residual thresholds for1% of full phase.
That1% is a diagnostic target chosen here, NOT an experimental confidence bound.
No simultaneous systematic control or achievable precision can be inferred.

Check caption/main-text kinematics directly: .006 versus .06m/s over1.67s.
Interpret all discrepancies as source-version/rounding checks, not new physics.
