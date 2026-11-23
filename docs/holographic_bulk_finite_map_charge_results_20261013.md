# Two nonzero Einstein surface forms for the total finite map

## Actual-source values and scope

For the fixed preparation, G=1, orientation epsilon_tzx=-z^-3,
and RT parameterized by increasing Y, the two local charge integrals are

    integral k_[K,gamma](h_part) = approximately -2.05752e-5
    integral k_gamma(Lie_K h_comp) = approximately -1.16730e-5.

The induced outward RT orientation for the interior wedge is decreasing
Y. Its contribution to the full-boundary gauge-balance identity is
therefore the FIRST minus SECOND positive-Y integral, approximately
-8.90225e-6. Do not apply the full-boundary signs directly to positive-Y
integrals without this orientation conversion.

These are actual-source forms for the specified total linearized map.
They are not the complete selected modular-Witten surface term or the
full entropy. The bulk matter-source terms, other boundaries, embedding
compensation and physical inverse/contact matching remain unevaluated
in this batch. The previous matter pairing must not be added ad hoc.

## Evidence

Report: data/derived/holographic-bulk-finite-map-charge-v1/report.json
SHA256: df03919906864df88cb917ea1bbf1e4b9d2843deda54aab21e67a309def8222f.
Seven computational gates, full fresh replay and four declared input
hashes pass. Three production-focused tests pass. A fourth, explicitly
post-production supplemental test independently checks Lorentzian jets.
No failures occurred in this batch; no full-project suite claim.

| Range L | First positive-Y charge | Second positive-Y charge |
| --- | ---: | ---: |
| 4 | -2.057520826336763e-5 | -1.167295995221122e-5 |
| 6 | -2.057520826347231e-5 | -1.167295995220193e-5 |
| 8 | -2.057520826165012e-5 | -1.167295994248606e-5 |

Largest local full-metric gauge-identity relative error:2.585e-16.
The calibration k_K(h)(u)=h(u,u)/8 has absolute error<=5.422e-20.
Centered variation of a separately reconstructed metric Noether charge
agrees with analytic deltaQ to3.439e-15 absolute. This includes changes
of volume form, inverse metric and connection, not just a rearrangement
of the deltaQ expression. The generator is held fixed during variation.

Largest source48x96/64x128 relative change:2.535e-10; surface64/96
change:5.643e-6. The latter limits the precision supported by the
predeclared comparison. Stored digits are not physical error bars.

The supplemental test evaluates the reflected complex source kernels
directly at positive and negative real Lorentzian time. Finite differences
check F_tt, partial_t gamma^t, and partial_t h_comp,tx against the
symbolic continuation, without using those symbolic derivatives to
generate the comparison values. Its file is
tests/test_holographic_bulk_finite_map_charge_jets.py, SHA256
790bdfe4269ead7fac714f8e328d5076e2f2959baf26c8c2f70844ad65d63c0b.
This supplemental file is not retroactively inserted into the frozen
production report's four-input provenance table.

## Parity correction and review

The frozen protocol phrase 'even-time gamma jet' and report gate name
even_time_retained require a precise correction: that gate actually
checks the FIRST time derivative of the ODD component gamma^t, computed
from EVEN scalar time derivatives. It is not an even time derivative of
gamma^t. At Y=0 the checked derivative is .010093080063450669.
No numerical expression or threshold was changed. The prior argument's
incorrect attribution of even derivatives to gamma^t was corrected with
an explicit note. Frozen reports and protocols remain unchanged.

Read the [charge argument](holographic_bulk_finite_map_charge_argument_20261013.md)
for the fixed-generator convention, surviving first jets, full-boundary
identity, Stokes orientation and remaining matter terms. Internal
read-only reviewer James independently checked these and identified the
orientation and parity qualifications. Review completed and agent closed.
No reviewer numerics or external validation. Production, replay and all
tests terminated successfully.

Next verify the complete gauge-balance identity for THIS sourced total
map, including its matter-constraint integrals and remaining boundaries,
or derive its regulated local counterpart before endpoint exhaustion.
Do not infer cancellation or a physical entropy value from the two RT
numbers alone. Euclidean source/reference contact selection remains a
separate necessary condition for identifying the physical mixed inverse.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_finite_map_charge.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_finite_map_charge*.py' -v
```
