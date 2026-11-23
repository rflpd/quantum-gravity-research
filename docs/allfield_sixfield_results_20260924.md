# Six-field Euclidean input and complete gauge jets

Date: 2026-09-24. Previous batch: progress, one spherical electric Hessian
entry checked. Contract: `allfield_sixfield_contract_20260924.md`.
This batch completes the real Euclidean input representation for the six
existing fields; it does not calculate their complete corrected equations.

## Restricted signature construction

`scripts/allfield_sixfield.py:euclidean_primitive` reuses the frozen restored
six-field builder and changes only g00 and its first/second background
derivatives. That is legitimate for this particular ansatz because none of
h0,h1,p0,p1,G,s perturbs g00. Off-diagonal h0, h1, angular G and angular
potential s are retained. Positive definiteness is checked explicitly.

These are REAL EUCLIDEAN amplitudes. The helper is not a general signature
conversion, Wick rotation of real Lorentzian waves, or specification of an
electric proper-time contour. Complex amplitude phases, Fourier continuation
and horizon conditions remain separate requirements. No frozen helper changed.

## Complete electromagnetic gauge transformation

Let Lambda=lambda(t,r)*Y(theta). In the existing sign convention,

    delta p0=-partial_t lambda,
    delta p1=-partial_r lambda,
    delta s=lambda,
    delta h0=delta h1=delta G=0.

Since A0=-p0*Y, Ar=-p1*Y and Atheta=s*Y', these give delta A=dLambda.
Supply every time/radial derivative of lambda through total order four to
construct the potential jets through third derivative. Commutativity of the
coordinate derivatives makes delta F=0 identically, including its coordinate
derivatives needed by D and H. With metric fixed, delta D=delta H=0 follows.
This remains true for a nonzero angular metric perturbation G.

Thus the retained action, expressed in F,D,H,R and g, is pointwise U(1)
invariant for these complete jets, including off-shell fields. This argument
is different from a gravitational Ward identity for a bare loop Hessian on
an uncorrected background; we have not supplied that latter identity.

## Bounded kernel checks

Two small six-field fixtures from the existing profile families, r2,theta1,
eta.5,mu1000,chi_h1,e.3. Gauge perturbations and gauge transformations are
converted with the same e/mu^2 factor as the background. Each fixture has
nonzero metric and electromagnetic perturbations, including G and s; they
are off-shell local inputs, not solutions of corrected field equations.

At55digits,t_proper=.7,u12, compare the full retained curvature/gradient
kernel before/after a complete gauge shift and after deliberately dropping
the angular-potential part of that shift:

| Check | Family0 | Family1 |
| --- | --- | --- |
| Relative F change | 7.97e-58 | 2.87e-57 |
| Relative D change | 6.10e-57 | 6.10e-57 |
| Relative H change | 4.17e-57 | 4.72e-56 |
| R change | 0 | 0 |
| Relative full-kernel change | 1.09e-52 | 3.73e-53 |
| Kernel change when s omitted | 1.08201 | 2.65643 |
| D change when s omitted | 0.470661 | 0.627521 |

All frozen thresholds pass. Tensor errors normalize by their own reference
norms (floor1e-40), not by1. These figures characterize arithmetic consistency,
not physical measurement precision. The incomplete-gauge control reproduces
the problem exposed by the previous electric-slot pilot and shows why its
equal-slot field cancellation was insufficient.

## Independent tests and provenance

The gauge-potential changes in all16 a1,64 a2 and256 a3 entries are compared
against independent coordinate differentiation of the explicit polynomial
lambda times the elementary harmonic formula, not the production separated-
derivative helper. All336 entries pass at absolute tolerance1e-40.
Other tests check exact four-field reduction when G=s=0, rejection of missing
gauge derivatives and non-positive-definite metrics, source hashes, tensor
reconstruction, recorded decisions and stored kernel-value controls.

The kernel values were stored at50digits, while errors were evaluated at55.
Offline kernel-control reconstruction therefore uses1e-45 absolute tolerance
on the relative-error comparison; it does not claim bit-exact replay of
sub-storage-rounding residuals or independently recompute the kernel.

Two worker processes finished in15.840seconds. Receipt
`data/derived/allfield-sixfield-v1/checks.json` has6,196bytes. Four new tests
passed, and the combined12-test invocation with the preceding electric pilot
and mode inventory passed in0.817seconds. No full repository suite was run.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_sixfield tests.test_allfield_electric_pilot tests.test_allfield_mode_inventory -v

## Next physical work

Use this complete U(1) jet map to identify redundant electromagnetic
directions before forming the coupled metric/electromagnetic Hessian. Derive
and verify that reduction rather than imposing a pointwise field cancellation
or dropping s prematurely. Then evaluate the retained coupled entries with
the same unit conventions and independent controls. No further arbitrary
gauge-fixture grid is proposed.

Full angular/proper-time projection, induced background, gravitational
constraints, order reduction, continuation, physical flux, EFT remainder and
observable novelty are still missing. Production remains NO-GO. No new
physics, downloads, installations, deletion or running jobs. The full
research objective remains active and unachieved.
