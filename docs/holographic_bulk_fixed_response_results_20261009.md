# Actual Fixed Fold Response

October 9, 2026. Concrete progress toward the original two-leg calculation,
not its completion. The full reconstruction objective remains ACTIVE.

## Definition

The [prospective protocol](holographic_bulk_fixed_response_protocol_20261009.md)
and [implementation](../scripts/holographic_bulk_fixed_response.py) construct
R0=-int_D U_C^eps:H[q_A], R_f=(3G/sqrt(2))R0, on exactly the frozen
compact_pair.BOX. The complete geometry uses t_X-t_Y-i eps. For the real
source U_C^eps=-2 Im U_minus. Thus the implemented response has +2 Im
of the lower-bank integral. The source is not shifted or replaced by a
point approximation. The source volume uses its actual Hessian descendant;
the independent boundary sum uses its gradient on all six directed faces.

This is a fixed-fold response: no observation-dependent advanced time
window, no dropped endpoint or equal-time component. Stationarity makes
the full complex Killing-time shift compatible with the metric; shifting
only a scalar coefficient would not implement this tensor continuation.
At positive eps the bank difference is smooth but does not have exact
causal support. This batch does not take its distributional limit.

## Frozen Evidence

[Report](../data/derived/holographic-bulk-fixed-response-v1/report.json):
27 rows, three time locations at r=1.95,Y=.5, eps=.12,.08,.04 and source
integration orders12,20,28. The compact probe rule is fixed at1024.
All SIX prospective gates pass. This is not a separate probe-continuum
certification or a rigorous numerical error enclosure.

| Check | Largest observed error |
| --- | ---: |
| Finest source-volume / six-face agreement | 3.85771152e-7 |
| Volume order20 to28 change | 1.72162942e-5 |
| Observation trace / response norm | 8.16666963e-15 |
| Observation divergence / response norm | 2.53993603e-7 |
| L R0 stencil .002 to .001 change | 1.31460105e-6 |

All nine order12 source-Stokes comparisons fail1e-4, ranging from
.0002658755 to .0032166879. They remain in the report. Every order20
and28 comparison passes; no criterion or physical region was changed.
All six face tensors are saved separately, not just their sum.

The operator L R0 is evaluated by independent observation derivatives,
using the already reviewed covariant tensor Laplacian. It is not defined
by subtracting a target balance. At the central time .06, relative
differences between R0 and H[q_A] are .99864018,.99894468,.99944550 for
the three eps values. These off-initial-slice finite-box differences do
NOT contradict the ordered local Cauchy-limit theorem, and do not measure
an initial symplectic mismatch. Their use here is to avoid replacing the
original inverse-defined field by its limiting local representative.

## Verification

Four new focused tests pass, including an independent explicit raw-tensor
contraction check. Ten existing projector tests also pass. The entire
bulk suite was not rerun in this batch: the previous run was438/439 with
the preserved coarse Ward failure, not an all-pass baseline.
All nine report provenance entries match. Fresh full replay regenerates
all source nodes, matches the frozen report and passes6/6 gates (exit0).
The [bounded internal review](holographic_bulk_fixed_response_review_20261009.md)
is complete, read and its agent closed. No sign, contraction or finite
TT-continuation obstruction was found. It independently checked all27
boundary sums, refinements and stored operator comparisons. The reported
divergence cannot be reconstructed from saved JSON alone because the
first jets were not saved; full replay recomputes it. Future current
reports must retain those jets. All batch computations are terminal.

The reviewer independently found nonzero finite equal-time mixed-index
kernel components: U_C,tt;tr=-.2086145094,-.1229499957,-.04890683452 at
X=(.06,1.95,.5),Y=(.06,1.84,.43), for eps=.12,.08,.04. Even-time-index
sectors vanish at those points, but the full tensor does not. These
smooth finite-regulator values are not limiting distributional contacts.
Do not impose a canonical equal-time limit on the positive-eps kernel.

Review SHA256:
4cdd9035e6a02617dcaf2aebfb9d4cbee1f2e0865f209a9f65e9ed303edb66d2

Report SHA256:
88fa48419bcdd62e21b5abb6974ddbc2f0c07d3af7d9fedc46f7290046d797fc

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_fixed_response.py --verify --workers 16
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_fixed_response.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_projector*.py'
```

## Next Decisive Test

Use actual A0 and R0, Q_A=L A0 and Q_R=L R0, and integrate
div W(A0,R0)=A0:Q_R-R0:Q_A over a declared observation slab. Keep both
volume terms, all six observation faces, initial and terminal currents,
and independent source-rule controls on the slab nodes. No pointwise
operator test or source-side Stokes identity substitutes for this.
Refine integration over D and the compact probe-source rule separately
for both the field and its operator/first jets, and compare independently
differentiated volume and face routes. Step stability alone cannot bound
source integration error. Central TT checks are not whole-slab controls.
For M=kA0,R_f=kR0, the physical current is k^2/(32piG) times W;
the selected exchange remains -9G/(64pi) int_D A0:H[q_A]. The sourced
identity alone does not equate its initial current with that exchange.
Retain the terminal datum and original kernel defect, then calculate the
finite initial mismatch against kH[q_A] explicitly. Follow the broader
[two-leg plan](holographic_bulk_original_two_leg_next_20261009.md).

No causal-limit removal, selected entropy plus physical surface term,
physical covariance/operator identification, completed matter/reference
ledger, state dictionary, unfitted replica sum or novelty is established.
