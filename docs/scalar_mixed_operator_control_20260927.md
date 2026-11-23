# Direct Mixed Scalar Operator Check

## Result

The direct local wave-equation solve agrees with the sum of previously
validated cubic and two quartic responses. All eight roots pass the recorded
success and residual checks. This closes the pending numerical combination
check; it does not establish new physics or a complete quantum-gravity model.

At u=m_scalar*M_BH=10, taking alpha=lambda/M_BH^4 as the differentiation
parameter, the source-operator weights are

```
cubic d9: 1/32
quartic b1: -11/(20*u^2)
quartic b2: -1/(80*u^2)
expected derivative: K3 + (11*K1+K2)/(20*u^2)
```

Only one copy of the GR background is retained. Speed and potential
corrections are summed in their horizon-adapted coordinates at first order.
The mixed arrays drive both bulk integration and the boundary recurrences.
Polynomial bulk evaluation is tested against the separate source functions,
including a complex radius and the fixed horizon.

| Setting | Symmetric coupling step | Complex response |
| --- | --- | --- |
| 0 | 0.0003 | 0.245524870174 - 0.132627064547i |
| 0 | 0.0001 | 0.245525057709 - 0.132627062010i |
| 1 | 0.0003 | 0.245524869961 - 0.132627064363i |
| 1 | 0.0001 | 0.245525057253 - 0.132627061509i |

Maximum difference from any of the 96 saved summed responses is
2.181e-7. The pre-run acceptance thresholds were 5e-6 for response
agreement and inter-setting spread, and 1e-7 for root matching residual.
These tolerances and variant ranges are not statistical confidence levels.

## Scope And Decision

This is a same-framework consistency check: source operators, boundary
recurrences and root solver are shared with earlier runs. Finite-coupling
roots contain higher-order contamination; only their small-coupling
derivative is used. No physical particle mass, G/M^2 or detector has been
assigned. This is the nonrotating axial ell=2 fundamental mode only.

Close routine coefficient refinement for this local scalar combination
unless a specific failing control appears. The earlier
[single-field reach calculation](heavy_curvature_results_20260918.md)
and [many-species test](heavy_species_results_20260918.md) already restrict
the proposed large-effect mechanism under their stated screens. Do not
repeat those scans or extrapolate these local formulas to mM near unity.

The next decision must concern a genuinely different controlled observable
or the finite-mass, frequency-dependent response. Before implementing it,
inventory the existing local finite-mass work and primary literature for
the precise missing response kernel, state and boundary conditions. Require
a known-limit benchmark, an explicit observable and a falsifiable novelty
claim. If no such controlled calculation is available, record that limitation
and choose another evidence-led question, rather than inventing an
interpolation between GR and quantum mechanics.

## Reproduction

```
python3 -m unittest discover -s tests -p 'test_scalar_mixed_operator_control.py' -v
python3 scripts/scalar_mixed_operator_control.py
```

Four focused tests pass. No full-suite claim. Numerical report, full root
settings, source/report hashes and thresholds:
`data/derived/scalar-mixed-operator-control-v1/report.json`.
No new downloads, observations, package installations or deletions.
