# Angular reduction of the local quadratic action

Date: 2026-09-24. Previous batch: progress, full local curvature Hessian.
Contract: `allfield_angular_reduction_contract_20260924.md`. All frozen
directional checks pass. This establishes a bounded angular-integration
route for the intended quadratic kernel; it is not a full matrix projection
or a physical black-hole observable.

## Why finite angular support is expected

The background metric and magnetic field strength are rotationally invariant.
The monopole potential's gauge patch does not affect the F-dependent action.
Each selected perturbation is an ell=2,m=0 scalar, vector or tensor harmonic;
covariant angular derivatives are rotation-equivariant maps. The quadratic
scalar therefore couples two copies of the ell=2 representation. Their
angular momentum sum permits L<=4, and m1=m2=0 excludes odd L through the
Clebsch-Gordan coefficient. The relevant selection rule is given in
[NIST DLMF34.3.5](https://dlmf.nist.gov/34.3.E5), with the harmonic-product
relations in [DLMF34.3(vii)](https://dlmf.nist.gov/34.3.vii).

Applied to this covariant Hessian, the resulting scalar angular dependence
is a combination of P0,P2,P4. This is an inference from rotational covariance
and the specified harmonic content, not an assertion that a coordinate
component or finite-amplitude nonlinear action is a quartic polynomial.
The argument requires the implementation to represent that covariant action;
the numerical tests below check three dense contractions, not every entry.

Let K''(theta) denote the coordinate-density second variation. The background
coordinate measure includes sin(theta), so set

    x=cos(theta), F(x)=K''(theta)/sin(theta),
    F(x)=a0+a2*x^2+a4*x^4.

Radial metric/volume factors remain inside F. The integrated density is

    integral dphi dtheta K'' = 2*pi*integral[-1,1] F(x) dx
                            = 4*pi*(a0+a2/3+a4/5).

Three-point Gauss-Legendre integration is exact for this polynomial space.
Evenness permits combining its two nonzero nodes:

    angular integral = 2*pi*[(8/9)*F(0)+(10/9)*F(sqrt(3/5))].

This needs TWO distinct polar evaluations per entry, not a large angular
grid. Exact Fraction tests verify the quadrature moments through degree5
and explicitly show failure at degree6. Do not apply the rule to other
multipoles, finite nonlinear perturbations or a nonspherical background
without a new degree argument. Numerical evaluation errors remain separate.

## Held-out validation and actual angular integrals

Reuse the three original52-slot probes and all prior physical conventions:
r2,eta.5,mu1000,chi_h1,e.3,t_proper=.7,u12,60digits. Fit ONLY at x=0,1/2,4/5.
Hold out +/-1/3,+/-2/3, the theta1 anchor and all nonzero Gauss3/Gauss5 nodes.
There are14 distinct angles per probe;42 independent tasks, not a full matrix
at42 angles. No proper-time integration or physical data analysis occurred.

| Probe | Angular integral at t=.7 | Relative held-out error | Relative Gauss3/Gauss5 change |
| --- | --- | --- | --- |
| 0 | -4.97240824325665771e-7 | 1.96e-55 | 4.12e-56 |
| 1 | -8.82185847939934406e-7 | 1.75e-55 | 1.14e-55 |
| 2 | -5.65520001245052435e-7 | 5.77e-56 | 8.44e-56 |

Polynomial integrals also agree with Gauss5 below7e-56 relative. The theta1
anchor agrees with the previously stored full-Hessian contractions below
2.3e-55. These near-storage-precision differences characterize implementation
consistency, not experimentally meaningful accuracy or a complete numerical
error budget. The coefficient values remain in normalized mode coordinates
without the physical loop prefactor or other operator contributions.

Omitting the division bysin(theta) changes the angular integrals by25.9%,
31.1%,26.4%, respectively. This is an intentional integration-measure error,
not a physical effect. Corrupting a held-out node fails the check without
changing the fitted coefficients; no validation data were used in the fit.

## Provenance and next calculation

32 workers completed in63.913seconds. Receipt/checkpoint under
`data/derived/allfield-angular-reduction-v1/` total32,526bytes. Every node,
design, source hash and decision replays exactly. Three new tests and the
four previous Hessian tests pass: seven methods in0.130seconds. No full
repository suite was run. Frozen inputs were unchanged.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_angular_reduction tests.test_allfield_coupled_hessian -v

Next compute the full angularly integrated33-coordinate curvature Hessian
using the symmetric rule, retaining all561 entries at each distinct node
rather than assuming the previous point's zeros hold globally. Reuse these
three integrated probes as independent contraction checks. The mathematical
angular-support argument applies to the intended whole quadratic kernel;
the implementation checks here remain directional, not independent proof
of all561 angular functions. Preserve that distinction in the next report.

Proper-time integration, radial dependence, derivative-free sector, induced
background, gravitational constraints, continuation, order reduction,
physical normalization/flux, EFT remainder and novelty remain open.
Production stays NO-GO. No new raw source downloads, installations, deletion,
ongoing jobs or discovery. The overall research objective remains active.
