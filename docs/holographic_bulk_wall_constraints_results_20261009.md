# Finite-wall constraints: completed checkpoint before reboot

October 9, 2026. User requested a pause for reboot after this calculation.

## Result

The actual reflected preparation source gives exact necessary gravitational
boundary data on its source-free y=0 cut. Under a provisional fixed induced
metric prescription, the required flat Brown-York trace is
zeta I6/(2*pi*sqrt(2)); its divergence is zero. These conditions do not
determine the whole tensor or construct a global metric solution.

The old asymptotic-source particular solution approaches three times the
normal-stress and boundary-trace coefficients. At zeta=.01, normal ratios
for x=0,.2,.5 are 2.98901826, 2.98974574, 2.99253572; trace ratios are
3.01093783, 3.01021601, 3.00744408. Both unscaled responses vanish on wall
removal. The particular solution has different forcing and induced metric;
this is not a same-equation uniqueness counterexample, anomaly or discovery.
Compact-interior convergence cannot justify substituting its boundary jets.

## Verification

- Five preregistered gates pass; full fresh --verify replay passes.
- Four focused unit tests pass; four exact symbolic identities pass.
- Maximum joint source-grid relative difference: 1.58700519e-12.
- Maximum exact-wall relative stress error: 1.27862600e-14.
- Maximum finest fixed-wall collar relative error: .000500062173.
- All six immediate provenance hashes match.
- Separate postproduction SymPy differentiation verified the coded
  tangential Laplacian of F_z exactly; not an extra preregistered gate.
- Full project test suite not rerun; historical failures remain recorded.

Report: [JSON](../data/derived/holographic-bulk-wall-constraints-v1/report.json).
SHA256: `619a97050c5a48d1dfa5cccc6f73291d688b8c96f0ec8d38bd55e43754f95a08`.
[Protocol](holographic_bulk_wall_constraints_protocol_20261009.md),
[script](../scripts/holographic_bulk_wall_constraints.py),
[tests](../tests/test_holographic_bulk_wall_constraints.py).
An initial report serialization failed on a NumPy boolean before writing
any report; conversion to native bool fixed it before successful production.
No failed scientific gate was removed or retuned.

## Internal Review

Ramanujan independently confirmed the analytic source signs, Gauss trace
including inverse-metric variation, reference/induced trace scaling and
factor three before production. The reviewer emphasized that gravity
Dirichlet is provisional, isotropic matter does not imply isotropic BY,
reflection can erase flux at some points, and global regularity, gauge,
source-supported terms and reference treatment remain open. This was
internal analytic review, not external review or production-code validation.
Reviewer completed and was closed. All parent batch jobs exited.

## Resume Here

Do not repeat the finished grids. Continue the
[common-regulator boundary plan](holographic_bulk_quantum_boundary_next_20261009.md):
derive a full trace/constraint-compatible finite-wall gravitational response
with explicit gauge, induced-metric prescription and regularity. Test
feasibility before treating that boundary prescription as physical. Include
the actual source-supported quantum boundary/reference variations before
combining terms. The gapped-cut result alone does not cover source support.
Do not substitute the old h_part for that response or fit missing terms.

Full metric, physical mixed correlator, QES contours, interacting state
dictionary and complete unfitted entropy sum remain unfinished. No new
physics or unification claim. The user requested pausing, not completion.
