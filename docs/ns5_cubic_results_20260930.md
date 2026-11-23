# NS5 Cubic Tensor Response and Canonical Inputs

September 30, 2026. We computed all 20 symmetric cubic endpoint tensor
responses for the four-real-profile input basis, through the induced
metric/dilaton geometry. Full nonlinear evolution and separate mixed
amplitude differences support the result. We also derived a nonlinear
canonical input correction: it changes self-response coefficients, but not
mixed coefficients at this order within the specified class of local
coordinate changes. This is a classical response and consistency constraint,
not a quantum four-point function, entanglement observation or new physics.

## Perturbative Equations

Use the action, fixed anchored null chart and half-unit domain from
[the pulse result](ns5_pulse_response_results_20260930.md). The four input
profiles are (f_u,-g_u/A_u,f_v,-g_v/A_v), as normalized in
[the symplectic result](ns5_symplectic_results_20260930.md). Index labels
are 0,1 on the initial u segment and 2,3 on the initial v segment.

Define F_i=partial_i q, X_ij=partial_i partial_j X,
Y_ij=partial_i partial_j Y and T_ijk=partial_i partial_j partial_k q at zero
input. These are derivatives, not Taylor coefficients with factorials
already divided out. Let

```text
L0 F = F_uv + (X0_u F_v + X0_v F_u)/(2X0).
L0 F_i = 0,
(Y_ij)_uv = -(F_i,u F_j,v + F_j,u F_i,v)/4,
(X_ij)_uv = -2exp(2Y0)Y_ij.

L0 T_ijk = -1/(2X0) sum_(ij;k,ik;j,jk;i) [
    (X_ij,u-X0_u X_ij/X0) F_k,v
  + (X_ij,v-X0_v X_ij/X0) F_k,u ].
```

Repeated indices retain all three terms in the last sum. Direct expansion
of the polynomial field equation verifies the diagonal identity, and
polarization determines the symmetric multilinear hierarchy. All 10 pairs
and 20 triples are explicitly represented in the implementation.

On each initial affine segment let z=log X. Constraint focusing gives
z_ij''=-P_i'P_j', with zero corner values and slopes. Therefore
X_ij=X0*z_ij and Y_ij=z_ij/2 on that segment. The raw amplitude convention
has zero incoming T_ijk. Ignoring these second-order boundary geometry
terms would compute a different, unconstrained problem.

## Nonlinear Canonical Boundary Coordinates

At finite input c on one leg, q=c_i P_i and
z=z0+c_i Z_ij(s)c_j/2, where Z_ij''=-P_i'P_j'. Pulling back the full
symplectic current, with the same potential representative as before, gives

```text
Omega_12/C = integral ds X [P_0'P_1-P_1'P_0
             + q' (z_0 P_1-z_1 P_0)
             - 2(z_0' z_1-z_1' z_0)],
z_i = partial z/partial c_i.
```

The two initial legs have independent boundary data and zero cross-leg
blocks. For each local pair, Omega_12/C=1+c^T K c+O(c^4). The matrices are

```text
K_u = [[-4.67313316905, -0.08766344832],
       [-0.08766344832, 0.30204780849]],
K_v = [[-3.87541674504, -0.12061070259],
       [-0.12061070259, 0.47927875095]].
```

These include gravitational and varying-dilaton matter contributions.
Gauss64/128 quadratures differ by at most9.24e-14 in K; this compares
quadrature only, not all ODE/systematic errors. A different check takes
finite variations of separately integrated nonlinear boundary data and
inserts them into the parent full edge current. Its error against the
analytic form falls from7.47e-6 at N2048 to1.87e-6 at N4096 on both legs.
These are one-dimensional boundary checks, not additional bulk refinements.

A local radial convention for canonical coordinates d is

```text
c = d [1-(d^T K d)/4] + O(d^5).
```

The cubic vector correction has divergence -d^T K d, so its Jacobian
cancels the quadratic two-form correction. This is checked symbolically.
On all tested directions the corrected-form error at amplitude0.005 is
below1.36e-8. The transformation is not unique; it neither fixes a quantum
state nor establishes a physical source implementation. Overall C remains
explicit, with quantum normalization depending on hbar/C.

For three indices on the same leg this convention changes the tensor by

```text
T_ijk,canonical = T_ijk,raw
                 - (F_i K_jk+F_j K_ik+F_k K_ij)/2.
```

Mixed-leg triples are unchanged. More generally, with the linear input
basis fixed, any leg-local odd cubic reparameterization only adds pure-leg
cubic terms through the linear response. It cannot manufacture mixed-leg
cubic terms. This is a restricted calibration-consistency statement, not
invariance under arbitrary mode mixing, nonlinear receiver definitions,
quadratic transformations or gauge changes.

## Executed Response

Three hierarchy grids N128,256,512 agree within4.23e-6 for every cubic
coefficient when comparing the last two grids. The primary check ran61 full
nonlinear cases, with16workers and one numerical thread each. It covers
four frozen directions and three amplitudes; corrected canonical inputs
were also evolved on N256 and512. Minimum X was1.402849; global q parity
holds exactly at recorded endpoint precision.

For each direction the derivative estimator
8*[q(h*d)-2q(h*d/2)]/h^3 cancels the linear term. Halving h from0.02 to0.01
reduces its leading finite-amplitude error approximately fourfold. The
largest fine-direction discrepancy is0.121% of the predicted coefficient.
These directional checks do not independently isolate every one of the20
coefficients; all20 have hierarchy, permutation and grid checks.

Selected N512 coefficients are:

| Derivative | Raw input convention | Radial canonical convention |
|---|---:|---:|
| T_000 | -0.837332 | -1.018380 |
| T_002 | -0.242862 | -0.242862 |
| T_022 | +0.048993 | +0.048993 |
| T_222 | +0.123720 | approximately -0.00125 |

The sign change in T_222 is not a new physical cancellation or a change
in the underlying solutions. Holding a canonical coordinate fixed is a
different preparation curve than holding the original raw amplitude fixed.
This is why an unspecified self-response coefficient cannot be promoted to
an invariant quantum-gravity signal.

The cross term for f_u/f_v amplitudes a,b is
(T_002*a^2*b+T_022*a*b^2)/2. At a=b=0.01 this is approximately-9.69345e-8
in dimensionless endpoint q. This is neither an observational forecast nor
an entanglement measure; it is a specified classical interaction effect.

## Separate Amplitude Audit

Twelve additional nonlinear cases supplied v-only raw and canonical
responses at the frozen grids/amplitudes. Mixed third differences use

```text
T_002(h) = [q(h,h)-q(h,-h)-2q(0,h)]/h^3,
T_022(h) = [q(h,h)+q(h,-h)-2q(h,0)]/h^3.
```

The arguments here denote f_u/f_v amplitudes only. Removing the leading
h^2 term with the preselected0.01/0.005 pair gives, on N512:

| Derivative | Hierarchy | Full nonlinear extrapolation | Absolute difference |
|---|---:|---:|---:|
| T_002 | -0.24286156 | -0.24286297 | 1.41e-6 |
| T_022 | +0.04899252 | +0.04899111 | 1.41e-6 |
| T_222 raw | +0.12372009 | +0.12371859 | 1.50e-6 |
| T_222 canonical | -0.00124914 | -0.00125071 | 1.57e-6 |

The audit shares the nonlinear PDE solver but uses different derivative
combinations, not the perturbative cubic hierarchy. It is not a different
PDE implementation or external review. N256 extrapolation differences were
smaller, up to3.25e-7; these cancellation-sensitive finite differences do
not improve monotonically with bulk refinement. Do not infer precision
beyond the displayed agreement or keep refining this adequate benchmark.

## Quantum Interpretation and Next Step

[Pantelidou and Withers](https://arxiv.org/html/2211.09140v2), equations1.1
and2.8-2.10 of the archived PDF, define nonlinear fully retarded correlators
through ordered nested commutators and action-source derivatives in a
specified thermal Schwinger-Keldysh construction. Their bulk example is an
AdS scalar theory, not this NS5 tensor system. The paper clarifies the
distinction; it does not provide our missing source/state dictionary.

Our derivatives vary constrained initial data. The endpoint field is a
classical value in a boundary-anchored chart, not yet a smeared quantum
receiver. A canonical input basis alone does not make the four selected
profiles a closed output subsystem. Quantizing that finite collection while
discarding all other field modes is not justified by this calculation.

Next derive a physically specified initial displacement/source generator
on the reduced phase space and use a finite smeared receiver on the future
boundary. Determine exactly which leading nested-commutator response, if
any, follows from the classical cubic map, and which symmetrized/state-
dependent information is still independent. Retain the constrained geometry
or derive its reduced contribution rather than deleting it. State and
environment modes must be specified before an entropy or entanglement claim.
The full null-boundary/gauge prescription and string derivative/coupling
control remain unfinished. The broad research goal is not achieved.

## Reproduction

All9 primary and4 audit acceptance checks pass without threshold changes.
Nine new tests and all31 selected NS5 tests pass. Both reports replay
exactly; all launched jobs are terminal. The whole project suite was not run.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_cubic_response.py --verify --workers 16
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_ns5_cubic_response.py --verify --workers 12
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py' -v
```

Files are in `data/derived/ns5-cubic-v1`. Primary report SHA256:
`b9379bfa48c9fde464f085b23b15b94db66ed8aefe097a8ceb5dc7fe036c0326`.
Audit report SHA256:
`f17fb43dd3dfe527f32f9f3ae567ba668f38535ee0ea25823e7b37dc466d9470`.
The primary script/protocol and audit script/protocol hashes are pinned in
their reports. Original parent scripts and reports are unchanged.

Source2211.09140v2 is1,392,780bytes, retrieved2026-09-30T14:29:15.150246+00:00,
SHA256 `95ddce1671bf76901fdb24d18cc69b1585e6f84e665857f9872257560a890de0`.
Its PDF/receipt are in `data/raw/ns5-cubic-v1`, with extracted text beside
the reports. Full grids were not archived; deterministic code regenerates them.
