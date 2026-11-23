# Prepared Source and Axisymmetric Einstein Constraints

October 4, 2026. Prospective calculation following the physical-domain
decision after the gauge bridge. The previous turn was progress: it
established an explicit separated representative map and checked its
finite boundary term. This batch tests a DIFFERENT question: how a
physical single-graviton projection relates to the nonzero sourced metric.
Keep the original full reconstruction objective active.

## State and Sector

The unchanged ket source on the global cylinder has angular weight1/(2pi)
and j(s)=exp(-s-1/s-1/(2-s)), 0<s<2, preparation gap1/2. A rotation-
preserving regulator/action makes its tangent have total angular momentum
zero. The regular global-AdS vacuum single-boundary-graviton sector has
L_-n|0> and barL_-n|0>, n>=2, angular momenta +/-n and norm
c*n*(n^2-1)/12, with c=3/(2G). Thus the proposed projection onto THAT
sector is zero. The independent review must challenge the sector,
zero-mode exclusion, and global-versus-wedge interpretation. This is
not permission to drop constraints, matter, boundary modes or surface terms.

The stronger vacuum-module orthogonality of a renormalized nonidentity
primary is conditional on that operator definition; do not use it to
pretend the order-G state dictionary has been finished.

## Actual Global Source

Use Lorentzian coordinates (t,r,phi), A=1+r^2. The angular integral of
the prepared scalar descendant is exact:

    a_sigma=sqrt(A)[cosh(s+.5) cos(t)+sigma i sinh(s+.5) sin(t)],
    f(t,r)=integral_0^2 ds j(s) sum_sigma
           (2a_sigma^2+r^2)/(16(a_sigma^2-r^2)^(5/2)).

The two terms include the reflected bra. Use |t|<=.3 for numerical
controls so the displayed powers stay on the connected preparation sheet.
This is the SAME f=F_J with (Box-3)f=0, not a new fundamental field.
At t=0 it must match the existing independent global-source formula.

Set kappa=-3/sqrt(2). The first metric derivative divided by G is
h_TT=kappa H[f], H=nabla nabla-gf; the corresponding matter tangent is
T1=kappa H[f]/(16pi), so E[h/G]=8pi T1=kappa H[f]/2.

## Constraint Representative

Define I(t,r)=integral_r^infinity ds s f(t,s)/(1+s^2)^2. The proposed
boundary-trivial gauge vector from h_TT to diagonal areal gauge is

    v^r=kappa(r f-A f_r)/2,
    v^t=kappa f_t/(2A)-kappa I_t/2,
    h_rr=kappa(r f_r/A-r^2 f/A^2),
    h_tt=kappa(f+A I_tt), h_tr=h_phiphi=0.

For ds^2=-(A+G a)exp(2G b)dt^2+dr^2/(A+G a)+r^2 dphi^2:

    a=kappa(r^2 f-rA f_r), b=-kappa(f-r f_r+I_tt)/2,
    a_r=-kappa r H_tt/A, a_t=-kappa rA H_tr,
    b_r=kappa r(f_rr+f_tt/A^2)/2.

Test both metric gauge identities and ALL linearized Einstein components,
not merely radial constraints. Independently integrate the mass constraint
from a(t,0)=0 and the lapse constraint from b(t,infinity)=0. Test that the
complete first-order boundary mass is zero although the interior response
is not. Do not confuse this linear-in-source mass with its positive
quadratic energy, a binding coefficient or an entropy correction.

## Numerical Checks and Thresholds

Compute at t=0,.17,.3 and r=.2,.8,2,5. Source quadratures64 and96;
compactified lapse quadratures64 and96, with source96 used for the
independent radial integrations. Compare each refinement below1e-7.
Use the existing direct metric-jet Ricci helper with an inert flat fourth
coordinate; only its physical3D Einstein components are retained, as in
the earlier covariant exchange check. Two complex-step sizes1e-25,1e-20
and a centered real metric perturbation step1e-3 check that operator.
Normalized Einstein and local scalar/gauge/constraint residuals must be
below1e-8; direct mass/lapse integrations below1e-7 (floor1e-12 for a
vanishing scalar target). Record nonzero interior response and the
normalized failure produced by replacing it by zero.

At radii8,16,32,64 record boundary falloffs and regular-center behavior.
Use analytic f=U(t)r^-3+O(r^-5) for the boundary conclusion, not a fit to
these points. The pure homogeneous zero modes must be treated separately:
a constant mass perturbation changes the regular center, while a constant
lapse perturbation changes the fixed boundary clock. Neither supplies a
regular vacuum single-graviton mode with angular momentum zero.

## Limits of the Result

The gauge vector is proper at the source-free Lorentzian conformal boundary,
not necessarily zero at the entangling surface. Preserve its surface charge.
No Euclidean source-contact renormalization, full operator commutator,
bare homogeneous cut, gauge-current exhaustion or physical entropy surface
term is completed by this check. The frozen compact zero is retained.
Parallelize independent cases up to28 parent workers with BLAS1; preserve
the source receipts, original input hashes and all failed checks.
