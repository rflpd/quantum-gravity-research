# Ideal horizontal-momentum strip omission bound

## Result

An independently reviewed interval calculation bounds the omitted ideal
|kx|>K contribution to scalar stress and square. At the production cutoff
K=48, the depth-damped source64 covariant-stress Frobenius error bound is
less than2.965e-15, uniformly for all z>=R=.4 and all planar locations.
This is a bound on one ideal spectral truncation, not a measured implementation
error, a complete evaluator certificate, or a full exterior/entropy result.

Report `data/derived/holographic-bulk-exterior-k-tail-bound-v1/report.json`.
SHA256 `3038de38324d42537d916cce90cdf598af0f04b83573014f8b78c23ce7072e0d`.
Runner/tests share `holographic_bulk_exterior_k_tail_bound`.
Session3366 terminal exit0.48 interval rows (two source orders, six depths,
two cutoffs, two bound variants) replay exactly at50 decimal interval digits.
All18 directly listed input hashes verified. This count is not a claim of
complete transitive import or binary-environment closure. Rational interval
endpoints in the report, not rounded decimal descriptions, are authoritative.

## Target and proof

The target is the ideal continuous capped-Gaussian transform of the positive
frozen radial36 atoms certified in
`holographic_bulk_exterior_atomic_tail_results_20261015.md`. The coefficient is
exact N*a_j/2, N=sqrt(2*pi), not a promise about floating multiplier arithmetic.
Original source48 and64 two-cap weights multiply individual leg stresses;
their interval masses and source-weight array hashes are recorded.

Both the full and k-truncated target integrate qy over the entire real line.
The cap is nonnegative and bounded by one, so its normalized Gaussian product
has Fourier modulus at most one. With p=sqrt(k^2+q^2),

    p >= (|k|+|q|)/sqrt(2),
    A0(h) = sqrt(2)/(pi*h), A1(h) = 2/(pi*h^2),
    B0 = exp(-ell^2*K^2/2)/(ell^2*K),
    B1 = exp(-ell^2*K^2/2)/ell^2.

The B values bound one-sided Gaussian k integrals. The full two-sided k
measure and radial multiplier give N/(2*pi), with both h=z-r_j and h=z+r_j
included. The improved version retains depth damping:

    c=h/sqrt(2), E=exp(-ell^2*K^2/2-c*K),
    D0(h)=E/(ell^2*K+c), D1(h)=E/ell^2.

Use D0*A0, D1*A0, D0*A1 respectively for psi, psi_x, psi_y tail bounds in
each weighted image contribution. The psi_z bound is their derivative sum,
using p<=|k|+|q|. Physical jets include L=sqrt(z)*psi and the extra
psi/(2*z) term in its radial derivative. The full field/gradient majorants
use the positive atomic moments J2(z),J3(z).

For per-leg errors dF,dG and full majorants F,G, the implemented conservative
quadratic propagation is

    DT <= sqrt(2)*W*[(1+sqrt(3)/2)*(2G+dG)*dG
                     +3sqrt(3)/(8z^2)*(2F+dF)*dF],
    DS <= sqrt(2)*W*(2F+dF)*dF.

W is the original two-cap source mass, included once. Radial sums are formed
before squaring; no source-leg cross terms or mass renormalization are added.
The review supplies optional sharper quadratic estimates, but this certificate
keeps the displayed conservative version for both bound variants.

The derivative of sqrt(z)/(z+/-r)^p has numerator +/-r-(2p-1)z. It is negative
for p>=1 and z>=R>r. Positive sums and the additional depth-exponential factors
therefore decrease with z. F,G,dF,dG and the propagated stress/square bounds
are decreasing; the finite R endpoint bounds the entire exterior half-line.
This is an analytic monotonicity proof, not an inference from six samples.

## Source64 uniform bounds

Conservative decimal upper ceilings of interval majorants at z=R:

| K | Variant | Covariant stress difference | Scalar-square difference |
| --- | --- | ---: | ---: |
| 48 | Dropped depth damping | 3.574e-11 | 2.722e-14 |
| 48 | Retained depth damping | 2.965e-15 | 1.861e-18 |
| 64 | Retained depth damping | 9.238e-26 | 4.414e-29 |

The tighter bound preserves very small weights on atoms closest to R instead
of replacing all depths by a worst-case gap. Tiny bounds here do not imply
that the floating numerical evaluator achieves these errors; rounding and
quadrature may dominate.

## Review, tests and limitations

Rawls the 2nd reviewed the constants, measures, physical-jet factors, source
weight and all-depth monotonicity independently, and proposed the retained-depth
improvement. Review:
`docs/holographic_bulk_exterior_k_tail_review_20261015.md`, SHA256
`1f97da15673db9a39c2156d3d5c674193a7f6a87de90503a4732c5570bf3a7c7`.
Reviewer closed; this is agent scrutiny, not external peer review.

Eight focused tests pass: positivity and decreasing cutoff/depth bounds,
single source-mass scaling, retained-depth tightening without changing full
field bounds, and invalid depth/cutoff/mass/atomic-support rejection. They
support implementation behavior, not the proof on their own.

Uncontrolled here: finite q cutoff, cap-transition and momentum quadrature,
floating exponentials/multipliers/contractions, continuous radial/source
equivalence, preparation stress inside the collar, and spatial integration.
The modulus bound applies to the exact capped transform, not automatically
its finite-quadrature approximation. A uniform constant in x/y cannot simply
be integrated over an infinite plane to certify a continuum response error.
Response-kernel integrability and propagated finite-domain error remain separate.
The full state/metric/modular volume+surface/matter/shape/counterterm/entropy
objective remains unchanged and incomplete. No new physics claim follows.
