# Geometry Bridge: First Law To Dynamics

Date: 2026-09-15. Status: **STEP 4 BOUNDED AUDIT COMPLETE**.
Evidence class: known mathematical identities, source audit and synthetic
controls. Steps 5-10 remain open. The general all-balls theorem is reviewed
from primary sources, not independently proven by our finite calculation.

## The Concrete Result

We constructed a metric perturbation whose assigned entropy variation matches
the modular-energy variation at one interval size, while its vacuum Einstein
equation residual is nonzero. Two other interval sizes reject that match.
The ordinary Einstein mass perturbation passes all tested sizes. This is a
deliberately designed counterexample to a one-interval inference, not a new
physical solution, a blind discovery or an observed violation of GR.

The quantum first law also passes in a three-level system containing no gravity.
Together, these controls show why a quantum identity or an isolated geometric
match is insufficient. The physical dictionary and enough independent
constraints are essential. See the
[source/assumption ledger](geometry_bridge_first_law_sources_20260915.md).

## Gravity And Curvature

The user's question was whether gravity is bending spacetime. In GR, geometry
is the description of gravity, not a separate force bending a fixed stage.
Matter and energy are related to geometry, and free-fall follows spacetime
geodesics. [Einstein Online](https://www.einstein-online.info/en/category/elementary/general-relativity-elementary/).

Our calculation distinguishes curvature from an equation residual. Empty AdS3
already has scalar curvature -6/L^2; satisfying its vacuum Einstein equations
does not make that curvature vanish. Nor is an extra embedding dimension
required to define its intrinsic curvature. We are checking which perturbations
obey a specified curvature law, not whether a geometry is curved at all.

## The Quantum Identity

For a full-rank reference state rho0, set K0 = -log(rho0). For a Hermitian,
traceless variation drho and small eta:

```text
rho(eta) = rho0 + eta drho
dS/deta|0 = -Tr(drho log rho0) = Tr(drho K0).
```

The trace normalization removes the derivative of the linear term. This
trace-level identity does not require drho to commute with rho0. K0 stays
fixed; it is not an arbitrary physical Hamiltonian. For a finite change:

```text
Delta<K0> - Delta S = D(rho || rho0) >= 0,
```

not generally zero. [Lashkari et al., section 2](https://arxiv.org/pdf/1308.3716v2).

Local checks use rho0 = diag(0.5, 0.3, 0.2), two noncommuting Hermitian
variations and four decreasing steps. Eigenvalue entropy, a matrix-log relative
entropy and central finite differences are evaluated separately. Both relative
entropy gaps are positive and scale quadratically near the reference. At the
smallest step, the population/coherence derivative error is about 1.04e-8;
halving the step reduces that central-difference error by about four. These
are numerical checks on finite states, not simulations of quantum spacetime.

## From The Identity To Gravitational Constraints

The source argument specializes to vacuum boundary balls, for which

```text
K_B = 2 pi integral_B [(R^2 - |x-x0|^2)/(2R)] T_tt d^(d-1)x + constant.
```

Given holographic entropy and stress prescriptions, both sides become bulk
surface integrals. In covariant notation the construction uses

```text
chi = delta Q_xi - xi . Theta
integral_B chi = delta<K_B>; integral_surface chi = delta S_B
d chi = -2 xi^a delta E^g_ab epsilon^b.
```

Stokes' theorem turns the first-law equality into a vanishing weighted volume
integral. Varying all balls, then frames, constrains boundary-direction tensor
components; Ward identities and radial constraints supply the remaining ones.
The background, entropy functional, boundary behavior and regularity are
essential inputs. These are linearized equations, not a unique microscopic
theory. [Faulkner et al., equations 4.14-4.23 and 5.22](https://arxiv.org/pdf/1312.7856v2).

We do not implement that general inversion, boosted surfaces, the complete
Iyer-Wald construction or nonlinear gravity. The executable reduction below
checks a transparent finite family. It must not be presented as a numerical
proof of the full theorem. The source's E^g_ab is an action variation; it is
not numerically identical to our trace-reversed residual Q_ab below.

## Restricted Geometric Derivation

Coordinates are (t, x, z). Set

```text
ds^2 = L^2/z^2 [-f(z) dt^2 + dx^2 + dz^2/f(z)]
f(z) = 1 + eta q(z),  q(z) = a2 z^2 + a4 z^4 + a6 z^6.
```

Here eta is dimensionless; a_p has units length^(-p). This static,
translation-invariant ansatz excludes most metrics. All variations below are
derivatives at eta = 0, with fixed boundary interval [-R, R] and the regulator
taken to zero. The finite-cutoff comparisons of the preceding milestone are
not silently reused as exact finite-cutoff first laws.

The unperturbed extremal curve is x = R cos(theta), z = R sin(theta).
Stationarity removes the path-displacement contribution to its first variation
at fixed endpoints. Since delta g_zz = -L^2 q(z)/z^2, integrating both halves gives

```text
delta D = -L integral_0^(pi/2) q(R sin theta) cos^2(theta)/sin(theta) dtheta.
```

For p > 0 the moment is `integral sin^(p-1)(theta) cos^2(theta) dtheta
= B(p/2, 3/2)/2`. The three moments are 1/3, 2/15 and 8/105.
Assuming c_CFT = 3L/(2G3) and the area/4G3 rule:

```text
delta S_bulk = -c_CFT a2 R^2/18 - c_CFT a4 R^4/45
               -4 c_CFT a6 R^6/315.
```

The assigned boundary stress variation is
`delta<T_tt> = -c_CFT a2/(24 pi)`. Integration with the modular weight gives

```text
delta<K0> = -c_CFT a2 R^2/18
F(R) = delta S_bulk - delta<K0>
     = -c_CFT a4 R^4/45 - 4 c_CFT a6 R^6/315.
```

The same stress coefficient follows by matching the leading small-R terms,
conditional on the area dictionary. No CFT density matrix realizing arbitrary
off-shell profiles is constructed; their assigned bulk entropies are candidate
geometric quantities, not established entropies of physical dual states.

Within this polynomial family, F(R) = 0 for every positive R forces a4 = a6 = 0.
It leaves a2, the energy/mass direction; a specified measured boundary energy
would fix that coefficient. This is a restricted mathematical implication, not
a demonstration that three measurements recover an arbitrary spacetime.

## Independent Curvature Check

The chosen comparison equations are the three-dimensional vacuum Einstein
equations with cosmological constant -1/L^2, equivalently

```text
Q_ab = Ricci_ab + 2 g_ab/L^2 = 0.
```

For the metric above, direct differentiation gives

```text
A = f'' - 3 f'/z + 4(f-1)/z^2
Q_tt = f A/2
Q_xx = f'/z - 2(f-1)/z^2
Q_zz = -A/(2f); off-diagonal entries vanish.
```

The numerical path instead builds Christoffel symbols from the metric and its
derivative, differentiates the connection by complex step, and contracts the
Ricci tensor. It does not call these closed-form Q components. The covariance
checks are restricted to this coordinate family, not arbitrary metrics.

When a4 = a6 = 0, Q vanishes even for the finite local f used here. Conversely
the linearized xx equation is `2 a4 z^2 + 4 a6 z^4 = 0`; requiring it for all z
also sets a4 = a6 = 0. Thus our restricted first-law and vacuum-gravity tests
select the same remaining family. Extra matter or different actions are not
excluded by this vacuum comparison; they are outside its assumptions.

## The Single-Interval Trap

In fixed reference length units choose a2 = -0.1, a4 = 0.04 and a6 = -0.07.
The last coefficient was deliberately chosen to cancel F(1). For c_CFT = 60:

| Interval radius R | F(R) |
| --- | --- |
| 0.5 | -0.0025 |
| 1.0 | 0, analytically |
| 1.5 | 0.3375 |

At z = 1, `delta Q_xx = -0.2`, so the apparent success at R = 1 does not imply
the vacuum equations. Nonzero linearized Q about a background with Q = 0
also distinguishes this perturbation from a pure infinitesimal coordinate
change. The profile is an adversarial arithmetic control, not a proposed
physical source or theory.

The defect design matrix on (a2, a4, a6) has rank one for R = 1 and rank two for
the three chosen radii. Its remaining null direction is a2. This is noiseless
rank in a fixed three-dimensional family; singular values depend on units and
parameter scaling and are not general observational sensitivity estimates.

## Results And Reproduction

Final run:
`data/derived/geometry-bridge-v1/first_law_20260915T172240033315Z/`.

| Check | Result |
| --- | --- |
| Quantum examples | 8 cases; first variation and positive relative entropy checks pass |
| Interval variations | 36 cases; quadrature, analytic moment and defect formula checks pass |
| Curvature evaluations | 48 cases; general connection construction agrees with closed form |
| Maximum entropy quadrature discrepancy | 8.881784197001252e-16 |
| Maximum curvature-component discrepancy | 2.1316282072803006e-14 |
| Gate categories | All 15 pass, including deliberate rejection controls |
| Main-environment tests | 102 pass, including 15 new tests |
| Numerical wall time | 0.061155069 seconds; excludes imports, plotting and retrieval |
| Workers / inner threads | 1 / 1; no useful 32-way workload here |

These are floating-point consistency residuals, not observational accuracy.
Quadrature error estimates are not rigorous error bounds. The tensor comparison
uses absolute tolerance 1e-9; entropy comparisons use 1e-10 + 1e-9 abs(reference).
All settings were frozen before the first execution. Ringdown/native suites
were not rerun because those numerical modules were unchanged.

![Quantum first law and the single-interval control](../data/derived/geometry-bridge-v1/first_law_20260915T172240033315Z/first_law.png)

Lines join sampled points, not a dense fitted curve. The right panel uses
c_CFT = 60. Lowercase delta is a derivative at the reference; uppercase Delta
is a finite state change. They must not be conflated.

From `/home/rfl/jwst`:

```bash
.venv/bin/python -m unittest discover -s tests -p 'test_geometry_bridge_first_law.py' -v
.venv/bin/python scripts/geometry_bridge_first_law.py
```

Execution is offline by default and checks predecessor and source hashes.
`--fetch-sources` is acquisition-only for the two pinned PDFs. Existing receipt
mismatches fail closed; do not delete receipts to accept changed content.

Each timestamped directory includes three CSVs, the figure, summary, config,
runner and dependency snapshots, plus SHA256SUMS. Run `sha256sum -c SHA256SUMS`
inside it to verify. Use the workspace runner, not a relocated snapshot whose
ROOT is contextual. Frozen config SHA-256:
`1e9368594130a3037494f77ba93593ff8cd45838451ab01a5ce766c867e1419f`.
Final runner SHA-256:
`9ac7309eaa526680f243fd84e6f1a6dbbd77c9e5359d7234b6e2b211592e7479`.

Original run `first_law_20260915T172024681967Z/` is retained. A plot-only edit
removed crowded logarithmic tick labels, followed by a complete rerun; all
three CSVs are byte-identical. No equation, grid, threshold or source changed.
Logs in `data/verification/` use the prefix `geometry_first_law_`, including
`sources_20260915.log`, `initial_tests_20260915.log`,
`benchmark_20260915.log`, `plot_labels_20260915.log`,
`full_tests_20260915.log` and `final_tests_20260915.log`.

The parent protocol and held-out validation register hashes remain:

```text
config/physics_bridge_protocol_v1.json
ad3b5b3b23b043369e072920ee943b2cc84a2bda12965df975f77fadac0dfc8e
data/index/physics_bridge_validation_register_v1.json
cee397ec29c77138b0ae8bc1dcb6709e64fac9bc362fcc217d367dad7c669655
```

All numerical jobs are finished. No astronomical data, new fit, holdout,
particle, gravity violation or theory of everything was established.

## Next Bounded Question

The user suggested that Einstein may have looked in the wrong places. Treat
this as a prompt to challenge research assumptions, not evidence against GR or
a historical conclusion about why unification remains open. Keep fundamental
geometry, emergent geometry and a deeper common description as possible starting
points. These are broad perspectives, not yet distinct fitted models. Compare
explicit consequences and recovery of tested limits rather than reputation or
visual elegance. The published GWTC-3 tests report no evidence for departures
from GR in their analyzed signals; that is a bounded experimental result, not
proof of universal validity. [LVK, abstract, version 3](https://arxiv.org/abs/2112.06861v3).
This abstract was checked online for context, not independently reanalyzed or
added to the two-PDF benchmark acquisition. No new experiment was started by
this strategy discussion.

Step 5 should examine uniqueness across actual dynamics and entropy
functionals, beyond this within-family cancellation. Audit a known
higher-curvature counterexample in a dimension where its terms contribute,
identify what first-order information cannot distinguish, and specify the
additional observable needed. Do not automatically transplant such terms into
AdS3, introduce a fitted theory family or identify this model with Mercury or
GW250114. No such extension has been run in this batch.
