# Initial Constraint Kernel and Prepared Boundary Data

October4,2026. Progress on the unchanged bulk-reconstruction goal:
the required initial scalar constraint block now has a specified inverse
and domain, and its actual prepared-leg RT boundary completion has been
evaluated. This is not the full tensor kernel, a completed paper diagram,
novelty certification or new physics. The goal remains ACTIVE.

## Analytic Result and Domain

The [independent internal review](holographic_bulk_kernel_constraint_review_20261004.md)
derives, for s_ij=-u gamma_ij on the initial hyperbolic plane,

```text
L u=16piG tau_nn, L=Delta_H2-2,
K(X,Y)=Q1(cosh d)/(2pi), L K=-delta_H2,
u=-16piG integral K tau_nn dSigma.
```

The logarithmic pole fixes the sign and coefficient; the normalizable
Friedrichs domain fixes the otherwise unspecified homogeneous freedom.
The actual all-spin probe has tau_nn=kappa Lq/(16pi), kappa=3/sqrt2,
so this block gives u/G=kappa q. This supplies a reduced equal-time
density-to-spatial-metric operator, not a free graviton covariance.
Its spacetime-volume response convention includes delta(t-t')/N(Y).
Momentum, dressing and the general two-leg covariant map still require work.

The Dirichlet wedge kernel is K_D(X,Y)=K(X,Y)-K(X,IY), with I reflection
across x=0. For this causal probe q and its jets vanish in an open
neighborhood of RT and throughout the left side. Consequently the image
convolution vanishes and the full and wedge reconstructions agree.
This does NOT follow from right-sided stress support alone: a nonzero
positive compact right-sided stress gives a strictly nonzero image term.
The review supplies this counterexample and finite-boundary orientations.

The scalar Green identity keeps B=int(K partial_n q-q partial_n K).
For our finite rectangle only its bottom survives. One integration by
parts gives the equivalent weak inverse
q=int(grad_E K.grad_E q+2Kq/z^2)+int_bottom q K_z.
These are analytic identities for the smooth source, not assertions that
the following finite quadrature approximations have converged.

## Failed Volume Tests

Both original reports and their full replays are retained with failed
gates, not overwritten or relabelled as passes:

| Report | Status at its frozen thresholds |
| --- | --- |
| [Strong source inverse](../data/derived/holographic-bulk-kernel-constraint-v1/report.json) |3/7gates: kernel equation, delta and tail pass; all actual inverse/refinement gates fail |
| [Weak source inverse](../data/derived/holographic-bulk-kernel-constraint-weak-v1/report.json) |0/4gates: conditioning improves but the full field and refinements remain unqualified |

At the final192/source384/epsilon.015 weak configuration, the full
relative errors are3.9523e-5 and1.6355e-5, versus required1e-6. Reflected
zero errors are2.1363e-6 and4.7305e-7, versus required1e-7. Source-only
refinement passes, but spatial and cutoff comparisons do not. No physical
anomaly is inferred. Do not spend the next batch merely enlarging these
grids. A future numerical inverse test needs event-aware/adaptive spatial
integration if the physical kernel comparison actually requires it.

## Actual Prepared-Leg Boundary

Unlike the causal probe, the actual Euclidean preparation has nonzero
RT data. Its correct frame has BALL=tan(pi/8),
alpha=(1+BALL^2)/(2BALL) and global embedding coordinate alpha coshY
on RT. Substituting coshY alone silently changes the preparation.
The [prepared boundary report](../data/derived/holographic-bulk-kernel-edge-v1/report.json)
checks that profile against the independently implemented plane source;
relative differences are at most2.944e-13.

For Z=cosh d(X,(expY,0)), the Poisson kernel is
P_D=-x_X Q1'(Z)/(pi z_X)>0, with RT measure dY. Its independent
normalization is int P_D dY=1-h atan(1/h), h=x_X/z_X.
The actual boundary completion E_F=int P_D F_RT dY is:

| Original fold(rho,Y) | E_F | E_F/full prepared scalar |
| --- | --- | --- |
| (1.8,.4) |1.001031204009668e-4 |1.09244 |
| (1.95,.5) |7.905923875400936e-5 |1.20098 |
| (2.1,.6) |6.300724049593949e-5 |1.32564 |

The corresponding metric constraint scalar is u_edge/G=-3E_F/sqrt2,
including the Euclidean preparation sign. Ratios greater than one are
allowed: the separate volume part can have the opposite sign. We have
NOT independently computed that volume part by reporting F-E_F.
These ratios are not entropy fractions.

Five gates and the full replay pass. Separate source, quadrature and
Y-range refinements are respectively at most2.152e-13,9.402e-13 and
1.111e-15. Range variation is not an outward-rounded tail certificate.
Using the wrong alpha=1 frame changes this completion by68.4to72.2%.
Zero RT data for the probe therefore cannot be imposed on both legs.
Nor is this scalar Poisson completion automatically an additional QES
entropy term or either previously computed gravitational surface charge.

## Verification and Next Decision

All10new focused tests pass. The final399-test run took143.775s and has
398passes plus the one frozen coarse Ward64-point failure from the prior
batch. No new regression failure appeared. Both failed volume
reports replay completely and retain exit1. The prepared-edge replay
passes and exits0. No frozen prior report or source file was modified.
The completed internal review was read and its agent closed.22unique
provenance inputs and the new document links were verified. All parent
compute sessions are terminal; the full goal remains ACTIVE.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_kernel_constraint.py --verify --workers 10
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_kernel_constraint_weak.py --verify --workers 10
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_kernel_edge.py --verify
```

Next: [match the two-leg constraint block](holographic_bulk_two_leg_constraint_next_20261004.md)
to the specific TT causal kernel and finite original cap/fold identity.
The homogeneous-only cut is still excluded conditionally, but this
reduced scalar construction does not identify the paper's omitted or
implicit sector. The full state map, selected surface, matter completion,
counterterms and unfitted sum remain required.

SHA-256:

```text
strong 5fce9120a2a8a2ffa1285ae3bfd74cd81069a74ff230a97c56ad8b3ed486e324
weak 0856ef9df396b898502fd2415b583644b860485db826d7672b88989f2e5035ed
prepared edge 6d633753795347172d080c69a9fa941a8947265b67f6b75665499f13166f1d4b
review 380cb55e13e4ce4e731e888e5c67c4622065f72e068afed029ad6c0332279fc4
```
