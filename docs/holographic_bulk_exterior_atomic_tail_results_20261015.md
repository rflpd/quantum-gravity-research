# Frozen radial-atom tail bridge

## Result and target

An independently reviewed supplementary certificate transfers the existing
ideal-boundary-leg exterior tail majorants to the frozen positive radial36
atomic measure. This is additional analytic control, not a complete exterior
calculation or a numerical Fourier error certificate. The old continuous-radial
reports remain unchanged and retain their original scope.

Certificate: `data/derived/holographic-bulk-exterior-atomic-tail-bridge-v1/report.json`.
SHA256 `dd688eaa2bf21b98ef40e478f81fb11de4fe21d92ffcd862518fd4331b4d60b3`.
Runner/tests: `scripts/holographic_bulk_exterior_atomic_tail_bridge.py` and
`tests/test_holographic_bulk_exterior_atomic_tail_bridge.py`.
Session90987 terminal exit0. Four moment/mass gates pass. All14 directly listed
input hashes verified; certificate exactly re-evaluated from stored atom arrays
and binary Q36. This count is not a claim of transitive import-closure hashing.
Before writing, the runner exactly regenerated every calculated field of the
inherited spatial-tail report and matched source64 center/weight array hashes.

Review: `docs/holographic_bulk_exterior_atomic_tail_review_20261015.md`, SHA256
`a6bbc44d074d74d9e4453dde2d87ecf56401620715b234c8cf0de1a94f7c70c0`.
Curie the 2nd independently derived the transfer conditions and checked them
at60 interval decimal digits; agent closed. Parent production certificate uses
50 digits, exact binary input conversion, and rational endpoint serialization.
This is internal agent review, not external specialist peer review.

## What is certified

Freeze r_j=weight.z and a_j as the binary output of
`weight.measure * weight.base(weight.z)[0]`, for CollarWeight(.04,.4,36).
There are72 atoms. The certificate treats those stored binary values as exact
reals, and uses exact N=sqrt(2*pi). The ideal multiplier is

    P(s,p) = N/2 sum_j a_j [exp(-p*(s-r_j)) + exp(-p*(s+r_j))].

The boundary Gaussian and cap transforms are exact continuous transforms in
this target. Source64 centers and original two-cap weights are unchanged;
stress is formed per leg after its radial sum, then source weights are applied.
Radial cross terms remain. No additional source or radial normalization occurs.

All atoms are positive, strictly inside(0,R), R=float(.4). Interval upper
endpoints of their mass and moments lie below LOWER endpoints of the existing
analytic majorants. Approximate descriptions below are not the certificate's
authoritative rational endpoints:

| Quantity | Frozen-atom value | Existing majorant |
| --- | ---: | ---: |
| mass | 1.00000000000000029537 | 1.00084789592547038679 |
| J1=sum a_j/(R-r_j) | 2.82138918264 | 5.56621115270 |
| J2=sum a_j/(R-r_j)^2 | 8.15748807028 | 29.23598494619 |
| J3=sum a_j/(R-r_j)^3 | 24.66281639387 | 167.25386247126 |

Exact unit atomic mass would be false; it is unnecessary. The majorant is
1/Q36 with Q36=.9991528223929708. The finite positive-sum Minkowski estimates
need only these moment inequalities. They do not differentiate the atomic
measure or assume that it has a continuously vanishing endpoint density.
Thus the existing slab, deep-region and direction-aware spatial bounds transfer
for the explicitly matched source64 target and reviewed observers/cutoffs.

The inherited report is
`data/derived/holographic-bulk-exterior-spatial-tail-bound-v1/report.json`,
SHA256 `2978d078bf9da370eef5d0cada1833214c0ab5d72842e2839fcd9467ba73224b`.
Its source64 ideal-tail bounds and geometry checks may now be used for this
additional atomic target, with its full recorded constants and positive
far-Gaussian term. Do not substitute the continuous-source mass label for the
frozen-source64 label, or extend its checked observer set without new checks.

## What remains uncertified

- Finite Fourier cutoffs, momentum/cap quadrature and float arithmetic.
- Equality of the frozen atomic target with continuous raw(r)/Q36 preparation.
- Continuous source-center quadrature error or source48 tail certification.
- Finite-ball/spatial integration, the full metric, collar, modular observable,
  matter entropy, shape/counterterm completion, novelty or unification.

The review also checked a distinct target with frozen rounded coefficients
float(NORMAL*a_j/2), but this production certificate deliberately certifies
only exact N*a_j/2. Do not promote the review's rounded-coefficient arithmetic
to a production certificate for subsequent exponentials or sums.

In particular a finite sum of Fourier modes need not have the ideal transform's
lateral decay. Tail bounds can close the omitted ideal integral only after the
finite-domain computation's error relative to that ideal target is accounted
for. They do not prove decay or whole-domain accuracy of a finite Fourier sum.

Eight focused certificate tests pass, including negative/nonfinite/malformed
measures, invalid support/precision, excessive mass, and unit mass with an
unacceptable near-endpoint moment. The array inputs, dtype/shape, hashes,
normalization, runtime and exact interval endpoints are preserved in the report.
