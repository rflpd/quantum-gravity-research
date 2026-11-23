# Total-map finite-domain sourced balance verified

## Result

The independent bare-EH volume symplectic variation agrees with both
boundary charge forms PLUS both ordered matter-source terms for the
actual preparation and total finite linearized metric map. This assembles
the earlier isolated RT forms into a tested finite-domain gauge identity.

At spatial cutoff w=.08, source24x48, quadrature24:

| Contribution | Value at G=1 |
| --- | ---: |
| Independent volume difference | -8.61667416094e-6 |
| Oriented RT contribution | -8.90221247302e-6 |
| Bottom boundary | +1.38647451359e-7 |
| First ordered stress contribution | +7.27090379742e-7 |
| Second ordered stress contribution | -5.80199545439e-7 |
| Sum of four RHS terms | -8.61667418736e-6 |

Relative balance error is3.067e-9. At w=.04 it is3.002e-9.
Omitting the bulk stress sum changes balance by1.705% and1.571%
respectively. Omitting the bottom changes it by1.609% and.03771%.
These are implementation diagnostics, not observational uncertainties.

## Evidence and numerical limits

Report: data/derived/holographic-bulk-total-balance-v1/report.json
SHA256: 1046d9b28983608e5ecf8983e1437aa5efa2e54551c81af616a11b2244a74f06.
All five predeclared gates and two focused tests pass. Fresh full replay
and five declared input hashes match. No production
gate or unit-test failure occurred; no full-project suite claim.
Six worker processes were used, with BLAS/OMP restricted to one thread.

Three independent local differential checks have relative residuals
3.444e-7,3.900e-7,8.561e-8 using spatial finite differences5e-5.
These compare d(-k_zeta+k_gamma) with independently varied theta and
the stress terms, not the integrated boundary quadrature itself.
The new full interior jets reduce to the previous RT jets in a separate
unit test; K-dependent higher derivatives are retained away from RT.

The coarse order12,w=.04 balance error2.471e-5 exceeds the finest-grid
threshold2e-5; it is preserved as a coarse convergence sample, not
relabeled a passing fine calculation. Order18 improves to5.826e-9,
and order24 to3.002e-9. At w=.08 order18/24 volume changes by less
than3e-11 relative. Halving the potential-variation step from1e-3
to5e-4 changes the volume by2.254e-9 and reduces its balance residual
to8.126e-10, consistent with the finite-difference error scale.

Source24x48/radial16 to source32x64/radial24 changes the volume by
2.829e-6 relative while retaining3.069e-9 balance. Thus high precision
of the identity is NOT equal to source-quadrature accuracy of the
physical coefficients. Printed digits are retained for reproducibility,
not all certified. No separate radial/source error decomposition is
claimed for this combined refinement.

## Interpretation

The [argument](holographic_bulk_total_balance_argument_20261013.md)
derives E1[h_part]=h_part/2, T_B=Lie_K h_part/(16pi), the fixed-covariant
potential variation and all induced boundary signs. Internal analytic
reviewer Planck independently confirmed these. Review completed and agent
closed; all production, test and replay sessions terminated normally.
Read-only review; no reviewer numerics or external validation.

The lower w is a geometric excision of the regulator-removed metric
family. It is NOT the original preparation wall zeta and does not solve
the finite-heat source/reference problem. The completion cutoff is1 on
the tested domain; its transition outside that domain is not erased
from global calculations. This is a bare-EH sourced gauge identity,
not equality of physical entropy between independently selected states.

Next derive endpoint-exhaustion bounds and test the common w->0 limit
of this assembled balance, retaining the source integrals. Then connect
the result to the full matter/surface functional and physical mixed
inverse with Euclidean source/reference contacts fixed. The interacting
state dictionary, selected physical modular diagram and complete order-G
entropy are not completed by these finite-domain checks.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_total_balance.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_total_balance.py -v
```
