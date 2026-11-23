# Axial Metric Source Map

Handover for the scalar-source calculation completed before the September 30
conversation interruption. Its five focused tests now pass. This closes a
documentation gap; it does not resume or complete the larger semiclassical
gravity programme superseded in priority by the revised holographic goal.

With signature (-,+,+,+), f=1-2/r, unit-normalized axial L=2 sphere vector
X_A, X_AB=D_(A X_B) of norm two, and covariant metric perturbations
h_tA=h0 X_A, h_rA=h1 X_A, h_AB=h2 X_AB, define Qt,Qr as vector projections
and Q2 as the tensor projection divided by two. Varying the matter action
gives

```
delta S = integral dt dr [-h0 Qt/f + f h1 Qr + h2 Q2/r^2]
        = integral dt dx [-h0 Qt + f^2 h1 Qr + f h2 Q2/r^2], dx=dr/f.
```

An explicit 4D scalar-action finite difference checks all three nonzero
projected contributions. Its finest absolute error is 1.351e-10. An exact
Legendre transform checks the time-derivative coupling's Hamiltonian sign.
For the prior convention H_int=-integral dx J Qt, the h0-only source is
J=-h0, not +h0. Thus the previously reported susceptibility corresponds to
the negative coefficient for a prescribed h0 source, with the original
fixed-state/readout and disjoint support conventions. It is not a physical
gravitational-wave response or a self-consistent solution.

For delta g=+Lie_xi g and xi_A=Lambda X_A, the direct 4D Lie derivative is

```
delta h0 = partial_t Lambda
delta h1 = partial_r Lambda - 2 Lambda/r
delta h2 = 2 Lambda
k0 = h0 - partial_t h2/2
k1 = h1 - partial_r h2/2 + h2/r.
```

Both k0,k1 are invariant. Martel and Poisson use the opposite gauge-generator
sign in equations 5.5-5.6, with the same invariant combination in 5.7:
[gr-qc/0502028v1](https://arxiv.org/abs/gr-qc/0502028v1). Harmonic amplitudes
here use our normalized basis; no unadjusted published source normalization
is imported.

The compact pure-gauge action is minus Lambda times the existing separated
Ward identity, modulo a boundary divergence. A manufactured conserved stress
fixture cancels to 5.386e-12 or better at quadrature96/128/192. Removing the
radial or tensor contribution instead leaves absolute residuals about 2.067
and 6.148. These are explicit negative controls, not physical source data.

This proves a separated source/action relation. It does not prove the full
retarded two-point Ward identity: state and readout transport, local terms,
renormalization and metric backreaction remain missing. A pure gauge metric
variation can change coordinate components of a nonzero background stress;
do not equate the action cancellation with a completed gauge-invariant
quantum stress response. The other entries of the stress-response matrix
also remain uncomputed.

```
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_scalar_axial_metric_source_control.py -v
```

The report is `data/derived/scalar-axial-metric-source-v1/report.json`, SHA256
`da1cf91a912d8177ea5442c037e93cf24d40f0bcb999024b606bdf02c0ba6975`.
It pins the input response and published source, and records 24 zero symbolic
residuals. An earlier successful but less comprehensive direct-action fixture
is preserved as `initial_time_only_fixture.json`; the final fixture exercises
all three projected components. Known action and conservation identities,
not a discovery. No complete-repository test claim.
