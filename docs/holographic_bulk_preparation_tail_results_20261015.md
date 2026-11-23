# Actual Preparation Stress and Trace Forcing

See holographic_bulk_preparation_tail_argument_20261015.md for derivation,
endpoint assumptions and the corrected gravitational trace equation.

## Completed calculation

Constructed actual covariant Tprep_zz,Tprep_zx,Tprep_zy on the129x129
spatial grid, original source8 with both caps, length10, epsilon.04,R.4.
Tensor uses radial moments U,V,W; spatial product derivatives retain the
field-leg frequencies rather than differentiating aliased stress samples.
Outer quadrature24/36 maximum tensor refinement2.73677e-15. No physical
source-amplitude or spatial/domain convergence claim follows.

Fields saved at z=0,.03,.16,.28; z=0 represents limits of Tzz,Tzi/z.
At z=0 the maximum absolute component limits are approximately
(11.7207833,37.8636274,36.5330163). These are finite-bandlimit results.
Tzz is finite, Tzi=O(z), trace=O(z^2); all tails vanish at the upper
support endpoint. This is not full regular bulk-domain qualification.

Actual trace terms are nonzero. Fine quadrature maximum absolute values:

| z | Scalar source term C/2 | Preparation trace | Combined extra trace |
|---|---:|---:|---:|
| .03 | .003237212684 | .004675911780 | .007913124464 |
| .16 | .018594153150 | .005180861257 | .013413291893 |
| .28 | .002856873038 | .000495143564 | .002361729474 |

Maxima need not occur at identical points and are not signed coefficients.
Full signed arrays are preserved. The combined trace cannot be set to zero
by reusing the earlier homogeneous-KG-leg identity. Required equation:

    (Box-3)psi_extra=4pi G (C/2+trace(Tprep))
    psi_metric=-pi G S+psi_extra.

No entropy target was fitted. This is a required source correction under
the declared regulator prescription, not evidence of new physics.

## Direct tensor divergence

Evaluated the actual reconstructed stress at neighboring radial points
and differentiated it. Spatial divergence uses derivatives of individual
legs. All three components at z=.03,.16,.28 agree with the previously
derived vertex divergence. Maximum relative residual3.15738e-8 over steps
1e-5/5e-6, falling to7.89562e-9 at the smaller step. The1e-6 gate passes.
This checks the constructed tensor, not merely the operator divergence
formula. Combining it with the separately verified scalar-stress result
supports local conservation at the tested discretization and depths.

Eleven focused tests pass, including a direct radial operator-tail integral
versus swapped-moment construction and an analytic inhomogeneous scalar
trace identity. No full-suite, full replay or external-review assertion.
Historical cross-domain failure remains recorded.

## Artifacts and next action

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_preparation_tail_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_preparation_tail_divergence.py

Drivers refuse preexisting output directories; replay in a separate
workspace preserving the original evidence. Eight NPZ fields carry hashes
in data/derived/holographic-bulk-preparation-tail-v1/report.json,
SHA256 78b261e4de2befb41d173605cca91577c939465dfe56aa5360ddad0e207d4e24.
Eight production input hashes included. Divergence report is in
data/derived/holographic-bulk-preparation-tail-divergence-v1/report.json.
It hashes the tensor report and relevant implementation inputs.

Next qualify the finite-regulator source and boundary/filling domain, then
solve the corrected physical trace and remaining TT response once. Do not
treat the finite numerical torus as a newly authorized physical filling.
This advances the gravity source; it does not complete state mapping,
selected modular surface term, matter/counterterms, feasibility review or
the full unfitted order-G entropy sum. Goal ACTIVE. Previous/current turns
progress; all owned commands terminal.
