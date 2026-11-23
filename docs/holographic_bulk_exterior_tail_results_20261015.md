# Exterior integrator and analytic tail bounds

## Scope

This work prepares the missing exterior TT-kernel contribution while the
cached collar integration runs. It does not complete that integration, the
exterior finite-ball integral, the metric, or the entropy reconstruction.
No existing production input or failed report was modified.

## Finite-ball integrator

`scripts/holographic_bulk_exterior_response.py` calls the tested
observer-centered exterior nodes and evaluates scalar stress for s>R.
It multiplies the lower-index kernel contraction by 16*pi*s^4*dvol.
The s^4 raises both stress indices; using the collar coordinate measure's
s factor here would be wrong. Local conformal response and collar response
are explicitly excluded. The returned absolute integral is for the sampled
finite ball, not a bound on the infinite exterior.

Twelve focused wrapper/geometry/kernel tests passed, including a direct
source-raising-factor test and annihilation of a pure metric source by the
complete kernel. No physical finite-ball production calculation has run.

## Direction-independent kernel estimate

The independent feasibility review derives the three eigenvalues of the
complete kernel on the tracefree symmetric tensor sectors after parallel
transport. `scripts/holographic_bulk_exterior_tail_kernel.py` encodes them
as rational functions of exp(-r), with the coefficient linear in r retained.
Eight tests passed: exact symbolic agreement with the implemented complete
kernel, high-precision numerical comparisons and bound sanity checks.

This controls all directions, unlike a coordinate-axis asymptote. Beyond
the observer/collar crossing, the exterior angular aperture supplies an
integrated squared-kernel bound proportional to exp(-3D) times a quadratic
polynomial in D. This is a kernel bound, not alone a metric error bound.

## Source Sobolev bound and interval report

The independent source-bound review checks uniform capped-Gaussian H^0
through H^3 bounds. Original source weights multiply individual stresses;
they are not normalized to one. Radial mass enters stress quadratically.
The continuous radial mass is bounded by 1/Q, where Q is the recorded
quadrature normalization, rather than assumed to be exactly one.

`scripts/holographic_bulk_exterior_source_bound.py` evaluates the positive
majorant arithmetic with a separate 50-digit interval context. Parameters
ell, GAP, R and Q are treated as their explicitly recorded binary values.
Endpoint rationals are serialized exactly; decimal displays are not the
authoritative enclosures. A second 30-digit calculation is tested for
overlapping enclosures. No full formal verification of the arithmetic
library is asserted.

The continuous source mass is tightened beyond the review's crude bound
by analytic angular integration. Put rho=exp(-v-1/2). The angular mean of
omega^3 is

    A(rho) = 8*rho^3*(1+4*rho^2+rho^4)/(1-rho^2)^5.

The identity follows by differentiating the angular integral of
(a+b*cos(phi))^-1 twice with respect to a and then setting
a=1+rho^2, b=2*rho. The two-cap mass is

    W = 2*integral_0^2 exp(-v-1/v-1/(2-v))*A(exp(-v-1/2)) dv.

A is increasing in rho. On [lo,hi], bound the exponential factors
separately using their monotonicity, and use rho(lo) for the upper angular
factor, rho(hi) for the lower. Endpoint lower bounds are zero. Summed
interval rectangles enclose the original measure without a quadrature-error
assumption or a fitted parameter. Tests verify the angular identity and
nested mass enclosures. This tightening is a parent derivation, not covered
by the earlier independent source-review note.

Report:
`data/derived/holographic-bulk-exterior-source-bound-v1/report.json`

SHA256:
`b8b09c26b7903c59566e8942b5177b116f8297809deeaa3ee53ca805cadd05b5`

Nine recorded input hashes verified after generation. The grouped pre-mass-
tightening suite had 24 passing tests; the updated source-bound file has
five passing tests. This does not claim the historical full suite passes.

The source64 mass is about 0.06356570838083163. The 512-panel continuous
mass enclosure is [0.0618485, 0.0653358] with endpoints rounded outward here.
At observer z=1, D=32, the covariant Frobenius response-tail majorant for
h/G has upper endpoint below 4.06e-10 (source64) or 4.18e-10 (continuous
mass). These are UPPER bounds on the omitted ideal-source exterior tail,
not measured response amplitudes or lower bounds on an error. D=32 is a
very large geodesic radius; practical integration to that radius has not
been established. At D=24 the continuous upper bound is still 5.17e-5.

Finite-ball integration error, finite Gaussian/cap/radial quadrature error,
and source-center discretization error remain separate. In particular,
an atomic Gaussian quadrature does not inherit the continuous Gaussian's
Sobolev norms. The current bound cannot silently certify that approximation.

## Completed radial improvement

The separate radial-cutoff derivation and implementation have been reviewed
and six focused tests pass. Cubic vanishing of the cutoff at R makes the
moments integral w(r)/(R-r)^k finite for k<=3. Poisson kernel norm estimates
then replace the very large Gaussian H^3 constants, without changing the
source or inferring a remainder from a target answer.

Report:
`data/derived/holographic-bulk-exterior-radial-tail-bound-v1/report.json`

SHA256:
`3b01db36a3a8fa5ff2e36303e80a93da7caa5168b33e2bd4959512fb092a876a`

Ten input hashes verified. The source64 L2 majorant is now about 699.732,
versus 200133209.257 in the earlier Sobolev estimate. The continuous-source
majorant has upper endpoint below 719.216. These are conservative bounds,
not measurements of the actual source norm.

For the continuous target at D=24, covariant response-tail majorants are
below 2.522e-10 at z=.8 and 1.805e-10 at z=1, per unit |G_N|. At D=20
the corresponding bounds are below 8.568e-8 and 6.131e-8. Only the omitted
ideal-source exterior tail is controlled; the finite-ball and approximation
errors listed above are still missing. Both reports and their inputs are
now frozen.

## Direction-aware source tail

The separate spatial-tail review validates a cylinder contained in the
observer-centered ball. Its complement is covered by a deep radial region
and a lateral slab. The latter is bounded with Poisson tails and the exact
Gaussian mass outside a moving near/far split. Derivatives are split AFTER
differentiating the full convolution; differentiating the moving split
fields themselves would introduce omitted surface terms and is not used.

`scripts/holographic_bulk_exterior_spatial_tail_bound.py` evaluates this
bound with interval arithmetic. It checks cylinder inclusion at both
endpoints, source separation, and exact-rational bounds on all stored
source64 centers. The positive far Gaussian is bounded by exp(-1000), not
silently rounded to zero. This substitute is explicitly checked to exceed
the true Gaussian factor on the recorded domain. Four focused tests pass,
including exact planar-tail integrals, interval geometry, positive far
terms, precision overlap and original-source mass scaling.

Report:
`data/derived/holographic-bulk-exterior-spatial-tail-bound-v1/report.json`

SHA256:
`2978d078bf9da370eef5d0cada1833214c0ab5d72842e2839fcd9467ba73224b`

Nine input hashes verified. For the continuous source measure, upper
covariant Frobenius tail bounds per unit |G_N|, rounded outward here, are:

| D | observer (.8,.3,.4) | observer (1,0,0) |
|---|---:|---:|
| 10 | 4.525e-7 | 2.340e-7 |
| 12 | 1.436e-9 | 7.417e-10 |
| 14 | 4.410e-12 | 2.276e-12 |

These replace neither finite-ball/source quadrature error nor the missing
collar spatial tail. They establish a practical candidate exterior cutoff,
not a computed exterior amplitude. Independent reviewers are closed.

Final grouped verification: 35 tests passed in 93.32 seconds under load.
The command used one numerical-library thread:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_exterior_response.py tests/test_holographic_bulk_exterior_geodesic.py tests/test_holographic_bulk_response_fast.py tests/test_holographic_bulk_exterior_tail_kernel.py tests/test_holographic_bulk_exterior_source_bound.py tests/test_holographic_bulk_exterior_radial_tail_bound.py tests/test_holographic_bulk_exterior_spatial_tail_bound.py
```

This is focused verification, not a claim about the historical full suite.

## Remaining practical issues

The actual exterior finite-ball integration remains uncomputed. Radius 12
is a defensible candidate at these two observation points given the tail
bound, with finite-ball and source discretizations tested separately. It
does not automatically extend to other observers or an integrated entropy
observable. The collar, Gaussian and source-center approximations must
not be silently identified with the ideal continuous source in the bound.

The current collar run also repeats source-independent Green-function
coefficients for each source partition. For a future run, exact geometry/
coefficient snapshots may avoid repeated high-precision kernel evaluation.
Any such cache needs independent identity, parameter/hash and contraction
tests. Do not edit the live run or claim a measured acceleration yet.
