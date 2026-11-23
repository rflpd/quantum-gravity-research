# Nonzero actual-source finite-map shape pairing

## Result

The TOTAL regulator-finite linearized gauge map has nonzero outward
normal displacement on the actual RT semicircle. Its integrated first
area variation tends to zero, but its contraction with the previously
verified leading canonical matter shape density is nonzero:

    integral s_N gamma_N dY = approximately -3.76267e-7 (G=1).

This is the geometric pairing for displacement +gamma. For the
compensating embedding displacement -gamma under metric change
+Lie_gamma g, its sign is reversed. It is not the physical QES
displacement, full matter entropy, full Einstein surface charge, or
published selected modular-Witten contribution. Do not add both signs
to the ledger as independent contributions.

## Reproducible evidence

Report: data/derived/holographic-bulk-finite-map-surface-v1/report.json
SHA256: 454ca8bd1709d271cf39781764613fa2726b5dcbcdc0eee382dbaf3a40d5e803.
All seven predeclared gates and three focused tests pass. Fresh full
replay and four declared input hashes match. No failure
in this batch and no full-project test claim.

At Y=0, gamma_N=.000716056227684071 and
s_N=-.0003508824536529156. The largest finest finite-difference error
in the metric-versus-vector area identity is9.705e-13 absolute.

| Endpoint range L | Integrated first area variation | Geometric shape pairing |
| --- | ---: | ---: |
| 2 | -2.492335841616866e-4 | -3.762251447903825e-7 |
| 4 | -7.776466351232077e-7 | -3.762666997075239e-7 |
| 6 | -1.936050638898988e-9 | -3.762666997140801e-7 |
| 8 | -4.682424989483486e-12 | -3.762666997224848e-7 |

At L=8 the independently evaluated endpoint difference is
-4.799374845475354e-12; quadrature cancellation leaves1.170e-13
absolute mismatch. Do not interpret the tiny integrated area value
as relative accuracy of the endpoint residual or a quadratic charge.

Relative shape-pair changes: radial24/40 is1.222e-15,
source64x128/96x192 is6.395e-14, surface64/96 is5.361e-7.
The last limits the accuracy supported by the predeclared refinement
test; printed floating-point digits are not all certified. L6-to8
variation is about2.24e-11 relative. Analytic source-separation bounds
give exponential tails, but not a numerical tail-error constant here.

## Interpretation and continuation

The [argument](holographic_bulk_finite_map_surface_argument_20261013.md)
derives the cancellation-free lower radial integrals, projection signs,
endpoint falloffs and the geometric-versus-compensating displacement
distinction. The chosen boundary-vector cutoff is1 near all of RT;
global transition components have not been discarded.

Internal read-only reviewer Aristotle independently confirmed those
identities and qualifications. Reviewer completed and was closed;
production, tests and replay all terminated normally. No reviewer
numerics or external review.
The result establishes a contribution that a subsequent full gauge
transformation must account for; it does not demonstrate a physical
entropy shift between two independently identified states.

Next compute the needed even time/normal jets and the Einstein surface
form for THIS total vector, with the embedding change retained. The old
charge for a different vector cannot be substituted. Continue matching
Euclidean source/reference contacts and physical mixed-inverse data.
The full order-G objective remains active and incomplete.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_finite_map_surface.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_finite_map_surface.py -v
```
