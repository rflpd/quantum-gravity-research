# Continuum Conditional Normalization Cannot Be Dropped

After the Q1024 component refinements, this turn resolves the source
response into its conditional cap-normalization term and combined join
term for the same prescribed reflection-even metric variation.
The image-method derivation and restrictions are recorded in the
[argument](holographic_bulk_cap_continuum_sewing_argument_20261014.md).

| Channel | Base | Jointly finer momenta |
| --- | ---: | ---: |
| Full response R | 3.543529803829997e-5 | 3.543529841054756e-5 |
| Conditional response R_D | -2.640764936595358e-4 | -2.6407649365943454e-4 |
| Combined join response | 2.995117916978359e-4 | 2.995117920699814e-4 |

The independently assembled covariance matrices reconstruct within
6.681e-15 relative; response reconstruction within2.353e-15.
Relative base-to-fine changes are1.05050e-8,3.83472e-13,1.24251e-9
for full, conditional and combined join channels. Full responses agree
with the preceding component audit. All four planned gates pass.

The two large terms have opposite signs. Omitting the conditional
normalization leaves a response8.45236 times the full response for
this probe. This is an omission test, not a claim of an unknown physical
effect or novel literature result. The conditional term can cancel when
normalizing matter at fixed geometry, but cannot be discarded before
varying the coupled gravitational preparation under this prescription.

## Source-Linear Action Ledger

Under the declared fixed source/reference, multiply each response by
-1/sqrt(2) to obtain its lambda*epsilon coefficient in log Zrel_fp:

    full:        -2.505653953624827e-5,
    conditional: +1.8673027941862409e-4,
    join:        -2.1178681895487244e-4.

This is a metric derivative of a source-linear scalar functional. The
prescribed metric is off shell. These numbers are not the frozen
G*lambda^2 entropy coefficients and must not be compared or fitted to
them. R_join combines Tr(C_slice delta Q)+Tr(Q delta C_slice) with
TWO-CAP Q; it separates neither term and is not gravitational momentum.

## Bounds and Verification

Bernoulli independently verified the reflection/odd-extension formula,
the two-cap factors, finite-part scope and source-linear sign. For
g=f_minus-f_plus, disjoint support before momentum projection gives
||g||^2=2||f_minus||^2 and ||g'||^2=2||f_minus'||^2. The factor two is
absorbed by M_both=2Mket. Thus the same certified omitted q-tail bound
B=2.5014710721151294e-8 applies to the conditional response, and2B
applies to the join difference by the triangle inequality. These bounds
refer to exact continuum integrals, not total numerical error. Projected
tails need not have disjoint support. Use original smooth sources.

Two new algebra/normalization tests pass, including pure-real and
pure-imaginary controls that would detect an extra cap factor or an
incorrect positivity assumption for the joined channel. No full-suite
claim. The report contains57 provenance entries.
Production and full replay exit0, matching all values and provenance.
All owned jobs are terminal; Bernoulli review is closed. Internal AI
review is not external expert validation or an established novelty claim.

```
env OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python3 scripts/holographic_bulk_cap_continuum_sewing.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_continuum_sewing.py
```

Report: data/derived/holographic-bulk-cap-continuum-sewing-v1/report.json
SHA256: e95f02130c1e796fe4eff26597248dacede74f2ce71e4df47863c222db24d38e

## Next Physical Task

Promote the scalar sewing algebra to a source-linear coupled cap
wavefunctional for arbitrary induced time-join metric and scalar data.
Keep c_D-reference and the quadratic join kernel Q before gravitational
variation; retain measures, normals, lapse and shift. Derive the
canonical join variation from the same gravity-plus-matter action,
including constraints and contour orientation. Independently compare
the selected Cauchy data to the candidate metric family, rather than
identifying it from this single off-shell probe or reflection symmetry.

No full physical state selection, modular surface term, QES displacement,
missing matter or full entropy coefficient has been established. The
full original goal remains ACTIVE.
