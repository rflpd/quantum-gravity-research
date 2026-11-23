# Original Finite Contour and Its Projector Flux

October 9, 2026. This batch constructs the actual cap-convolved tensor
on the finite original contour and independently applies its differential
operator. It does not replace the cap response by its initial descendant
representative. Full entropy reconstruction remains active and incomplete.

## Calculation and Scope

Let A0=int_cap U_W:H[F], Q0=L A0, L=-Box_tensor-2, and C=H[q_A].
The complete corrected TT kernel, actual reflected preparation, and
unchanged compact causal probe are used. The finite cap is the previously
frozen `holographic_bulk_fold.CAP`; the fold is the previous compact box
T in [0,.12], r in [1.8,2.1], Y in [.4,.6]. This is not an exhausted
contour or the final modular source.

All six cap faces are retained, including complex endpoint gradients and
the time-face Wick factor. Three separate cap-volume checks agree with
the cap-boundary representation to 1.33e-7 relative or better. The actual
operator Q0 is computed from independent observation derivatives of A0,
not from a desired integral residual. Its step dependence, metric control
and known descendant eigenfield are tested. The probe uses analytic
scalar third jets transformed as a rank-three covariant derivative.

The reviewed finite identity is

```text
I_volume = integral_fold A0:C,
I_U = integral_boundary(fold) A0^{ab} partial_b q_A dSigma_a,
I_W = integral_boundary(fold) W^a(A0,C) dSigma_a,
I_Q = integral_boundary(fold) Q0^{ab} partial_b q_A dSigma_a,
W=32piG omega_P,        I_volume=I_U=I_W+I_Q.
```

The full five-term Einstein P current is directly evaluated. Each of the
six fold faces is stored for U, W and Q separately. The canonical
unit-composite insertion placement on THESE FINITE REGIONS is
D_EL/G=-9 I_volume/(64pi). The prepared state variation reverses its sign.
No entropy modular weight, cutoff removal or physical surface term has
been applied. Equation (6) is not the original two-leg equation (3):
the latter's other projector/source and finite initial mismatch remain.

## Original Production Report

The [protocol](holographic_bulk_projector_pairing_protocol_20261009.md),
[implementation](../scripts/holographic_bulk_projector_pairing.py), and
[frozen report](../data/derived/holographic-bulk-projector-pairing-v1/report.json)
retain six production configurations and all coarse failures.

The report passes EIGHT of ten gates. Original Stokes comparison passes;
Green closure and aggregate quadrature refinements FAIL. Finest values
are shown as real parts, with full complex values retained in the report:

| Quantity | Value |
| --- | ---: |
| I_volume | -0.00048200375827437683 |
| I_U | -0.000482003803023739 |
| I_W, unqualified integral | -0.000003938044011480429 |
| I_Q | -0.00047752838703406063 |
| Volume/U-face relative error | 9.284026778825258e-8 |
| U/(W+Q) relative discrepancy | 0.0011148708263895297 |
| Finite-region D_EL/G | 0.00002157561020200447 |

The last number is a finite-region insertion integral, NOT a selected
entropy coefficient. Numerical refinements are not certified rounding
error bounds. The small Stokes error does not qualify the failed current
integration. The original `projector_required` gate is an amplitude test;
its passing alone does not establish significance against unresolved
integration errors. That comparison is made separately in the followup.

The absolute sum of the six current-face contributions is .2865972323,
whereas their signed sum is about -3.94e-6. This severe cancellation makes
per-face convergence essential. Relative to the common exchange scale,
fold refinement changes the aggregate by .00556379 and the grouped
source refinement by .08352147; cap and step changes are 4.20e-6 and
1.57e-8. In particular increasing probe256/prepared64 to probe384/prepared96
reduces Green error from .08463636 to .00111489. This motivates an
independent probe refinement, not an assumed physical cancellation.

## Supplemental Pointwise Diagnostic

At (T,r,Y)=(.06,1.95,.5), cap orders8/14, prepared64, A-step .002,
probe256, the independent operator gives
A0:C-Q0:C=.00517482248046035-3.769333017093276e-9 i.
Fourth-order coordinate differentiation of r W^a, divided by r, gives:

| Divergence step | Relative difference |
| --- | ---: |
| .001 | 3.008516709095864 |
| .0005 | .18808435616790675 |
| .00025 | .011754585244366171 |
| .000125 | .0007360111129657039 |
| .0000625 | .00007242697013700095 |

The final value is .005174449034568873+2.8022842229358147e-8 i.
All failures in this diagnostic are retained. The approximately
fourth-order reduction followed by roundoff sensitivity supports the
local identity, not integrated Green closure or a continuum-source bound.
These are separate terminal diagnostic runs, not rows inserted into the
frozen production report. Reproduce them with `operator_jet`,
`probe_jet`, and `green_current` at the displayed coordinates and orders,
differentiating each coordinate component of r W by the five-point rule.

## Independent Probe Followup

The [followup protocol](holographic_bulk_projector_source_protocol_20261009.md)
holds the preparation, cap and derivative stencil fixed. It regenerates
cap-field caches in memory, then varies only the probe source rule and
checks each face, not just its sum. Full replay regenerates those caches;
no operator value is inferred by subtracting a target. The frozen
[source report](../data/derived/holographic-bulk-projector-source-v1/report.json)
passes SIX of seven gates. At fold28/probe1024 it has Stokes error
9.22622522304098e-8 and Green error 1.7070376816401614e-6. The maximum
individual-face probe768-to1024 change is 4.617408768096129e-9 on the
exchange scale. The cached probe384 row exactly reproduces every old
face and aggregate, confirming the cache did not change the computation.

The fold20-to28 comparison still FAILS: aggregate change .00072808873,
maximum face change .00092276734 against1e-4. That failure is retained.
I_Q remains -.00047752838703276083 and its magnitude is .99071498 times
the exchange scale, exceeding ten times all discrepancies observed in
this experiment. This is not a claim that 99% of physical entropy comes
from a projector; it is a ratio in this specified finite kernel test.
The current sum is now -4.474593188755899e-6, while its absolute face sum
is .28659729696. Grouped preparation/cap checks are not separate rigorous
continuum bounds.

The [final bounded spatial control](holographic_bulk_projector_spatial_protocol_20261009.md)
uses fold40 with probe1024 and1536, without changing a physical region or
threshold. Its frozen report passes ALL SIX gates. At fold40/probe1536,
I_volume=-.0004820038028631861, I_W=-4.474549510432788e-6 and
I_Q=-.00047752840610355515 (real parts). Stokes error is3.30984517e-10;
Green error is1.75743486e-6. Fold28-to40 aggregate change is9.19394e-8
and maximum individual-face change2.37383227e-5, below1e-4. Independent
probe1024-to1536 maximum face change is1.22682131e-10. The projector
fraction .99071502 exceeds ten times the largest observed discrepancy.
These are finite-test convergence checks, not rigorous continuum bounds.
The earlier 8/10 and6/7 reports remain failed as originally frozen.
The final spatial full replay is terminal: every saved field matches,
all six gates pass again, and the process exits0.

## Review and Verification

The [internal review](holographic_bulk_projector_pairing_review_20261009.md)
checks the tensor operator, contractions, frame transformation and action
factors independently. Internal review is not external validation or
novelty certification. All23 provenance entries across the three reports
match their current files (11 original,6 source,6 spatial).

The initial full regression ran 437 tests in 462.624s: 436 pass, with the
preserved `UnprojectedWardTests.test_finite_actual_pairing` failure only
(2.111996489884138e-05 against1e-7). All five new original tests passed.
Two additional cache/per-face tests pass separately. The expanded full
regression is now terminal: 439 tests in402.242s, 438 pass and the same
single preserved coarse Ward failure. All seven new tests pass. Fresh
original full replay is terminal and reproduces the saved8/10 gates;
exit1 reflects retained scientific failures, not a replay mismatch.
Source full replay is also terminal and matches its saved6/7 gates;
its exit1 retains the fold20-to28 failure. Spatial full replay matches
all saved fields, passes6/6 gates and exits0. All batch computation is
terminal; no cached cap fields were reused across production and replay.
The completed bounded review was read and its agent closed. It confirms
finite equation6 at the declared tolerance, not equation3 or full entropy.
Review SHA256: d6cf0bc57c42ed46f4d403282aa94a373b450141edae081e4fc3b15928a06bd6.

```text
data/derived/holographic-bulk-projector-pairing-v1/report.json
205998d872d872c6849dbccd4beea3856578707afd70bd659e24422e84134b90
data/derived/holographic-bulk-projector-source-v1/report.json
f8525e65eaa60a738dc50b18fe75d97c01002981b46e4ff0b38eea35b9575eba
data/derived/holographic-bulk-projector-spatial-v1/report.json
83b1cdd9412a0cd84134bedd8bcf8a07f84c4debe0796242168f409de75b200d
```

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_projector_pairing.py --verify --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_projector_source.py --verify --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_projector_spatial.py --verify --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

Successful replay of a failed report still exits nonzero for its retained
scientific gate failures. It is not a replay mismatch or an all-pass report.
No removed-cutoff original diagram, other advanced projector defect,
physical covariance identification, selected entropy plus surface term,
complete matter/reference/counterterm ledger, demonstrated state map or
unfitted full replica comparison has been established. Goal ACTIVE.
Next use the [original two-leg source/contact plan](holographic_bulk_original_two_leg_next_20261009.md),
following the passed final spatial-control decision above.
