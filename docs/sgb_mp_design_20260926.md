# Arbitrary-Precision Design Stages

## Question and controls

The extended-contraction audit showed a significant discrepancy between
the emitted solver rows and their reassociated equations. This batch asks
whether map multiplication, normalization, or final solution division
dominates that discrepancy, with the captured fit held fixed.

At each of13captured training points, select the component with largest
previous assembly discrepancy. Add component0 at the first, middle and
last captured controls. The union contains16scalar rows. The selection
does not alter training or fit weights.

For each row, form the complete1592-to1543 map product at80 and100digits.
All60-significant-digit product strings agree; all40-digit signed stage
results agree. Sixteen workers run independent row audits.
Full audit replay passes, including product fingerprints and signed stages.

## Counterfactual stages

1. Evaluate the actual saved solver row and rhs against the captured
   solution, at arbitrary precision, then undo component normalization.
2. Replace the map product by its correctly rounded arbitrary-precision
   value, retaining the original binary64 scaling and normalization order.
3. Evaluate scaling/column normalization/rhs arithmetic at arbitrary
   precision, keeping the original solution and column scales.
4. Use the originally rounded alpha=solution/columns, matching the
   recovery-only variant. Check agreement with the70-digit recovered
   parameters without re-expanding or rounding those parameters.

Stage2 is a counterfactual reconstruction, not a captured original
intermediate. Stage differences are signed and telescope; their maxima
must not be added as if they occurred with matching signs/components.

## Result

| Maximum over selected rows | Magnitude |
| --- | --- |
| Map-product replacement contribution | 4.12564e-7 |
| Normalization/scaling contribution | 5.68724e-11 |
| Rounded alpha contribution | 3.02438e-11 |

The product effect is thousands of times larger than either later effect
on this sample. Worst product row: training index1816, component4,
x=.9987,u=.43604216581217475. Its signed emitted residual is-2.36958e-7;
product replacement gives+1.75606e-7. The remaining stages shift it to
+1.75645e-7. Thus the arithmetic change includes sign changes, not a
uniform reduction of every residual.

This confirms a direct design-product arithmetic contribution on the
selected rows. It does not establish errors on every training row, the
effect on a re-solved system, or that the cached local operators/basis
expansions are themselves sufficiently accurate.

## Next experiment

Build a separately retained design using extended-precision map products,
check prescribed rows against the arbitrary-precision calculation, and
round only at the explicit binary64 solver boundary. Retain the existing
physical weights, coverage and constraint subspace. Use accurate native
parameter recovery after the solve. Then run unchanged fit replay and
fresh exterior/horizon diagnostics. A better matrix product is not itself
proof of a better metric; the resulting fit may still fail convergence.

No refit occurred in this batch. No qualified metric or new physics.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_mp_design_audit.py --verify
```

Report: `data/derived/sgb-mp-design-audit-v1/report.json`. It retains all
signed stages, precision checks and product fingerprints, along with
source/input hashes. Original captured solve and prior failed outcomes
remain unchanged.
