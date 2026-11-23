# Regulated source continuity and response accounting: results

Date: 2026-10-24. This is partial progress in the existing scalar-AdS3
programme. The original application goal remains active and incomplete.
The approved broader research-direction comparison is also incomplete.
No new physical law, empirical discovery, full entropy result or established
novelty is claimed. The reviews below are separately prompted model checks,
not external human peer review.

## What has been established within the declared model

The [argument](holographic_bulk_regulated_coincidence_argument_20261024.md)
keeps the original capped heat functions, radial profile and metric-dependent
normal preparation operator. Polarizing the actual source functional gives
a conserved mixed-leg tensor including its preparation variation. For a
centered split of size a within a cap, the source has a global expansion
T_a=T_0+a^2 T_2+O(a^4) in the declared L2 norm, with fixed regulators.
This auxiliary split does not replace the opposite-cap physical source.

Using the previously qualified October15 inverse, the response obeys
||R(T)||_2 <= 16 pi |G| ||T||_2. Its Euclidean source pairing
B(T1,T2)=<T1,R(T2)> is reciprocal and bounded. The
[continuity review](holographic_bulk_regulated_coincidence_review_20261024.md)
accepts these statements. Consequently the fixed-regulator source does not
require the singular 1/a subtraction found in the earlier unregulated point
limit. This does not prescribe that unregulated limit or interchange it
with removal of the heat, cap or radial regulators.

The [gauge review](holographic_bulk_regulated_gauge_review_20261024.md)
accepts the stronger regularity needed for the specified gauge vector and
its geodesic-operator variation. The full conserved source has zero pairing
with that proper gauge variation; bulk and preparation contributions cancel.
A finite cut retains its boundary flux. Neither sector was shown numerically
to have a nonzero individual value. This cancellation does not remove the
published modular surface identity's stress-volume contribution.

The stationary Euclidean quadratic form gives I_stationary=-B(T,T)/4.
Its conformal sector is not a positive probability measure. Identifying
the formal Wick kernel D=2R on conserved probes does not establish a
physical Lorentzian or Schwinger-Keldysh covariance.

## Numerical evidence and retained failure

The [original protocol](holographic_bulk_regulated_coincidence_protocol_20261024.md)
checks the original source at three finite bulk points, two resolutions and
five centered splits. These are checks of source reconstruction and its
Taylor coefficients; no tensor inverse or integrated response was evaluated.

| Run | Outcome | Workers | Wall time |
| --- | --- | --- | --- |
| [Original v1](../data/derived/holographic-bulk-regulated-coincidence-v1/report.json) | 7/8 checks pass; source reconstruction fails | 6 | 9.875 s |
| [Source inversion diagnosis](../data/derived/holographic-bulk-regulated-source-inversion-v1/report.json) | Separates quadrature resolution and momentum cutoff errors | 12 | 0.895 s |
| [Separate refined v2](../data/derived/holographic-bulk-regulated-coincidence-v2/report.json) | All 8 original checks pass | 6 | 144.683 s |

The original maximum source-reconstruction discrepancy was 7.80308e-3
in the report's heat-peak normalization, above the unchanged 1e-5 limit.
Increasing quadrature order alone did not remove the momentum-tail error;
increasing the cutoff alone left a coarse quadrature floor. The
[separate refinement](holographic_bulk_regulated_coincidence_refinement_20261024.md)
increases both without changing the source, sample points, splits or gates.
Its maximum source discrepancy is 3.16514e-7 in the same normalization.
The diagonal comparison is 7.07347e-16, and the finest tensor and scalar
Taylor checks are respectively 4.56052e-6 and 3.75450e-6.

Between the two refined settings, total-source amplitudes change by
0.256%, 0.435% and 0.520% at the three points. These settings change
several discretizations together. Those differences are descriptive,
not a certified global error or an isolated source-quadrature estimate.
Finite Fourier sums sampled at these points do not themselves establish
a globally L2 numerical source on the infinite plane. The analytic theorem
applies to the ideal continuous source.

All three numerical commands are terminal; v1's exit1 and failed receipt
are preserved, as are the diagnostic and v2 exit0 outputs. No old dense
production was restarted in this batch.

## Gaussian accounting and the remaining second variation

The [Gaussian ledger](holographic_bulk_regulated_gaussian_ledger_20261024.md)
and [completed model review](holographic_bulk_regulated_gaussian_ledger_review_20261024.md)
establish the exact fixed-reference identity

```
<Q_b Q_c>_g = C_g(b,c)^2
             + [C_g(b,b)-C_0(b,b)][C_g(c,c)-C_0(c,c)]/2,
Q_b = [O_b^2-C_0(b,b)]/sqrt(2).
```

The full radially smeared background covariance is finite and positive,
including its radial contact. The complete first metric derivative is
C_1(b,c)[h]=-<T_bc,h>/sqrt(2). The resulting formal order-G response forms
have crossed coefficient B(T_bc,T_bc) and mean coefficient B(T_bb,T_cc)/2.
Their compact-source integrals are finite at fixed regulators; their values
have not been computed here.

The remaining C_0(b,c)<C_2(b,c)[h,h]> term includes propagator, preparation,
quadratic metric vertex and contact variations. Boundedness of R does not
make this contraction defined or finite. A metric one-point function of
order G also contributes 2C_0(b,c)C_1(b,c)[<h>]. These terms, quantum
counterterms and the fixed reference must be treated consistently. They
cannot be deleted by fixing an external scaling dimension or fitting the
known boundary entropy coefficient. The reviewed ledger hash is unchanged:
`91936c10caa1805729069e6e5a81c1dac580e434dcfeaba4b6fe3dffdb52cef0`.

## A possible cheaper calculation, not yet qualified

The separate [full FG component reduction](holographic_bulk_fg_einstein_reduction_20261024.md)
derives the radial evolution equations and both remaining constraints.
It shows why solving the spatial equations alone is insufficient and why
subtracting a boundary metric without its constraint completion can fail.
The actual preparation's normal stress remains necessary inside its collar.

The [prospective radial construction](holographic_bulk_radial_hilbert_next_20261024.md)
proposes a momentum-dependent boundary completion and a conformal-boundary
pairing correction. Its regularity, equivalence to the selected inverse and
boundary formula are unreviewed and uncomputed. No physical response or
speedup is established by that proposal. It is distinct from the earlier
shifted-wall construction and from the required modular surface charge.

## Reproducibility and remaining scope

A fresh closeout check matched all 47 recorded input/output hash entries
in the three reports. They contain 15 JSON files totaling 203808 bytes.
Report SHA256 values are:

```
v1:        001e40e2bcfa14e8a88a086f384452eb94d2ba1e55f85acb290c18dd714acae6
diagnosis: 54897b192266801454c6a52be7654afbe6c7409bdab9effb65cc16c018942eba
v2:        f4561c4b87df8d66f96337817876c7adbb7a98ddcb6f103e909985a19fd0262f
```

All assigned model reviewers have completed and been closed. The full
state dictionary, common regulator/contact prescription, physical contour,
actual selected modular volume AND surface, matter correction and unfitted
complete entropy comparison remain unfinished. See the
[decision](holographic_bulk_regulated_coincidence_decision_20261024.md).
