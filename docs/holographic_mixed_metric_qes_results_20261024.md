# Actual mixed metric and conditional stationary surface correction

2026-10-24. This batch reconstructs the leading metric of the actual affine
vacuum/one-particle wavepacket, checks its surface force, and combines it
with the previously checked matter force. The result is a conditional
coefficient of epsilon^2 G in the shape-dependent generalized-entropy
difference from the SAME functional at fixed X0, in diagonal areal gauge.
It is not the full order-G entropy, a boundary relative-entropy coefficient,
or the published pure-source graviton diagram. No new physics is claimed.

The previous goal turn was progress, and this turn advances its stated
next physical input. All owned numerical processes are terminal and the
analytic reviewer is closed. The full persistent goal remains active.

## First metric and force: separate checks

The [metric argument](holographic_mixed_metric_argument_20261024.md),
[prospective protocol](holographic_mixed_metric_protocol_20261024.md), and
[implementation](../scripts/holographic_mixed_metric.py) preserve the same
normalized finite-T coherent wavepacket and minimal stress as the earlier
null-force calculation. No angular or radial coherence was discarded.
The source label T is a Euclidean preparation gap, not temperature.

The regular-center/fixed-boundary-time constraints determine both metric
potentials. All physical Einstein components, including the time and
angular equations, agree with8pi T_munu. The t0 reflection symmetry was
not used to erase the second time derivative. The numerical Ricci helper's
inert fourth coordinate has identically zero connection/Ricci components;
its trace therefore equals the physical3D trace in this embedding.

The main metric run completed exit0 (session42646), using32workers and
one numerical-library thread per worker in1.9597 seconds. It saved60
metric points,30force points,10compact-probe controls and15total-mass
integrals. All14prescribed gates passed. Separate scalar replay passed
all3gates with maximum5.630e-16 discrepancy.

| Check | Largest relative discrepancy |
| --- | ---: |
| All Einstein components | 8.495e-15 |
| Independently integrated time constraint | 2.268e-14 |
| Real-step versus complex-step metric variation | 1.206e-8 |
| Radial64/96 metric comparison | 1.952e-15 |
| Mode16/24 metric comparison | 2.227e-16 |
| Known primary metric | 8.701e-16 |
| Total mass versus mode energy | 4.441e-16 |
| Direct compact normal-graph area versus force | 3.681e-8 |

At finite cutoffN=24 the compact radial integrands are polynomials of
degree at most4N+4=100. Both Gauss64 and96 are exact for these polynomials
in exact arithmetic. Their agreement therefore mostly tests floating-point
assembly; it is not independent evidence that the infinite mode tail is
zero. The preparation gap and mode comparison address that separate limit.

The [separate analytic model review](holographic_mixed_metric_review_20261024.md)
independently derives the Einstein variation, force sign and null-frame
factor. It confirms the primary metric and supplies its closed force,
the complete nonzero asymptotic mass, and endpoint estimates. It did not
rerun the numerical pilot or independently execute the QES solver.

The actual asymptotic mass satisfies a(infinity)=-8E_T, where
E_T=1.506024769429,1.500109934341,1.500002013380,1.500000036876 for T1–4.
The primary E=1.5. The interior finite-T response is time dependent even
though the global energy is constant. Removing the lapse term fails the
Einstein test; the implemented negative control removes the whole h_tt
jet, rather than isolating only the potential b. The earlier pure-pair
tangent's zero first-order mass is not applicable to this mixture.

## Combined surface result

The [prospective QES protocol](holographic_mixed_qes_protocol_20261024.md)
uses F=fhat_p+4s_p and J=1-partial_Y^2. In this reflection-even sector
vhat^p=vhat^m=u, with

```
J u=-2F,
u(Y)=-integral exp(-|Y-z|)F(z)dz,
X^p=X^m=epsilon G u+...,
C_shape=(1/4)integral F u=-(1/8)integral(u^2+u'^2).
```

The geometric quadratic term, mixed metric term and mixed matter term
are all retained. The equations and coefficient factors were already
independently reviewed in the preceding surface ledger; the new calculation
evaluates them for this actual source and metric. The numerical solver is
parent implementation plus independent equation/area/sum checks, not an
additional independent implementation by the model reviewer.

The finest results are shown to seven significant figures; the saved
arrays retain full precision. These displayed digits are convergence
evidence, not certified error bars.

| Preparation | u(0), coefficient of epsilon G | C_shape, coefficient of epsilon^2 G |
| --- | ---: | ---: |
| T1 | 1.687562 | -0.8802826 |
| T2 | 1.753802 | -0.9394712 |
| T3 | 1.763326 | -0.9482775 |
| T4 | 1.764626 | -0.9494847 |
| Primary control | 1.764829 | -0.9496740 |

For example, the T1 stationary functional contains the positive geometric
piece0.8802826425, metric piece-0.7484184455 and matter piece-1.0121468429.
Their sum agrees with the independently evaluated on-shell expression.
None of those individual pieces is the complete shape correction.
The deliberate matter-only convolution changes the displacement profile
by40.87–46.80% in the sampled relative Euclidean norm. It is not an
alternative physical prediction or an uncertainty estimate.

There are2405actual nonnegative-Y profile points across five states,
reflected using exact symmetry, and25surface solves. The five grids per
state vary L8/10/12 and mesh .1/.05/.025. Outside the retained source
interval the solution continues with its exact free-space exponential
tail; no zero-displacement wall is imposed. Exterior contributions to
integral(u^2+u'^2) are included exactly for the truncated-forcing problem.

The corrected run passed all10gates in4.6066 seconds with32workers:

| Check | Largest relative discrepancy |
| --- | ---: |
| Matter profile versus earlier boundary-source flux | 7.324e-11 |
| Finest two meshes, C_shape | 3.532e-8 |
| Finest two meshes, u(0) | 9.559e-8 |
| L10/L12 at common mesh, C_shape | 1.182e-16 |
| L8/L10 at coarse mesh, C_shape | 1.486e-13 |
| Independent five-point Jacobi residual | 3.162e-7 |
| On-shell versus unstationary/gradient functional | 2.350e-9 |
| Direct graph metric-area derivative | 6.766e-7 |
| Direct graph-based stationary coefficient | 6.547e-7 |

Zero differences in some tail/center comparisons are rounding, not exact
continuum equality. The scalar replay passes all3gates, worst5.030e-14.
Metric-force component cancellation near a sign change accounts for the
larger relative replay value; all report thresholds remain satisfied.

## Preserved output failure

The original surface run exited1 (session96271) after saving35NPZ files:
JSON could not serialize the numpy.bool_ generated by one gate. There was
no successful original report, and its final gate verdict was not persisted.
The [failure and correction](holographic_mixed_qes_serialization_20261024.md)
and original artifacts remain. A separate [serializer-only adapter](../scripts/holographic_mixed_qes_runner.py)
converts NumPy scalar metadata to Python scalars; it changes no scientific
function, grid, tolerance or endpoint. The corrected v2 run exited0
(session23851), and its replay exited0 (session56242).

All35original NPZ counterparts, containing305named arrays, match the v2
arrays bit for bit. The [comparison receipt](../data/derived/holographic-mixed-qes-v2/original_array_comparison.json)
records their hashes. The successful run has its own input-hash ledger.
The original failed run is not retrospectively relabeled successful.

## Qualifications and the next decision

The metric and canonical modular-energy force are independently checked
free-state quantities. Calling the combined stationary result a physical
entropy contribution additionally uses the stated canonical entropy
prescription and the common free bulk-wedge/GFF identification. The abstract
mixed HSMI domain gate, general finite-p differentiability and simultaneous
nonlinear state/shape/G limits are not proved by these numerical results.
The noncompact leading variational functional is defined by its integrable
force and geometrically controlled endpoint exhaustion, not by asserting
a new theorem for full finite-p entropy.

The review proves fhat=O(exp(-3|Y|)), s=O(exp(-4|Y|)), and generally
u=O(exp(-|Y|)). It retains the nonzero weighted source moment fixing the
last tail. Finite metric-area endpoint terms [hhat_nY u] were kept in the
direct graph check; their magnitude at L12 is about2.36e-19. The Jacobi
endpoint/tail contribution is larger and was retained explicitly.

The next missing physics is the fixed-X interacting state/matter and
gravitational expectation ledger. Reuse the existing
[fixed-mixture energy consistency condition](holographic_mixture_energy_constraint_20261001.md),
which ALREADY rejects an epsilon-dependent mean-field endpoint as the
specified affine mixture. This is not a new objection discovered now.
In a common fixed theory the endpoints are chosen once; every fixed
linear observable has an affine expectation. A nonlinear mean-metric
area or mass is not automatically that expectation. Before computing a
second mean metric, identify which fixed-X geometric, fluctuation and
state terms implement the actual affine state and which cancel under that
identity. Do not invent a missing fluctuation coefficient by subtraction.

For any well-defined fixed, state-independent area observable A_X, trace
linearity would imply partial_epsilon^2 <A_X>=0. This is a conditional
algebraic diagnostic, not a construction of such a gravitational operator
or a claim that entropy is affine. The state-selected extremal surface
depends on epsilon, so a nonlinear stationary shape contribution is
compatible with this diagnostic. Its fixed-X counterpart and its gauge
transformation still need a consistent physical operator/state mapping.

The [existing full ledger](holographic_next_order_ledger_20261001.md) and
[mixed interacting interface](holographic_mixed_wavepacket_orderG_20261024.md)
remain open. The latter's four independently smeared legs do not inherit
free Wick factorization. The selected published PURE-source graviton
volume AND surface benchmark is a separate uncompleted requirement.
Leading-order [JLMS](https://arxiv.org/abs/1512.06431) is not an automatic
all-order identification; [the QES proposal](https://arxiv.org/abs/1408.3203)
sets the variational framework, not a calculation of the missing terms.

## Reproduction and evidence

Python3.12.3, NumPy1.26.4 and SciPy1.11.4; Linux x86_64/glibc2.39.
Use NEW output directories; existing ones deliberately refuse overwrite.
Set OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS,
NUMEXPR_NUM_THREADS, VECLIB_MAXIMUM_THREADS and BLIS_NUM_THREADS to1.
Then run the metric script with `--workers 32 --out NEW_PATH`, and its
`--replay` mode with that same `--out`. For the surface pilot use the
serializer adapter, not the deliberately preserved failing original driver.

| Artifact | SHA256 |
| --- | --- |
| [Metric report](../data/derived/holographic-mixed-metric-v1/report.json) | 7713ac22e631891e5410f1ce44d56ac777137b9ce6a5a435909265cd172fca93 |
| [Metric replay](../data/derived/holographic-mixed-metric-v1/replay.json) | 369e9c256663efabb8e1012bbe9b3d804c2c7e84d5266b519faca10171958cd6 |
| [Surface report](../data/derived/holographic-mixed-qes-v2/report.json) | bd8ea279d87fad1fc1bb2ea4d3f6e47b721c28c42bdb2d523ef41a4e4f7f8865 |
| [Surface replay](../data/derived/holographic-mixed-qes-v2/replay.json) | 0d110e83491110d4c467fe608cb8e190625a1bde43c01fb7bfed4338f8c81f78 |

Metric output117files/935641bytes; failed surface output36files/3157752bytes;
corrected surface output38files/3201751bytes. No old dense field or frozen
input was edited, and no dense production or source80/96 run was launched.
The preserved dense count remains672/2688, as recorded in the handoff.
