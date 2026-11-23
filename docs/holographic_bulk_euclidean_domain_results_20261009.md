# Euclidean Physical-Domain Audit: Results

October9,2026. A conditional uniqueness proof and an explicit source-domain
obstruction, not a completed physical mixed correlator or entropy result.
All original full-goal requirements remain ACTIVE.

## What Changes the Next Action

The [argument](holographic_bulk_euclidean_domain_argument_20261009.md)
shows that a globally H1, tracefree TT difference solving the full
homogeneous Euclidean equation Lb=0 is zero. The positive quadratic form
has lower bound ||b||^2, with every finite-region boundary term retained.
This makes a direct Euclidean mixed-response identification a concrete
alternative to assuming a physical interpretation of the full TT inverse.

The actual source leg cannot itself be put in that zero-source domain:
its norm has a positive log divergence, coefficient
pi^2/8 times int(Delta J)^2 for HF_J. This coefficient is nonzero for
every nonzero smooth compact plane source, including our preparation.
This is a mathematical domain obstruction, not a divergent physical
entropy or evidence against the underlying theory. It requires a
source-dependent subtraction or affine class before applying uniqueness.

A leading conformal prescription excludes the illustrated scale-dependent
TQ contact by rotation and scaling. This narrows one ambiguity without
proving that all renormalized source, constraint and boundary data match.
The next calculation must derive those data from the actual source
prescription. Do not assume membership in the desired affine class.

## Verification

[Report](../data/derived/holographic-bulk-euclidean-domain-v1/report.json)
SHA256: `86c77472dd7056788a3a51f32c2416ef987d62ba4bca38402309246f8bccc298`.

- Five gates pass: curvature, explicit-connection mode identities,
  finite boundary balance, source recurrence/tensor leading coefficient,
  and independent Fourier/Bessel asymptotics.
- Finite-boundary checks are exact symbolic equalities, not fits.
- Nine Bessel samples give maximum normalized remainder
  7.3260859675e-4 against the predeclared .01 threshold. These are
  coefficient controls, not global remainder bounds.
- Five new unit tests and seven source-field/replay dependency tests pass.
  Full bulk suite not rerun; the previously preserved coarse Ward failure
  remains. No old report or production script changed.
- Full fresh production replay terminates exit0 and matches all six
  immediate provenance hashes as well as all symbolic/numerical entries.

During development SymPy could not take a radial limit with unevaluated
mixed boundary derivatives. Unit tests and an attempted production run
terminated with that implementation error before any report was written.
Replacing those z-independent boundary jets by symbolic Dummies during
the limit fixed the representation problem; no physics criterion changed.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_euclidean_domain.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_euclidean_domain.py
```

## Bounded Review

Internal reviewer01a11ffe-0aa7-7532-a786-1b53174804fe independently
checked the curvature signs, boundary formula, log coefficient, source
classification and conformal contact exclusion. It reconstructed the
saved boundary arithmetic, checked all six provenance entries and found
no blocking implementation issue. It accepted the extension through the
full tracefree H1 form, without assuming a compact-TT-core density result.
The final review explicitly limits the conclusion to conditional
uniqueness; physical matching and existence are not proved.
Its last message still called full replay parent-pending. The parent
separately observed the completed full replay exit0 before closing this
batch. Internal agent review is not external expert review.

The [source receipts](holographic_bulk_euclidean_domain_sources_20261009.md)
document a narrow primary-literature background check, not a novelty audit.
Next: [renormalized Euclidean source boundary match](holographic_bulk_euclidean_source_next_20261009.md).
