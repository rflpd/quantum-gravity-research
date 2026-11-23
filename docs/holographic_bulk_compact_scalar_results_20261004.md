# Compact Endpoint and Cancellation Results

October 4, 2026. The full reconstruction goal remains ACTIVE and incomplete.
This batch closes the compact scalar endpoint estimate and establishes an
exact cancellation for a precisely restricted, ordered bulk functional.
It also repairs the previously unqualified radial-face quadrature. The
zero is NOT a physical-diagram, entropy, new-physics or unification result.

## Decisive Analytic Result

The [finalized independent review](holographic_bulk_compact_scalar_review_20261004.md)
proves uniform finite jets of the externally smeared Wightman scalar on
both banks, jointly in depth squared, contour width and transverse position.
Its explicit Cauchy subtraction controls regulator-dependent amplitudes;
five source derivatives suffice for the second jets used in H. The exact
Rindler coordinate displacement and source weight are retained. Together
with the actual preparation's gap and transverse bounds, this removes the
cap-width regulator from the ordered compact functional.

A further Ward calculation gives a stronger conclusion. Put

```text
I_0 = integral_E0 H_E[F]:H_E[P_j] dV_E,
B_HF = integral_Sigma0 r dr dY H_L[F]^{tb} partial_b q_A.
```

H[F] is trace-free and divergence-free in the open cap. Its contraction
with H[P_j] is therefore a divergence. All spatial faces vanish by the
proved bounds. The retained cap faces have the full derivative jump
`P_upper-P_lower=i q_A`, including Lorentzian time derivatives and the
raising-index Wick factors. Their contribution is `-B_HF`, not zero:

```text
I_0 = -B_HF,
D_0^LF = -I_0-B_HF = 0.
```

The result uses the actual smooth continuum preparation, compact smooth
positive-time external source, exact advanced response, the frozen
complete TT inverse/contact scheme, and the specified order of limits.
It does not follow from fitting two numerical values. No boundary term
was deleted. Independent symbolic normal-Hessian and actual-source
nonzero local flux/jump tests supplement the analytic audit.

The review was performed by a separate agent and inspected by the parent;
this is project verification, not external expert validation. Novelty is
not established. The original six-dimensional common-regulator limit,
the actual modular weights/endpieces, physical surface term and full
same-order sum remain unresolved.

## Scalar Numerical Controls

The [scalar protocol](holographic_bulk_compact_scalar_protocol_20261004.md)
uses the same compact external source as the preceding batch. The new
implementation factors the time denominator into its two poles, moves
higher powers onto compact source derivatives, and evaluates a subtracted
Cauchy integral with separate branch-preserving logarithms. Near zero
root it uses the unsplit regular denominator. No fundamental matter
field or prepared state was changed.

The [qualified report](../data/derived/holographic-bulk-compact-scalar-v2/report.json)
passes all 10 gates and full replay. A 45-digit UNSPLIT integral independently
checks all six time-integral jets. At panel order96 its worst tested norm
discrepancy is about4.50e-13; a 55-digit rerun is consistent. Panel order32
fails at about6.80e-4 and1.19e-3, and those failures are retained.

The first spatial-source rule also failed at the off-center point x=1.2:
order192-to384 changed the jet by1.0044 in relative norm, despite a tiny
scalar-equation residual. The [v1 report](../data/derived/holographic-bulk-compact-scalar-v1/report.json)
and its exact script/test snapshots are preserved. The residual checks
an algebraic relation and cannot by itself certify either quadrature.

Version2 aligns spatial panels with the mapped temporal-source endpoints,
interior panels and the regular/pole representation switch. Source order
now means Gauss order PER PANEL, not the old global node count. Independent
source refinement reduces the off-center change to4.18e-9; the other source
and panel changes are at most1.05e-13. None of the physics thresholds was
relaxed. The exact advanced value, gradient and Hessian reconstructed from
the bank discontinuity agree with the independent future-root method to
about1.01e-14. At the symmetric endpoint, the expected antisymmetry gives
a purely imaginary field coefficient, approximately `-2.3330573744136i`.
These coefficients are intermediate auxiliary-field values, not observables.

## Radial Face Repair

The [new radial argument](holographic_bulk_compact_radial_argument_20261004.md)
derives an exact source-centered coordinate map on the SAME fixed-radial
surface. Source time, source position and light-cone angle replace the
poorly resolved original grid; the positive outer orientation, exact
Jacobian and spatial bump weight are independently checked. No target
normalization is fitted.

The [radial report](../data/derived/holographic-bulk-compact-radial-v1/report.json)
passes all six gates at R=8,16,32,64. Maximum norm and component refinement
changes are6.07e-10 and1.03e-9. Parent fresh replay passes. The difference
from the unfitted asymptotic target is still3.91% at R32 and2.07% at R64;
these are finite-cutoff differences, not quadrature error bars or a fitted
infinite-radius answer.

Separate parent 55-digit full-flux tests differentiate both the invariant
kernel and the per-source delta-root scalar independently. Two local
norm errors are8.49e-11 at R32 and2.88e-9 at R64; the largest component
error is5.33e-9. Thus the tiny quadrature changes must not be presented as
a bound on total arithmetic error. Both remain below the declared test
thresholds. The old unqualified ordinary-grid results are retained.

## Reproduction and Receipts

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_scalar.py --verify --workers 8
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_radial.py --verify data/derived/holographic-bulk-compact-radial-v1/report.json --workers 8
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_compact*py'
```

The old scalar v1 logical implementation/test paths resolve to its
same-directory `source_snapshot.py` and `tests_snapshot.py` when auditing
superseded provenance. Current v2 and radial-v1 inputs remain frozen.
The radial dry-run and frozen report need not be byte-identical because
of documented floating-point roundoff; native types, strict metadata and
the unchanged replay tolerance policy pass on fresh computation.

Final verification: 284 bulk regression tests pass, including 42 compact
tests (counts are not additive). Both current numerical reports pass
parent fresh replay. All parent sessions are terminal; the scalar reviewer
and radial implementer are finalized and closed. Thirty current input
receipts and the superseded scalar script/test snapshots match their hashes.
The old 548-test broader checkpoint is historical, not a fresh full run here.

```text
scalar-v2 SHA256 5c7ef63af713a07e3202962da2b67b916380bccde9900d7bed8a94724bf943c3
radial-v1 SHA256 e56690ebc304c324b05debfcd8d0dfcd6e191eb06a4e4a9b5136b80ac7e3b884
scalar-review SHA256 90992105b79226bee293f1f91de09af620a3bb0134863c8a952b95b1b341b8aa
```

## Research Decision

Do not spend further batches searching for a nonzero value of THIS
ordered compact bulk-only functional: the audited argument says it is zero.
The next work is the [physical-identification audit](holographic_bulk_compact_zero_decision_20261004.md),
not a changed source, a fitted normalization or an immediate missing-matter
calculation. Keep the original state dictionary, same-order ledger,
feasibility challenge and complete unfitted comparison requirements intact.
