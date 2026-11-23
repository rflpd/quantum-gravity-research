# Actual Prepared Bulk Field: Results

October 9, 2026. Technical reproduction and dictionary validation, not
novel physics. The full reconstruction objective remains ACTIVE.

## Outcome

The direct Rindler-source integral agrees with the independently
angular-integrated cylinder preparation for the field and all three
coordinate first derivatives at the three predeclared interior points.
Both reflected sources are included once; no normalization is fitted.
The separately evaluated causal-root modular convolution agrees with
2pi times the cylinder time derivative as well.

| Diagnostic | Maximum relative difference |
| --- | --- |
| Field, first derivatives and modular response vs cylinder | 2.97051869e-7 |
| Source-Y order80 to128, both tau rules | 3.41965672e-7 |
| Tau panel order20 to32, both Y rules | 1.69621767e-8 |
| Cylinder order96 to128 | 8.08963729e-15 |
| Shared-source root formula vs 2pi partial_t F | 3.79533042e-15 |

All six declared gates pass at tolerance1e-5 (reflection zero has an
absolute1e-12 threshold). At the time-zero control the time derivative
and modular response have magnitudes4.4663e-21 and6.0407e-20.
The observed remaining discrepancy is consistent with source-Y quadrature
dominating; these refinement differences are not rigorous error bounds.

[Report](../data/derived/holographic-bulk-source-field-v1/report.json)
SHA256: `643daf46ebf0bb0fe2d31a8e4fb62ab49161a9c552c8125325e517870984a225`.
The [protocol](holographic_bulk_source_field_protocol_20261009.md) was
written before production. Four new scientific tests and seven modular
dependency tests pass, as do three replay-wrapper tests:14 focused tests.
The full bulk suite was not rerun; its previously recorded coarse Ward
failure remains unresolved. All nine report provenance entries match.

## Replay Defect and Recovery

The original script's `--verify` recomputed the report but failed on a
tuple/list metadata mismatch at `configs`: JSON stores tuples as lists.
This is a verifier defect, not a failed physics gate. The frozen script
and report are retained unchanged, including the broken original flag.
The separate wrapper converts the fresh report through JSON before the
same strict verifier. It recomputes all integrations and does not alter
tolerances, numbers, gates or provenance. Its full replay completed with
exit0 and six passing gates. Tests reject numerical and provenance changes.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_source_field_replay.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_source_field*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_modular*.py'
```

The wrapper is outside the frozen production provenance. Supplemental
SHA256 receipts:

| File | SHA256 |
| --- | --- |
| scripts/holographic_bulk_source_field_replay.py | 0fadffaed25e2408ad15c9c41c0d4fbcd5c5449a3b36874513162e0d24d9365a |
| tests/test_holographic_bulk_source_field_replay.py | e32bd0b01c68bcf5c283b37ea5803ec7ccc582ffc0b531aee1bf7a836a24fa90 |
| scripts/holographic_report_replay.py | 701714d5b523c77f49a5fd12adccff6fd3de1e4203b7c5c7f26819623125464d |

## Interpretation and Next Decision

The leading preparation dictionary now reaches the actual bulk field and
first derivatives at the sampled points. Agreement of the two modular
formulas on the same source nodes tests algebra, not independent source
accuracy. Cylinder128 values are reconstructed in replay, not separately
stored in the report. Second derivatives, uniform source/horizon estimates,
interacting composite renormalization and the physical mixed metric
correlator are not established by this test.

Proceed to items2-3 of
[physical mixed response and boundary data](holographic_bulk_physical_mixed_next_20261009.md).
The particular candidate k H C_f must be selected by specified constrained
gravity boundary/initial/gauge data, not merely by satisfying an interior
equation. Previously proved initial data concern a specified inverse on
compact collars and cannot establish arbitrary off-slice equality. Retain
the actual prepared nonzero RT data and source contacts. Do not restart
settled scalar or compact-probe grids as a substitute for this question.

The source paper's archived section4.4, equations4.47-4.53, explicitly
keeps vertical contours before obtaining the QES boundary term. This
finite interior scalar check does not remove them. Matter/reference terms,
gauge cancellation and the state-matched unfitted replica comparison
remain required. No full entropy result, novelty or unification is claimed.

[Bounded review](holographic_bulk_source_field_review_20261009.md) is
complete and the reviewer is closed; all parent compute sessions terminal.
