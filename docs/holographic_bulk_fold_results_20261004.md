# Finite Double-Fold Results

October 4, 2026. Goal ACTIVE. Read the [protocol](holographic_bulk_fold_protocol_20261004.md),
[argument](holographic_bulk_fold_argument_20261004.md), and
[saved report](../data/derived/holographic-bulk-fold-v1/report.json).
This is the first direct two-vertex volume/face check in the finite original
Rindler charts for this batch; it does not complete the selected diagram.

## Decision Changed

The direct six-dimensional cap/Lorentzian contraction and the sum over
all 36 four-dimensional face-pair integrals agree under independent
refinement, with the actual prepared compact source at the cap vertex.
The finite-regulator double-boundary reduction is now numerically tested
at both vertices, rather than inferred only from a one-vertex check.

The frozen configuration is explicitly finite: cap tau=.35 to2pi-.35,
r=1.4 to2.2, Y=-.5 to.5; Lorentzian t=0 to.4, r=1.3 to1.9,
Y=-.4 to.45. The boundary scalar point is(.8,.2), regulator .3.
The reported contraction has no32piG, diagram factor or source amplitude.

At spatial/Lorentzian order10 and cap-panel order18:

```text
Direct double volume:       .009791169254394156
All 36 directed face pairs: .009791170000254552
Relative difference:        7.6176846e-8
```

These are intermediate normalized integrals, not entropy coefficients.
The displayed digits identify the report; they are not certified precision.

## Refinements and Negative Tests

The direct-volume change from spatial order8 to10 at fixed cap order18
is2.5423e-5 relative; the boundary-sum change is3.6169e-6. At fixed spatial
order10, cap order14 to18 changes the volume by2.1171e-9 and the boundary
sum by3.8792e-11. All pass the predeclared1e-4 gate. The volume/face
agreement is tighter than the measured quadrature stability, so it must
not be used alone as a precision estimate.

Dropping the cap time faces produces an18.1054% discrepancy; dropping
the Lorentzian time faces produces36.2269%. Omitting the cap time Wick
factor produces25.6049%. These concrete negative controls reject a
face-free shortcut for this finite configuration.

Coarse rules(4,6) and(6,10) fail at8.08e-4 and8.40e-4. Rule(8,14)
passes volume/face agreement but fails refinement from the preceding
rule. All remain in the report. A separate initial reflection-test
expectation double-counted a time-index sign and was corrected by the
analytic identity; its wrong expression is retained as a negative test.
No production source, tensor normalization or tolerance was fitted.

## Analytic Audit and Concrete Obstruction

The [adversarial boundary challenge](holographic_bulk_boundary_challenge_20261004.md)
found no counterexample to the fixed-depth compact-test proof under its
specified inverse/bank assumptions. It identifies two important limits:
the original Rindler radial surface requires a graph-restriction estimate
with its tilted normal, and an arbitrary simultaneous contour/radial limit
of a truncated scalar response has the wrong contact.

The latter is independently checked here by integrating the two-bank
scalar after exact transverse reduction. For eta/z=.5,1,2, the remaining
contact fractions are respectively .3739009663,.1161165235,.01613008990.
They agree with `1-3 beta/2+beta^3/2`, beta=kappa/sqrt(1+kappa^2), to
better than1.1e-41 in the40-digit calculation. This is a smooth diagnostic
of the truncated prescription, not a certified error bound or a failure
of the complete contour with its endpoint terms.

## Verification and Remaining Work

All10 report gates, complete saved-report replay and8 focused unit tests
pass. Broad regression passes467 holographic,67 entropy and10 citation
tests. Four additional, independently coded geometric tests for the
Rindler graph then pass, for548 distinct tests in this checkpoint.
All parent calculation/test sessions are terminal. The implementation uses
sequential configurations, each with at most32 numerical worker processes
and single-threaded nested BLAS. Each of the36 face pairs is preserved.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_fold.py --verify --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_fold.py'
```

Report SHA256:
`87797a507d4e5ab961f9df0e0f7f2a8e1961bbd4f176be3eb2db8ab7cb18d247`.

Frozen challenge SHA256:
`580876c5f1843ccd3a69ecc9e6894272f83512abb0efd791fe78c1289c590b35`.

## Subsequent Compact Rindler Boundary Proof

The [finalized graph review](holographic_bulk_rindler_boundary_review_20261004.md)
proves the variable-cutoff lemma for a fixed interior observation and
fixed compact wedge tests, under the inherited corrected-kernel assumptions.
It constructs a common holomorphic strip before restricting the kernel,
checks transversality to both null surfaces, bounds the tangential tensor
component needed by the tilted normal, and controls radial Euler derivatives
of the scalar response. It does not substitute a graph into a fixed-depth
distributional bound.

In rho=1/r coordinates the scalar expansion includes the coordinate
displacement term:

```text
q_R=-pi j_R/(2rho)+(pi rho/8)(D_R+1)j_R+O(rho^3 log rho).
```

The original-region radial flux tends to the required boundary pairing
with O(rho(1+|log rho|)) control on these fixed compact tests. This closes
the local radial graph question, not the actual cap/observation integration.
The four persistent [geometric tests](../tests/test_holographic_bulk_rindler_boundary.py)
independently check the metric/volume map, normal density, complete tilted
tensor flux and subleading scalar wave-equation coefficient. They do not
certify the analytic distribution estimates. The reviewer is finalized
and closed; no external expert review or novelty claim is implied.

Frozen graph review SHA256:
`4e6bde07ffe6fbd209ba969fd68a9b3f72afc34bc78bdca69e27a74e044d536e`.
It was finalized after the numerical report and is NOT one of that report's
hashed inputs; its analytic result is a separate later checkpoint.

Next control the
remaining observation/cap endpoint and spatial exhaustions in the SAME
regulated fold. Do not substitute the full-Poincare mode control or the
present finite boxes for those limits. The complete modular integration,
surface term, same-order state/matter/counterterm/gravitational-entropy
ledger, independently challenged feasibility, and unfitted total comparison
remain open. No selected diagram, full-order-G or new-physics claim follows.
