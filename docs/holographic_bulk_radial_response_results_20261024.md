# Radial response reconstruction: results

Date: 2026-10-24. Numerical work and both analytic model reviews are complete.
The full application objective remains
active and incomplete. The preceding goal turn was progress: it closed
the regulated-source/Gaussian batch and corrected the authoritative handoffs.
This batch tests a route to evaluating the original common Euclidean
response, not a replacement scalar state or an entropy fit.

## What the proposed construction changes

The full Einstein component reduction permits a radial solution from the
spatial stress, but its boundary metric is generally nonzero. The
[construction](holographic_bulk_radial_hilbert_next_20261024.md) supplies a
momentum-dependent coordinate correction, including its normal components,
to restore the specified boundary behaviour. The goal is a representative
in the same Hilbert class as the already selected Euclidean inverse.

The completed model reviews accept the construction in the original
fixed-regulator continuum domain and its equality to the selected inverse
modulo proper gauge. The conformal-boundary correction to its pairing is generally
nonzero. Using the sourced constraints, the
[symmetric reduction](holographic_bulk_radial_symmetric_form_20261024.md)
expresses that same completed Euclidean response through a double radial kernel
min(z,t)/max(z,t) plus one transverse Fourier boundary term. Two cumulative
sums evaluate the radial quadrature in linear work rather than quadratic
work per spatial point. This is an algorithmic reduction; no full-source
runtime improvement or full integrated scalar-source amplitude has been
measured in this batch.

## Completed numerical evidence

| Pilot | Scope | Checks | Time |
| --- | --- | --- | --- |
| [Conformal mode controls](../data/derived/holographic-bulk-radial-control-v1/report.json) | 27 ordered source pairs; two cutoff profiles; full connection variation | 12/12 pass | 11.334 s |
| [Original source constraints](../data/derived/holographic-bulk-radial-source-v1/report.json) | Two points, two radial resolutions; original preparation retained | 8/8 pass | 308.566 s, 4 workers |
| [Infrared controls](../data/derived/holographic-bulk-radial-infrared-v1/report.json) | 12 anisotropic mode cases and 2 Gaussian packet normalizations | 7/7 pass | 6.040 s |
| [Symmetric form](../data/derived/holographic-bulk-radial-symmetric-v1/report.json) | Exact analytic families and independent cumulative-sum comparison | 5/5 pass | 0.202 s |

The first pilot independently varies the background connection and Ricci
scalar. All six conformal/radial Einstein components and both full gauge
corrections have zero symbolic residual. Merely subtracting the boundary
metric or omitting the cutoff's normal components produces a nonzero
residual, as required by the negative controls. Completed mode pairings
match the known formulas within 2.33e-15 in the protocol's normalization;
reciprocity within 2.35e-15. The bare radial pairing alone differs by as
much as 0.948 in that normalization. These are complex Fourier densities,
not globally L2 plane sources.

The actual-source pilot reconstructs Tzz,Tzx,Tzy by integrating independent
spatial stress moments and their analytic Fourier derivatives. Inside the
preparation collar, at (0.06,0.1,0.4), relative agreement is 8.70e-7.
Omitting the preparation gives a 0.399 normalized discrepancy at that point.
Outside the collar, at (0.6,0.2,0.35), agreement is within 5.50e-13 and the
preparation vanishes. The original heat-peak-normalized source inversion
discrepancy is at most 3.14e-7. Radial orders12/20 agree much more closely
than the interior residual; this does not certify that residual as a total
error bar or identify all its sources. The source and Fourier discretizations
remain fixed in this pilot.

The infrared supplement exercises a genuine epsilon=O(1/p) coordinate
adjustment, absent from the conformal control. Its completed mode pairings
remain finite and agree within 1.35e-17; the global Gaussian packet
normalizations agree within 4.32e-19. Integrating the predicted mode density
checks its angular/Fourier normalization, not the global metric domain.

The symmetric-form pilot reproduces both analytic response families with
exactly zero symbolic residual. For two complex-array controls spanning
six decades in radius, cumulative evaluation agrees with direct dense
kernel multiplication within 3.83e-16 in the arrays and 2.39e-15 in their
pairings. Hermitian reciprocity agrees within 3.85e-15. Random arrays are
algorithm controls, not physical scalar sources.

## Review disposition

The [Hilbert-domain review](holographic_bulk_radial_hilbert_review_20261024.md)
derives the original source's L1 and Sobolev bounds, the radial moments,
all six equations and the completed metric's global H1 regularity. The
momentum-dependent cutoff cancels the 1/p singularity in the mixed metric.
It also proves that any H1 vacuum difference on complete H3 is generated
by a proper H2 gauge vector. Thus the new representative gives the same
conserved-source pairing as the selected trace-plus-TT inverse. No endpoint
estimate is left open within those fixed-regulator assumptions.

That review identifies two real failure modes for weaker cutoffs: a fixed
radial cutoff leaves a logarithmically divergent low-momentum mixed norm;
chi=exp(-s)(1+s) leaves a divergent lower-radial norm. The declared m=2,3
profiles avoid both. Their success is not a statement about all cutoffs.

The [boundary review](holographic_bulk_radial_boundary_review_20261024.md)
independently proves the planar/radial exhaustion, nonzero lower boundary
term, profile independence and both analytic source families. It derives
the symmetric form in two ways, including integration by parts in the
radial derivative form. Its condition that the representative be in H1
and equivalent modulo proper gauge is supplied by the separate Hilbert
review. Together they qualify the explicit form for the same original
Euclidean response, with all preparation regulators fixed.

The parent inspected both derivations. Both reviewers have completed and
been closed. These are separate model checks, not external human peer
review or a novelty assessment. Finite numerical controls are supporting
implementation evidence, not substitutes for the global proofs.

## Reproducibility and exclusions

All four numerical commands terminated with exit0. A closeout check matched
41 recorded input/output hash entries. The four output folders contain
13 JSONs totaling61628bytes. Report hashes:

```
control:   4b56f2d384429afd27e55970dd0133b78fc20277327efcc6be52c2cd590e3cc3
source:    a28994bbb4b762bd37cb9829074af8abad67b79ab70dd21b8a57a35fed854712
infrared:  0a985eff1f6470a63361d37e1009381e006dfff23754ceefcacd61b82b263b47
symmetric: 565bbf02d259546eefa93be21558adb95c7059e50580337d0e787ca1e5de1ac6
```

The completed review SHA256 values at closeout are
`3c7bb066d2dc077871da3cc8d224846e2897fc35c91eda8861c5433b2decbf93`
for the Hilbert-domain review and
`ce9722e745c06c93fd5485b73cc13c972bf358f7b46fb436e67d3679ba837388`
for the boundary review. All64 local links in the new/current records
checked at closeout resolve.

The exact protocols are preserved separately for
[conformal controls](holographic_bulk_radial_control_protocol_20261024.md),
[actual-source constraints](holographic_bulk_radial_source_protocol_20261024.md),
[infrared controls](holographic_bulk_radial_infrared_protocol_20261024.md)
and the [symmetric form](holographic_bulk_radial_symmetric_form_20261024.md).
Original frozen inputs and earlier failed runs are unchanged. No old dense
production was restarted.

Acceptance of this fixed-regulator Euclidean form does not determine the
metric-contracted C2/contact term, tadpole/counterterm completion, physical
Lorentzian contour, selected modular vertex placement or the paper's actual
volume AND surface. The new conformal-boundary term is not that modular
surface. Complete matter and gravitational entropy accounting, regulator
removal and the unfitted full comparison remain unfinished. No empirical
evidence, established novelty, full string embedding or unification follows.
