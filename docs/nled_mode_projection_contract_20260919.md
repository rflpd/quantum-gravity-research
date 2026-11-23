# Physical mode projection: bounded calibration contract

Date: 2026-09-19. This implements part of step 3 of the approved plan, not
the complete corrected wave action. Freeze this contract before the batch.

## Scope and conventions

Use the retained Nomura/Yoshida/Soda 2004.07560v2, PDF pages 6-9,
Eqs. 3.9, 3.12, 3.20-3.24. Type I is odd metric plus even electromagnetic
perturbations on a magnetic background. Choose real, unit-normalized ell=2,
m=0 and retain h0, h1, p0=f02, p1=f12 independently. No constraints are
substituted. The RN radius is measured in horizon radii, f=1-(1+eta)/r+eta/r^2.
The primitive fields are

```
Y = sqrt(5/(16*pi))*(3*cos(theta)^2-1), S = sin(theta)*Y',
g_03 = h0*S, g_13 = h1*S (and symmetric components),
A_0 = -p0*Y, A_1 = -p1*Y, A_3 = -chi*cos(theta).
```

Coordinate jets must represent arbitrary local time/radial derivatives of
these four functions, not a single Fourier wave. Metric jets through order
2 and potential jets through order 3 are required. Angles exclude the
coordinate poles. A gauge addition d(lambda*Y) provides a negative control.
The implementation is not a global monopole potential across both poles.

The primary calibration is the coefficient of amplitude squared in the
angular integral of sqrt(g)*F^2/4, with charge-absorbed F and gauge coupling
set to one for this algebra check. It is NOT the gravitational action.
Canonical units require an overall 1/g^2 in the Maxwell action and the
corresponding consistent rescaling of potential perturbations. Eta and chi
are independent off-shell algebra inputs here; these tests do not establish
an Einstein-Maxwell background for arbitrary physical particle parameters.

An independent inverse-block derivation must be recorded. Its Euclidean
answer, with j=6 and q=partial_r p0-partial_tau p1, is

```
Q_E = r^2*q^2/2 + j*(p0^2/f + f*p1^2)/2
    + j*chi*(p0*h0/f + f*p1*h1)/r^2
    + j*chi^2*(h0^2/f + f*h1^2)/(4*r^4).
```

Q is the quadratic coefficient, NOT the Hessian (H_ij=partial_i partial_j Q).
The reference Hessian uses independent coordinates (h0,h1,p0,p1,q).
No metric tadpole is dropped. No integration by parts or boundary deletion
is needed for this local Maxwell calibration.

Check independently the Lorentzian density -sqrt(-g)*F^2/4 using real
Lorentzian g and fields, without calling the Euclidean Cholesky evaluator.
For Wick rotation t=-i*tau, h0_E=-i*h0_L, p0_E=-i*p0_L,
q_E=-i*q_L and L_L=-L_E|continued. This checks the Maxwell sector only;
it does not implement continuation of the proper-time loop response.

## Frozen batch

Six cases: r=3/2,3, eta=1/2, chi=0,+7,-7. Evaluate both signatures with
8- and 12-point Gauss-Legendre angular rules (24 tasks). All 15 upper
triangle entries of the five-dimensional Hessian are evaluated by mpmath
differentiation of the direct four-dimensional inverse-metric density,
then integrated with 2*pi*d(cos(theta)). Divide the coordinate density by
sin(theta) before using that measure. Work at 50 decimal digits.

Require normalized error abs(actual-reference)/max(1,abs(reference)) <1e-35
for every entry and quadrature comparison. Zeros are calibration nulls,
not candidate signals. Repeat the batch exactly; science fields must match
after removing creation time and worker timing/pid fields.

Before the batch, tests must cover harmonic normalization/eigenvalue,
off-equator RN reduction, direct coordinate derivatives of all nonzero
primitive components, gauge invariance, Bianchi identity, zero-magnetic
decoupling, charge-sign behavior, Euclidean positivity rejection and both
Maxwell signatures. An off-equator physical primitive must also pass the
existing curvature-kernel weak-field invariant limit. This last test is not
a sphere-integrated curvature quadratic action.

## Resources and stopping

At most 24 workers, one native thread each, wall limit 600 seconds, retained
batch output <2 MB, free space after reserve >=100 GiB. No downloads,
installs, external author code, observations, deletion or paid work.
Every failure is retained. Do not alter previously frozen jet/action code.
Any failed tolerance blocks acceptance and requires a documented repair.

## Explicit nonclaims

Successful status is PHYSICAL_MODE_MAXWELL_CALIBRATION_CHECKED. Full
Einstein-Hilbert reduction, diffeomorphism constraints, background correction,
complete NLED or curvature quadratic action, proper-time integration,
scattering correction and independent novelty remain unestablished.
Neither this known Maxwell reduction nor the implementation is a discovery
of new physics. The broad research objective is not completed by this batch.
