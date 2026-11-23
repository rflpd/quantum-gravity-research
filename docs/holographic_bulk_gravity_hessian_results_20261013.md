# Direct action Hessian: results and next physical limit

The previous goal turn made verified progress on nonuniform finite
conversions and the operator-domain identity. This turn derives the radial
gravitational Hessian from EH+GHY+area, verifies its unreduced action values,
and derives the fixed-minimal-scalar first variation. The full goal remains
ACTIVE. The coupled physical metric/entropy result is still incomplete.

## Evidence and failure retained

Main report `data/derived/holographic-bulk-gravity-hessian-v1/report.json`:
SHA256 `596cdd5ed122a3e902ad97e1d926c8c3f666e61df8f0597911a1a57e695807e2`.
Five of six gates pass. Its full fresh replay MATCHES and exits1 because
the saved strict step-refinement gate remains false. No gate was changed.
All five immediate provenance hashes match.

The failure is the tracefree family b=-a. Its exact action is quadratic,
so centered mixed differences have no truncation error to decrease; at50
digits their relative errors range from5.34e-43 to3.32e-41. The other two
profiles decrease quadratically with step. A separate preregistered
supplement tests the exact identity and independently raises precision.

Supplement `data/derived/holographic-bulk-gravity-hessian-supplement-v1/report.json`:
SHA256 `750a345c67c7ad05ed0366488c61eba9e388262817cd86c4b52830cb5f5b0006`.
All five supplemental gates and a full fresh replay pass. Seven immediate
provenance hashes match. Maximum80-digit tracefree relative error is
3.71617e-71. This diagnoses the failed original convergence criterion;
the original report remains failed, not retrospectively green.

| Profile | Predicted mixed Hessian | Finest relative error at50 digits |
| --- | --- | --- |
| trace | -.002041624261317586 | 5.71938e-10 |
| tracefree | .00021815915516446084 | 3.31571e-41 |
| varying wall value | -.004642797769396727 | 1.54748e-8 |

The pure-AdS first derivative with full boundary terms is -3.87135e-11
at the declared finite step. Omitting GHY gives -.3978873577684518,
compared with the unfitted omission prediction -.3978873577297383.
This negative control is sensitive to the boundary-action omission.

Four main tests, two supplement tests and two scalar-action tests pass
(eight new focused tests). The full project suite was not rerun; historical
failures remain. System python3 was used. Production and replay sessions
are terminal. Frozen scripts/protocols/reports were not edited afterward.

## Derivation and review

See `holographic_bulk_gravity_hessian_argument_20261013.md`. Independent
Christoffel/Ricci calculation checks the exact curvature and ADM boundary
decomposition. The measured mixed derivative comes from the unreduced
action, not from a sourced Einstein residual. The scalar checks verify
the metric variation and its minimal-stress integration by parts.

Reviewer Noether independently confirmed the signs, factors, outward
orientations, topological qualifications and the weak-limit interpretation.
This was analytic AI review, not external validation or a numerical rerun.
Nonconstant source-weighted curvature terms, edges/joints, lapse/shift,
normal coincidence contacts and additional scheme terms remain outside
the gravitational benchmark's scope. The source reference stays fixed.

## Decision and next calculation

The action-side relative factors now agree: E/(16piG) versus -T/2.
This does NOT prove the physical metric is the earlier particular solution.
The key unfinished comparison is the renormalized weak limit

    limit_ell->0 [D2 Sg[h_ell,v] + delta W_ell[v]
                  + matched subtraction variations]

on the full fixed-induced-metric test space, including arbitrary normal
jets, in one source/reference/boundary prescription. A metric boundary
layer can contribute a wall-jet functional despite a zero explicit
Dirichlet endpoint. Its integrated moments, not just pointwise growth,
must reproduce the scalar finite contact in the physically selected family.

Do not substitute the interior limit for h_ell before pairing or select
finite counterterms to fit a desired cancellation. Finite-ell checks using
a metric built from the same source equation verify implementation and
normalization, but cannot select homogeneous modes or global regularity.
The global regulated initial constraints already exist; the missing
physical boundary/gauge/regularity selection and its common weak limit
must be addressed, not another local PDE grid. State identification,
published modular/QES surface term and complete entropy ledger remain open.
