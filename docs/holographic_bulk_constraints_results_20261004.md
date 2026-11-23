# Prepared Matter Response and the Global Graviton Sector

October 4, 2026. This batch distinguishes the actual prepared state's
matter-sourced geometry from a global free one-graviton amplitude. It
advances the physical-domain audit; it does not complete the selected
entropy diagram or establish new physics. The full reconstruction goal
remains active under the approved discovery and validation strategy.

## Decision

Two statements are compatible and now separately supported:

1. The full-circle source tangent has angular momentum zero. Its projection
   onto the regular global-vacuum single-boundary-graviton space vanishes.
   This is a symmetry result under the domain assumptions in the
   [internal review](holographic_bulk_graviton_sector_review_20261004.md),
   not a numerical discovery or external peer review.
2. The same source has a nonzero local matter-stress tangent and a nonzero
   constrained metric response. The actual-source calculation satisfies
   every linearized Einstein component, regular-center and fixed-boundary-
   clock conditions, and two independently integrated radial constraints.

Therefore a nonzero metric preparation leg cannot simply be labelled a
global free one-graviton amplitude. This excludes that interpretation, not
the physical paper, its off-shell exchange, all gravitational effects, or
its physical surface term. It also does not identify our previous compact
functional zero with the physical selected diagram.

The classification is a standard symmetry/constraint application and a
reproducible implementation in our actual state. Originality is unestablished.

## State and Equations

The [prospective protocol](holographic_bulk_constraints_protocol_20261004.md)
fixes the unchanged smooth source, its normalization and thresholds. The
ket is angularly uniform, with j(s)=exp(-s-1/s-1/(2-s)), 0<s<2, and a
preparation gap of 1/2. The metric uses both ket and reflected bra.
The dimension-three auxiliary function f is the previous F_J, not an
additional fundamental scalar. With A=1+r^2 and kappa=-3/sqrt(2),

```text
(Box-3) f = 0,
H_ab[f] = nabla_a nabla_b f - g_ab f,
h_TT/G = kappa H[f],
T1_ab = kappa H_ab[f]/(16 pi),
E[h/G] = 8 pi T1 = kappa H[f]/2.
```

These are derivatives with respect to preparation strength in the frozen
leading source scheme, not a completed order-G renormalized state map.
Coordinates below are global Lorentzian (t,r,phi); the code stores tensors
as (phi,t,r) for compatibility with the existing Ricci-jet helper.

Define I=integral_r^infinity s f(t,s)/(1+s^2)^2 ds. A boundary-trivial
coordinate change with

```text
v^r = kappa (r f-A f_r)/2,
v^t = kappa f_t/(2A)-kappa I_t/2
```

takes the TT representative to diagonal areal gauge:

```text
h_rr/G = kappa (r f_r/A-r^2 f/A^2),
h_tt/G = kappa (f+A I_tt),   h_tr=h_phiphi=0.
```

For the perturbed metric -(A+G a)exp(2G b)dt^2+dr^2/(A+G a)+r^2dphi^2,
the functions are a=kappa(r^2 f-rA f_r) and
b=-kappa(f-r f_r+I_tt)/2. Independently integrating

```text
a_r = -kappa r H_tt/A,       a(t,0)=0,
b_r = kappa r (f_rr+f_tt/A^2)/2,  b(t,infinity)=0
```

reproduces both functions. The mixed time constraint is checked as well.
The direct metric-jet Einstein operator checks the angular equation in
addition to the radial/time equations, without imposing TT gauge on the
areal representative.

## Numerical Evidence

Twelve points: t=0,.17,.3 and r=.2,.8,2,5. Source and compactified lapse
quadratures are independently refined from 64 to 96 nodes. The radial
constraint integrals use a separate compactification. The following are
maximum normalized residuals or refinement changes across those points,
not certified global error bounds.

| Check | Maximum |
| --- | --- |
| Full Einstein tensor against the prepared source | 8.23e-16 |
| Scalar equation | 1.79e-15 |
| TT to areal gauge transformation | 6.19e-15 |
| Direct angular source integration | 2.35e-15 |
| Local mass and time constraints | 1.06e-15 |
| Independently integrated mass | 4.18e-15 |
| Independently integrated lapse | 2.41e-14 |
| Source quadrature refinement | 2.01e-12 |
| Lapse quadrature refinement | 5.58e-15 |
| Independent radial quadrature refinement | 4.90e-15 |
| Complex-step operator variation | 7.67e-16 |
| Centered real metric perturbation control | 6.59e-10 |

All seven protocol gates pass, followed by a full fresh report replay.
Setting the metric response to zero gives normalized error exactly one
at every test point. A separate unit-test control that omits the temporal
metric component also fails, so the check is sensitive to missing lapse
data. Eight focused tests pass. The fresh bulk regression suite passes
313 tests in 109.381 seconds, including those eight (not additive).

For example, at (t,r)=(.17,.8), in the stated dimensionless conventions,
h_tt/G=0.0056357097782731595 and h_rr/G=0.0016244278791514733.
These are gauge-dependent component values, not observables or entropy
coefficients. The nonzero Einstein source demonstrates that the complete
response is not merely a pure coordinate perturbation of vacuum AdS.

## Boundary Mass and Regularity

In the source-free Lorentzian collar the actual integral gives the
differentiable expansion f=U(t)r^-3+O(r^-5). Consequently,

```text
a = 4 kappa U/r+O(r^-3),       b = -2 kappa U/r^3+O(r^-5),
v^r = 2 kappa U/r^2+O(r^-4),   v^t = 2 kappa U_t/(5r^5)+O(r^-7).
```

Thus there is no constant first-order boundary mass term. Near the center
f is even and regular, a=O(r^2) and v^r=O(r). These analytic statements
justify the boundary conditions; finite-radius samples are only controls.
The report retains r=8,16,32,64 and center samples 1e-4,2e-4.
At t=.3, U is nearly zero and subleading terms even change the sign of a
on the sampled range. Do not fit a leading falloff blindly there.

Zero first derivative of total energy does not imply zero positive
quadratic energy or zero entropy. A constant homogeneous vacuum mass
perturbation would change the center's conical holonomy; a homogeneous
lapse shift would change the fixed boundary clock. Neither adds a regular
global-vacuum zero-angular-momentum graviton on this fixed domain.

The coordinate change can be nonzero at the finite entangling surface.
Boundary-trivial at infinity is not permission to discard its surface
charge. No Euclidean source-contact renormalization is inferred from the
source-free collar.

## Literature and Independent Challenge

The internal review derives the rotation selection rule directly and
supplies an explicit counterexample to extending it to all vacuum
descendants: opposite-chirality graviton pairs can have zero total angular
momentum. Orthogonality to the entire vacuum module requires a genuine
nonidentity Virasoro-primary operator; our order-G operator map is not
established. The review also distinguishes a global cut from a separate
wedge thermal or edge construction. It checked the areal-gauge algebra,
but did not rerun this numerical report. It has been read and the agent
closed; this is internal AI checking, not expert validation.

Two additional primary texts were archived with PDF/text hash receipts.
[Giombi, Maloney and Yin, equation 1.7](https://arxiv.org/abs/0804.1773v1)
gives the perturbative vacuum character beginning at n=2, while
[Garbarz and Leston](https://arxiv.org/abs/1403.3367v2) distinguish the
Virasoro orbits and their global domains. These support the known sector
assumptions, not novelty of our computation. The latter paper's historical
comments on quantization are not a survey of the state of research in 2026.

## Reproduction and Limits

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_graviton_sources.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_constraints.py --workers 12 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_constraints.py -v
```

The report is exclusive-create; --verify recomputes without overwriting it.
Twelve independent cases use twelve workers with BLAS capped at one thread.
All 15 recorded local-input hashes and the two primary-source receipts
were verified. No old scripts, reports or reviews were changed.

```text
data/derived/holographic-bulk-constraints-v1/report.json
d8dfae6a134c3a82bd23ccf93d8f13b4ff0f99274ed3427d7133e1d7a6c13136
docs/holographic_bulk_graviton_sector_review_20261004.md
615eb8d032832b00f619c50daa38a6955db53327d7b860b82f88e555c8f45dd4
```

No new failures occurred in this batch's seven gates. Previously retained
gauge-bridge and compact-integration failures are unchanged. The physical
operator cut, original-contour gauge-current exhaustion, physical surface
term, complete same-order ledger, state matching and full unfitted entropy
sum remain incomplete. The next discriminant is in the
[constraint-aware field plan](holographic_bulk_constraints_next_20261004.md).
