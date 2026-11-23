# Exact local electromagnetic gauge quotient

Date: 2026-09-24. Previous batch: progress, complete six-field Euclidean
gauge inputs. Contract: `allfield_gauge_quotient_contract_20260924.md`.
No physical degrees of freedom or gravitational constraints are counted here.

## Reduction without dropping the action

The stored profiles have52 slots. Four third-order G slots do not enter the
local primitive. The30 electromagnetic slots have15 U(1) gauge directions.
An exact representative is obtained by choosing a gauge scalar with

    lambda_(nt,nr)=-s_(nt,nr), nt+nr<=3,
    lambda_(nt+1,nr)=p0_(nt,nr), nt+nr=3,
    lambda_(0,4)=p1_(0,3).

These sets do not overlap: the last two only set fourth-order derivatives.
Under p0->p0-lambda_t,p1->p1-lambda_r,s->s+lambda, the representative has
s=0, all third-order p0 slots zero, and p1_(0,3)=0. Its surviving gauge
coordinates are

* p0+s_t through total derivative order2: six coordinates;
* p1+s_r through total derivative order2: six coordinates;
* p1_(nt,nr)-p0_(nt-1,nr+1), nt+nr=3,nt>=1: three coordinates.

Retain18 metric slots (h0,h1,G through order2) for33 local-action coordinates.
The three high-order electromagnetic coordinates are derivatives of a curl,
not three additional potentials. Metric gauge directions are not removed.

Let Q be the saved33x52 integer map and E its representative lift. Exact
integer tests establish Q E=I33, Q times each of15 gauge basis vectors=0,
and that x-EQx is a gauge shift plus unused G slots on all52 input basis
vectors. Thus the reduction spans the whole declared input space, not a
sampled collection of numerical profiles. Independence of the15 gauge
directions also follows explicitly: ten scalar derivatives are read from s,
and the five fourth-order derivatives from the top p0/p1 gauge slots.

## Consequence for computation

For this local density, L(x)=l(Qx). Since Q is constant,

    grad_x L = Q^T grad_y l,
    Hessian_x L = Q^T Hessian_y l Q.

This retains the original electromagnetic dependence and lets us reconstruct
the full coupled Hessian from a smaller calculation. A dense symmetric
48-active-slot Hessian has1176 entries; the33-coordinate version has561.
These are bookkeeping counts, not a measured factor-of-two runtime speedup;
additional structural zeros or unequal derivative costs can change the gain.

An independent exact quadratic polynomial with mixed metric/electromagnetic
coordinates checks all1378 entries of the52-slot Hessian reconstruction
against finite differences. This tests the matrix reconstruction algorithm;
it is NOT the actual curvature-action Hessian calculation.

## Physical-input preservation

Reuse the two previous six-field fixtures; no new calibration grid. Lift
their quotient coordinates and compare F,D,H,R and the retained full kernel
at r2,theta1,eta.5,mu1000,chi_h1,e.3,t=.7,u12,55digits. Original full-kernel
values are reused from the hash-verified six-field receipt.

| Relative change | Family0 | Family1 |
| --- | --- | --- |
| F | 7.97e-59 | 7.97e-59 |
| D | 5.08e-58 | 2.03e-57 |
| H | 2.08e-57 | 2.78e-57 |
| R | 0 | 0 |
| Full kernel | 8.82e-44 | 2.87e-50 |

All changes satisfy the frozen1e-35 threshold using reference norms floored
at1e-40, not1. These are numerical arithmetic checks, not experimental
accuracy or rigorous error bounds for an uncomputed physical observable.
The original kernel was stored at50digits; replay comparisons respect that
storage precision and do not claim bit-exact recovery of smaller residuals.

Two worker processes completed in5.749seconds. Receipt
`data/derived/allfield-gauge-quotient-v1/checks.json` has29,377bytes and retains
the full Q matrix, slots, exact-audit counts, source hashes and kernel checks.
Four new tests pass; the combined invocation also runs the four six-field
tests. No full repository suite or full coupled Hessian was run.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_gauge_quotient tests.test_allfield_sixfield -v

## Important limit and next calculation

This is a FINITE LOCAL JET quotient. The33 coordinates are not independent
global fields or a constraint-reduced radial evolution system. The selected
pointwise representative need not define one global gauge with the same
conditions at every point. Before spacetime differentiation or integration
by parts, reconstruct the dependence on original fields using Q and retain
all derivative compatibility relations. Unused G third derivatives can be
needed later; they have not been deleted from the profile interface.

Next compute the actual coupled metric/electromagnetic curvature Hessian in
this smaller representation with independent checks and a frozen resource
budget. Do not substitute a larger quotient-fixture survey or call the
quadratic polynomial test a result for the physical operator. Background
shift, gravitational constraints, angular/proper-time integration, order
reduction, continuation, flux, EFT remainder and novelty remain outstanding.
Production stays NO-GO; no new physics, downloads, installs, deletion or jobs.
