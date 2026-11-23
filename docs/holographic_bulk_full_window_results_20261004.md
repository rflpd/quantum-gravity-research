# Actual Source Window and Boundary Analysis Results

October 4, 2026. The insertion-dependent original-fold windows now have
an explicit combined interior source, with differentiated source bounds
and controlled scalar and vector conformal-boundary terms. The completed
normalization argument establishes the local initial normal Ward block
for the declared normalizable Poincare domain. No physical graviton cut, selected
entropy value, or new physics is claimed. The full goal remains active.

## Source Window and Boundary Estimates

The [source derivation](holographic_bulk_full_window_source_derivation_20261004.md)
shows that the bulk-boundary null gap at rho<=R is at least atanh(1/R).
This permits the insertion-dependent upper steps to select the advanced
response on compact interior sets, including its H tensor. The correctly
combined source there is J=Theta(T) alpha H[q_A], alpha=3/(16pi sqrt(2)).
This is NOT a global commutator multiplied by an arbitrary common window.
At the late control point (2,.9,2), the advanced scalar is zero while
the global commutator is -4.612373894225265.

For t>=0, the actual source is supported in x-t>=.4, x+t<=3.6, z<=1.3,
and T<=atanh(13/17). Upper and outer faces can be placed outside support;
the horizon is avoided. The conformal face remains and must be evaluated
with a declared common cutoff. The bulk null-gap argument is not uniform
as rho tends to infinity.

An exact integration-by-parts representation avoids cancellation in the
normal stress. Let R=sqrt(z^2+(x-b)^2). Then

```text
H_zz[q_A]=-pi*z/8 integral db (Box_boundary^2 j)(t+R,b)/R,
H_zmu[q_A]=(pi*z^2/8) integral db [g_s(t+R,b)/R^2-g(t+R,b)/R^3],
g=partial_mu Box_boundary j.
```

Every fixed tangential derivative has the same form with higher source
derivatives. Consequently H_zz and z*partial_z H_zz are O(z(1+|log z|)),
and H_zmu is O(1), in finite smooth boundary test seminorms. These are
source-specific analytic bounds, not inferences from a handful of small-z
values. The new source-bound tests check the differential identities.

## Complete Projector Simplification

The [independent review](holographic_bulk_full_window_review_20261004.md)
derives, in the common causal domain,

```text
P_C J = 2 nabla_(a W_b) + H_ab Phi_3/2 - nabla_a nabla_b Phi_4/2,
W=V_C div J,       Phi_mu=C_mu div div J.
```

The massless scalar cancels algebraically. The direct vector term does
not cancel and cannot be removed by applying the Einstein operator before
testing the initial normal constraints. The finite conformal face has

```text
W_b^boundary=epsilon integral dt dx
             [tau_zz V_bz+tau_zmu eta^(mu nu) V_bnu],
Phi_mu^boundary=(1-epsilon partial_epsilon) integral dt dx tau_zz C_mu.
```

The full initial normal block equals the previously verified lower
contact plus these boundary terms and any retained outer faces. Its
isolated lower value alone is not the complete finite-cutoff answer.

## Scalar Reflected Tail

The longitudinal scalar has mass squared 4, nu=sqrt(5). This is an
auxiliary projector inverse, not an additional physical matter species. Unlike the
integer-nu scalars, its causal kernel has a nonzero reflected tail at
Z<-1. The first three moments cancel only when both branches are retained.
For example the zeroth moments are -0.04807886898971994 on the finite
branch and +0.04807886898971994 on the tail.

The [tail protocol](holographic_bulk_scalar_tail_protocol_20261004.md) proves
the smooth-test distribution estimate by moment subtraction. The review
also supplies an independent Fourier-Bessel route. Combined with the
source estimates, on compact interior observation collars,

```text
Phi_3^boundary = O(epsilon^4(1+|log epsilon|)),
Phi_4^boundary = O(epsilon^(2+sqrt(5))(1+|log epsilon|)).
```

Observation derivatives needed by the scalar projector terms obey these
rates with higher finite test seminorms. They do not assert uniformity at
the conformal boundary, horizon, or the full prepared-leg integration.

The [tail report](../data/derived/holographic-bulk-scalar-tail-v1/report.json)
passes all five gates and full replay. The largest tested bank error is
4.0452e-12; scalar-equation residuals are at most 5.012e-51. Direct and
moment-subtracted Gaussian-test pairings agree within 1.969e-46 relative.
This is a synthetic smooth-test kernel check, not a converged value of the
actual finite scalar face or a demonstration of new physics.

## Normalized Vector Bound and Local Ward Block

The review's bounded extension fixes the full covector kernel, not only
its transverse modes. Relative to scalar mode normalization 2omega/lambda,
the two transverse and one longitudinal Gram weights are (1,4,-4).
The apparent transverse mixed term cancels only when radial spectral
distributions are retained BEFORE setting the spectral parameters equal.
The relevant identity is (lambda^2-lambda'^2) I=2lambda'^2 N, following
from [A_2,z partial_z]=2A_2 and Bessel orthogonality.

Completeness follows from the transverse/gradient decomposition and the
positive radial Bessel operators, with no finite-norm bound or zero mode.
The differential-form inverse relation is

```text
V_C = (Proca mass-squared-4 causal inverse) - d C_4 delta/4.
```

Here delta is the codifferential. It fixes the negative longitudinal
kernel and its contacts. The complex polarizations require a complete
antisymmetrized mode expression. In particular the Proca and longitudinal
equal-time t-z contacts cancel, giving the zero equal-time value required
by the full rough-vector inverse. This is not a physical graviton mode sum.

Global Bessel bounds cancel the apparent 1/lambda threshold poles. After
smearing with a smooth compact boundary test, Fourier decay controls the
spectral sum, including one observation derivative. With lower Y indices,

```text
V_bmu = O(epsilon^2),       V_bz = O(epsilon^sqrt(5))
```

in the specified distribution test norms. Together with the source bounds,
the vector boundary current is O(epsilon^3), plus a faster
O(epsilon^(2+sqrt(5))(1+|log epsilon|)) term. The scalar currents vanish
as already derived. Thus the full conformal-face contribution vanishes
locally uniformly on compact interior initial collars, and

```text
lim_epsilon->0 (P_C J_epsilon)_nn = -tau_A,nn,
lim_epsilon->0 (P_C J_epsilon)_ni = -tau_A,ni.
```

The advanced-oriented metric convention reverses these signs to supply
the required +8piG tau_A,nmu Einstein source. This closes the previously
conditional LOCAL initial normal block under this domain and cutoff.
It does not prove a full off-slice source equation P_C J=+/-tau, determine
the metric's complete Cauchy data, or identify the paper's physical cut.
Nor does the compact-observation bound justify exchange with the entire
prepared-leg integral. Those distinctions are essential.

The [vector algebra report](../data/derived/holographic-bulk-vector-domain-v2/report.json)
checks the covector Laplacian directly from Christoffel symbols, all nine
mode equations, divergences, field strengths, unequal-parameter Gram
integrands, radial commutator, mixed cancellation, and the t-z contact.
All seven gates and full replay pass. It supports the analytic argument; the functional completeness proof is
in the review, not established by a symbolic green check alone.

## Preserved Numerical Failure

The [actual-window report](../data/derived/holographic-bulk-full-window-v1/report.json)
passes seven of eight gates. The source window, normal-stress identities,
local derivatives, causal moments, and decreasing final face magnitudes
pass. The actual finite scalar-face refinement gate FAILS:

| Refinement at epsilon=.02 | Relative change |
| --- | --- |
| Vertex grid (160,48) to (224,64) | 0.0979135561302955 |
| Source order 512 to 768 | 0.00520505551619512 |

Both exceed the frozen 1e-4 threshold. Full replay reproduces the failure
and intentionally exits nonzero. Decreasing values as epsilon shrinks do
not repair the missing quadrature qualification. No finite-face number
from that run is treated as a qualified physical value. Further scalar
grid scaling is not needed for the analytic vector-kernel decision.

## Verification and Provenance

Thirteen new focused tests pass. Final full bulk regression: 419 tests in
146.972s, 418 pass and the one preserved prior coarse Ward failure remains. That
test has relative error 2.111996489884138e-05 against 1e-7; its separate
refined calculation passes. This is not an all-pass regression suite.

All four reports fully replayed, retaining their respective outcomes.
Thirty-six input hash entries across the reports and review were checked.
The vector v1 report records a DEVELOPMENT verifier defect: substituting
omega^2 in an expanded expression did not reduce cubic powers, and an
unsimplified zero could print as `0*I`. This was not a failed physics
identity. Version 2 uses polynomial remainder modulo the dispersion
relation. The original script and test are archived beside v1; its replay
resolves their original manifest paths to those exact-hash snapshots.
The v1 report remains unchanged and replays with its failure. No numerical
physics failure was hidden or upgraded. The independent reviewer did not run parent scripts;
its algebraic challenge is not external specialist review.

```text
data/derived/holographic-bulk-full-window-v1/report.json
129a589c25625b23b12ebaab0c82e40afe0cb625e560d7e94a92882267e43bab
data/derived/holographic-bulk-scalar-tail-v1/report.json
959a1a112cb05cf2fc654efd8d9fadf0a9522482697ecaa1017c32acd67fd3a7
docs/holographic_bulk_full_window_source_derivation_20261004.md
d8879c3e4ecf3e9ab3af2753748fa4c7067751ff84f1214657c3c4ff81e7dabf
tests/test_holographic_bulk_full_window_bounds.py
df17bae719eb4d750780c1f900cf747e116eb4df5d434a88dd78b15c69d364dc
data/derived/holographic-bulk-vector-domain-v1/report.json
ea2b2684865f1308a312b8d0e7361abcdb0a523a6402b616f30d23c85320f886
data/derived/holographic-bulk-vector-domain-v2/report.json
fff2e0b535b347e03351e2daef17939b97af5df0acc1b4e6c5c1b095521d472e
docs/holographic_bulk_full_window_review_20261004.md
6cf28986a91cf73564814cb1915481aa22f8640969a7406a1ea3770293c68269
```

Reproduction commands from the project root:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_full_window.py --verify --workers 6
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_scalar_tail.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_vector_domain.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_vector_domain.py --verify-v1
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

The actual-face replay, v1 development replay, and full regression
intentionally retain their reported failures. NEXT is the
[physical kernel and prepared cut](holographic_bulk_physical_kernel_next_20261004.md).
The remaining physical operator, prepared boundary pairing,
selected diagram, state map, same-order matter and renormalized sum
requirements of the full goal are unchanged.
All parent computations are terminal, the final analytic review has been
read, and its agent has been closed. The full goal remains active.
