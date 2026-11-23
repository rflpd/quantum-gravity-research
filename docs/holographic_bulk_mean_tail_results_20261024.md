# Nonperiodic exterior and real-time branch results

2026-10-24. This checkpoint supersedes the pending tail review and L/L work
in the [previous decision](holographic_bulk_mean_window_decision_20261024.md).
The full reconstruction remains incomplete. These are internal mathematical
and numerical checks, not external peer review, a novelty assessment, an
observational discovery or a solution to quantum gravity.

## What changed

The [tail review](holographic_bulk_mean_tail_review_20261024.md) accepts the
continuum bounds with their stated normalization and domain qualifications.
It also proves that simply extending the saved periodic-box fields outward
would give the wrong asymptotic behavior: their nonzero scalar zero mode
produces a divergent weighted radial moment. Deleting that mode would change
the source. A nonperiodic calculation or controlled joint limit is necessary.
The review performed no numerical experiment; the numerical evidence below
is a separate parent calculation.

The fixed spatial window has exact maximum gradient 1, improving the
previous conservative constant 4. Its L2 bounds can use c0=6 sqrt(pi) and
c1=sqrt(10 pi). The resulting fixed-window moment-gradient tail decreases
as Z^-3. This controls a radial tail at a fixed window; it does not prove
convergence as the spatial window is removed.

## Conditional numerical feasibility, including the failed run

The [original report](../data/derived/holographic-bulk-mean-tail-feasibility-v1/report.json)
passes seven of eight gates and remains failed. Its Fourier-norm replay
differs by 2.7974e-12 relative, exceeding the frozen 1e-12 threshold. A
[separate refinement](holographic_bulk_mean_tail_feasibility_refinement_20261024.md)
changes only norm summation to extended precision per component plus accurate
scalar summation. The [v2 report](../data/derived/holographic-bulk-mean-tail-feasibility-v2/report.json)
passes all eight unchanged gates; norm disagreement is 1.1393e-16. The failed
script and report are preserved, not relabelled as passing.

Saved finite periodic fields give retained-norm proxies N4=0.0208949310141
and D4=2.79211403250. They are not certified bounds for the intended continuum
fields. Every prospective-radius error table is explicitly conditional on
these proxies and the remaining discretization assumptions. Source8 mass is
0.0309709227574 versus approximately 0.0317828541904 at higher tested source
orders; the latter agreement is not a continuum quadrature certificate.

The [sharper-constant report](../data/derived/holographic-bulk-mean-tail-sharpened-v1/report.json)
passes all four checks. Its conditional fixed-window total bounds are:

| Prospective radial cutoff Z | Conditional total bound |
| --- | --- |
| 4 | 2.28319e-2 |
| 64 | 1.27759e-6 |
| 128 | 1.48583e-7 |
| 256 | 1.78945e-8 |
| 512 | 2.19491e-9 |
| 1024 | 2.71760e-10 |

512 is the first tested radius meeting the diagnostic 1e-8 target with
these sharper constants; the earlier conservative table first met it at
1024. No fields beyond the old cutoff were integrated to produce either
table. Neither table is an error bar on the full response or entropy.
The loss of correlation in the norm bound makes blind grid enlargement
unattractive; a better exterior representation should be tested first.

## Nonperiodic exterior pilot

The [frozen protocol](holographic_bulk_nonperiodic_exterior_protocol_20261024.md)
and [report](../data/derived/holographic-bulk-nonperiodic-exterior-v1/report.json)
evaluate continuous Fourier integrals with momentum scaled by z-Rc. This
avoids a fixed periodic box and retains all 128 source8 centers. The pilot
uses 24 single-threaded workers, completes in 6.30081 seconds and passes all
seven gates. This is the cost of the sampled pilot, not a measured speedup
for a complete integral.

Twelve locations cover z=4,16,64,256 with three spatial positions at each
radius. Two polar rules agree to at most 8.21e-14 for field derivatives and
2.43e-14 for spatial stress. At two locations a Cartesian implementation
agrees within 2.54e-7 for stress. Shared source/kernel approximations mean
these are not independent bounds on every input error.

At z=256 the predicted leading stress a0 I/z^5, with
a0=0.0052227399376161155 for this source quadrature, agrees within 0.512%
at the sampled positions. Finite-z asymptotic differences must not be
called quadrature errors. The exterior integral, its controlled spatial
representation and the interior field errors remain open.

The [new leading-multipole proposal](holographic_bulk_mean_monopole_next_20261024.md)
would integrate this leading term analytically and bound a faster-decaying
remainder. It is an unreviewed proposal, not an adopted tail correction.
Its coefficients, overlap formulas and fixed-window remainder inequalities
require a separate challenge before implementation.

## Real-time contour branch calculation

The [L/L derivation](holographic_bulk_LL_branch_result_20261024.md) sums all
four contour assignments at strict separated time ordering. Read its
[wording correction](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/derivation-wording-correction-v2.md)
alongside the frozen original: Qc has two scalar legs, four external legs
being the total across Qb and Qc. No formula or test changed.

The separated crossed contribution contains both the average gravitational
kernel and its commutator. Replacing all gravity branches by a common value,
or replacing a difference of products by a product of differences, is not a
valid general algebraic identity. The scalar and operator controls establish
this statement, including the correct latest-vertex cancellation.

The [original report](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/report-v1.json)
passes all 20 checks; the archived-input replay and
[parent replay](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/replay-parent-01.json)
match except for preservation artifact names. The gravity multipliers in
these controls are synthetic. In particular, one control uses spacelike
vertices where a physical microcausal commutator would vanish. This is an
algebraic discriminator, not evidence of a nonzero physical gravity signal.
The actual prepared covariance, contacts, joins and full modular integration
remain uncomputed. The E/L and L/L results do not complete the selected
published volume-plus-surface diagram.

## Preservation and remaining scope

A [fresh integrity audit](../data/derived/holographic-bulk-mean-tail-audit-20261024/report-v1.json)
checks 89 recorded hashes, all matching, and the expected dispositions of
seven reports. It hashes 69 unique files; the five new artifact directories
contain 44 files totalling 970857 bytes. This byte count excludes reused
large field inputs, the audit output itself and source/docs outside those
directories. All four audit checks pass, explicitly preserving the failed
v1 run. The [audit script](../scripts/holographic_bulk_mean_tail_audit.py)
uses streaming hashes and refuses overwriting its report.

All numerical commands for this batch have terminated. Separate mathematical
review agents are closed; their reviews are internal model checks. No old
dense production was restarted. The process inspection during this status
check found no running research calculation.

The original full application goal is active and incomplete. The state
dictionary restrictions, full matter/reference/contact/counterterm ledger,
physical gravitational covariance, selected modular volume AND surface, and
unfitted full entropy comparison remain necessary. There is no complete
string-theory embedding or new-physics claim. The approved broader
[direction comparison](quantum_gravity_direction_briefs_20261024.md) and
resource decision also remain unfinished; follow the
[next decision](holographic_bulk_mean_tail_decision_20261024.md).
