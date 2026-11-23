# Finite normal-jet alignment results

The [argument](holographic_bulk_normal_finite_argument_20261013.md) derives
the complete heat/radial finite conversion for the uniform warp sector.
The [protocol](holographic_bulk_normal_finite_protocol_20261013.md) froze
coefficients and thresholds before production. No finite coefficient fit.

Five gates and full fresh replay pass, as do four focused tests. Six
immediate provenance hashes match. Report:
`data/derived/holographic-bulk-normal-finite-v1/report.json`.
SHA256: `d568f1e28a6cb4533fdcfa0d4181c35c1c707f2dfa0d64f096fc30c01d58b2bc`.

At beta3,zeta.04, the limiting responses per unit source mass are:

| a(s) | Heat-renormalized | Canonical radial FP | Predicted local difference |
| --- | --- | --- | --- |
| s exp(-3s) | -101.921480060655 | -73.049334136044 | -28.872145924611 |
| s^2 exp(-3s) | 7.863053656720 | 6.527088991075 | 1.335964665645 |
| s^3 exp(-3s) | -.494181608856 | -.392531934524 | -.101649674332 |
| s^4 exp(-3s) | .010677781167 | .010677781167 | 0 |

An additional scale-changing case beta1,zeta.08 also agrees. Across all
five cases, normalized spectral/radial conversion discrepancy is below
7.11e-18, and spectral-tail refinement below8.25e-13. These are computed
comparisons at50-digit working precision with an asymptotic tail, not
outward-rounded certificates. The direct heat sequence converges toward
the independently computed spectral limit; the largest finest error is
4.08e-4 normalized by max(1,abs(limit)). For small responses this is an
absolute-scale error, not a claimed relative precision of4.08e-4.

The first three profiles span independent boundary jets. The fourth has
zero first three jets and an absolutely integrable, NONZERO bulk response.
Its scheme difference is zero. Thus the local correction does not erase
the canonical interior response. It is a finite-part prescription change,
not evidence that the physical scalar response must vanish.

Reviewer Euclid independently confirmed the analytic Mellin constants,
radial-IBP endpoint sign, scale dependence and uniform geometric
representative. A distributional extension of the bulk stress is part
of the comparison; removing an explicit local difference does not prove
the full coupled variational principle or select the physical metric.
Completed code inspection found no blocking issue in the frozen cases and
independently checked the report and six hashes, without rerunning tests
or production. The spectral helper assumes R exceeds its fixed integration
breakpoints (100,beta,1/zeta); every frozen radius satisfies that condition.

## Independent nonuniform constraint

The trace-free normal perturbation gives the predicted positive log
coefficient3*p^2/(64pi), rather than the uniform representative's
p^2/(32pi). A mixed-Ricci divergence term supplies the missing coefficient.
See [derivation and next tensor checks](holographic_bulk_normal_tensor_next_20261013.md).

This second report passes2 gates, a full fresh replay and3 focused tests.
Five immediate provenance hashes match. Report:
`data/derived/holographic-bulk-normal-anisotropic-v1/report.json`.
SHA256: `0f2c3e5999bc6d1d92e3a0e67b449483fc3d45a0e1f6704c967c16168994e91f`.
At p=.5,1,2 the finest logarithmic slope differs from the analytic
coefficient by at most.0805%. Angular refinement is at roundoff.
These gates test the asymptotic trace calculation; they are not an
independent finite-deformation PDE test of this new polarization.

An initial NumPy-boolean JSON serialization failure left a partial report.
It is preserved as `report.serialization-failure.partial.json` in the
same directory. Slopes and gate values were converted to native types;
formulas and thresholds were unchanged before the successful saved run.
The reviewer confirmed the anisotropic signs and log coefficient; its
serialization warning concerned the pre-fix code snapshot.

The generic tensor UV coefficients and nonuniform finite-contact formula
in the next-step document remain working predictions to verify. Do not
promote them to a completed general counterterm action. Full-suite tests
were not rerun; historical failures are retained. Full state/graviton,
modular/QES and unfitted entropy reconstruction requirements remain open.
All production/replay sessions are terminal. Reviewer Euclid is closed.
The persistent full research goal remains active.
