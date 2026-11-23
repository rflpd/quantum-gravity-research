# Radial Wall Removed at Fixed Lateral Box

The preceding turn established substantial boundary dependence and a
well-defined fixed-box weighted form. This turn removes the radial wall
directly, without fitting a correction to the earlier responses.

Keep L=3,T=4,ell=.16. The decaying solution is P_E=exp(-Ez).
Its R=10 integrated response at the base resolution is
4.7293438295514346e-5. It remains a fixed-source relative covariance
derivative, before the source-action prefactor, not entropy.

| Calculation | Response |
| --- | ---: |
| Dirichlet wall Z=3 | 4.4120207442905096e-5 |
| Dirichlet wall Z=6 | 4.721978063991577e-5 |
| Dirichlet wall Z=10 | 4.7293007984966884e-5 |
| Decaying solution, integrate to R=8 | 4.729343829548539e-5 |
| Decaying solution, integrate to R=10 | 4.7293438295514346e-5 |
| Decaying, radial order256 | 4.729343829539246e-5 |
| Decaying, x modes76 | 4.729343829634514e-5 |
| Decaying, y modes160 | 4.729390240580033e-5 |

All five planned empirical gates pass at0.001. Relative changes:
wall10 9.09874e-6, radius6.12288e-13, radial quadrature2.57716e-12,
x1.75668e-11, y9.81342e-6. These are not certified total error bars.
Source and projection quadratures were not independently refined again
for this new radial kernel; previous checks apply to the finite-wall run.

## Analytic Tail Versus Numerical Error

The protocol derives a mode-independent weighted-form tail using
(Ez)^2 exp(-2Ez)<=exp(-2), Parseval, and the Gaussian radial envelope.
With the conservative exact-source mass bound, the omitted absolute
response tail is bounded by 1.68038e-24 atR=8 and4.82487e-40 atR=10.
This bounds the exact source's integration tail, not numerical source
projection or quadrature errors. The observed R=8 versus10 difference
is far larger than the tail bound and is therefore numerical, not an
observed physical tail of that size.

## Verification

Production and full replay exit0; ten provenance hashes match.
Nine focused DN tests pass. No full-suite claim is made.

Independent Archimedes review checked the decaying factor, tail algebra,
both-cap source normalization, report sums and numerical limitations,
finding no concrete error. The review referred to eleven hashes; direct
inspection confirms ten provenance entries (the report has its own
separate SHA256 below). All owned jobs are terminal and reviewer closed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_radial.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Report: data/derived/holographic-bulk-cap-join-dn-radial-v1/report.json
SHA256: 10ca735da6e1393c6fdca00c276f483ea8023e3dd16494280bede36f491b442f

## Remaining Physical Scope

The lateral walls remain. Next use the decaying kernel while enlarging
L and T independently, with mode counts scaled to retain physical
resolution and separate refinement checks in the enlarged domains.
The analytic radial tail bound is uniform in tangential energies and
therefore remains valid as the lowest mode decreases. This does not
prove lateral-domain convergence or control its numerical quadratures.

No heat-source metric derivative is induced by this specific g0-fixed
probe. Generic gravitational join/source/reference terms remain in the
full ledger, as do state matching, the selected modular surface term,
QES displacement and the missing matter contribution. Goal ACTIVE.
