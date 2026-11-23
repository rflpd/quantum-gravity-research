# Uniform quantum metric response: results and physical limits

Previous turn PROGRESS: actual-source moments completed. This turn derives
and tests a source-linear quantum metric response along a specified
uniform boundary-Weyl family, including an explicit radial finite-part
prescription and local UV counterterm. Goal remains ACTIVE and unchanged.

## Saved evidence

[Argument and reviewed limit proof](holographic_bulk_cap_weyl_argument_20261012.md).
[Main protocol](holographic_bulk_cap_weyl_protocol_20261012.md),
[script](../scripts/holographic_bulk_cap_weyl.py),
[report](../data/derived/holographic-bulk-cap-weyl-v1/report.json):
five gates/full fresh replay pass, terminal exit0.

[Local-subtraction protocol](holographic_bulk_cap_weyl_local_protocol_20261012.md),
[script](../scripts/holographic_bulk_cap_weyl_local.py),
[report](../data/derived/holographic-bulk-cap-weyl-local-v1/report.json):
two gates/full fresh replay pass, terminal exit0. All18 immediate provenance
entries across reports match. Both reports retain declared finite-part scope.

SHA256:

```
main: 22065e4882097ea5b51ced8a8504ada6db83c8c07a29162501d11fae69c5c0e8
local: efcf319db1373acbe55103383660b9b71ceb7a1b4396dc1b2dcd7d74386cbf57
```

Five focused Weyl tests pass: transverse analytic derivative, minimal
scalar product action, reference transport, radial exponential-smear
semigroups and independently summed cylinder-image coefficient. The last
two were added after production and are not in the frozen report hashes.
Full project suite not rerun; older failures remain preserved.

The final cap-pattern run passes23 tests, including older tests. Supplemental
post-review contact-test SHA256:
`f288273239d26cd8392a61f3c72ab7551cd28533398371e9d6206e9eb218f95b`
for `tests/test_holographic_bulk_cap_weyl_contacts.py`.

## Directional response

For F=Tr(S_ell D0)=actual-source A1, V=-ell*F', and coefficient sqrt(2)*pi:

| ell | F | V | Bare/frozen-total-reference derivative |
| --- | --- | --- | --- |
| .16 | 1.09479032590 | 3.28281198037 | 9.72112407699 |
| .08 | 8.75568734665 | 26.2667322256 | 77.7995225219 |
| .04 | 70.0451383295 | 210.135407989 | 622.404668871 |

Fine central-difference errors are at most3.854e-9. Fixed scalar bilocal
reference transport instead gives -3*sqrt(2)*pi*F, confirmed to1.626e-8.
Table/source refinement maxima for [F,V] are2.712e-9 and2.470e-10.
The independently differenced profile derivative agrees to2.154e-10.

These finite-part schemes have the same base reference value but different
metric derivatives. Geometry-following subtraction gives zero by
construction and retains the prior nonlocal-gravity objection; not adopted.

## Defensible local subtraction in this direction

Use Fdiv=Jtotal/(8*sqrt(pi)*ell^3), fixed by the exact plane heat integral.
The covariant local identity subtraction is
r_local=-sqrt(pi)/(4*ell^3)*integral sqrt(g0)*J. It leaves
sqrt(2)*pi*(V-F-2*Fdiv) rather than canceling the full covariance.

L128 results and absolute changes from L64:

| ell | Local-subtracted response | Box change |
| --- | --- | --- |
| .16 | -.00394964147833 | 3.58831e-7 |
| .08 | -.00106471584916 | 3.60626e-7 |
| .04 | -.0000265064429256 | 3.60697e-7 |

The remainder is explicitly checked after subtraction, not inferred from
component accuracy. The analytic flatness bound establishes its full-plane
zero limit in this scheme, not these three samples alone. At fixed box the
image term leaves a positive limit sqrt(2)*Jtotal*zeta(3)/L^3, about4.12214e-7
at L64. The leading predicted L64/L128 difference is about3.60687e-7,
consistent with the measured changes. The stored values are not silently
image-corrected. No finite-box zero or universal renormalization claim.

## Radial contact and review

The full normal-derivative covariance contains 2*pi*delta(s-t)*I in
addition to the separated kernel. The reviewer supplied the explicit
radial-smear contribution and checked the prescription: subtract this
identity contact at finite radial/heat cutoffs, remove radial smearing at
fixed heat length, then study local heat subtraction/removal. This leaves
the finite-part D term and the canonical bulk force. It is a declared
prescription for this path, not justification for omitting contacts in
normal displacements or replica variations.

Russell (01a13083-177b-7fa0-948d-db8ca4dd5e4d) independently reviewed the
action reduction, determinant signs, reference transport, local coefficient,
flatness bound, radial prescription and main implementation. The reviewer
ran the three main focused tests and independently checked the unrestricted
cylinder coefficient. It did not rerun production or separately review the
local follow-up script. No blocking main implementation error; even-grid
FFT requirement remains. Internal review is not external peer review.
All calculations/replays exited and reviewer was closed at this checkpoint.

## Next step: physical nonuniform geometry

The product metric extension for arbitrary g0 generally is not Einstein
and can be singular in the interior. Do NOT promote D=sqrt(-Delta_g0)
to the operator for arbitrary physical boundary deformations. Even the
uniform result is a derivative along a full bulk metric family, not by
itself an isolated wall stress tensor.

Next derive the scalar Dirichlet-to-Neumann variation for a nonuniform
boundary deformation with an actual regular AdS/Einstein extension. In
three dimensions, use the controlled boundary-Weyl/diffeomorphism branch,
tracking the induced finite-wall displacement, scalar weight and coordinate
transport. A shape-derivative formulation can separate geometric changes
from the heat/filter changes already known. Retain the radial contact and
the locally fixed leading counterterm, and determine any additional local
terms from that geometry rather than choosing them to fit constraints.

Then compare the conjugate response and physical bulk solution with the
nonradial constraints; do not impose zero momentum as an extra Dirichlet
condition. Selected modular graviton and vertical QES terms, interacting
state map, matter contribution and complete unfitted entropy ledger remain
unfinished. This is progress on the required regulator/geometry dictionary,
not a completed gravitational entropy coefficient or a discovery of new
physics.
