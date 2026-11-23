# Independent exterior source-extension review, 2026-10-15

Scope: the new extension, its tests/protocol, frozen source_sequence, Fourier
response/replay and evaluator dependencies. Production completed 128/128 jobs;
the parent reports terminal exit1. This review writes only this document. No
scripts, tests, protocols or production artifacts were edited; no field
evaluation, production job or test suite was run. Checks used static inspection,
JSON receipts/hashes and inexpensive arithmetic on completed checkpoints.

## Findings, ordered by importance

### 1. Source convergence fails, including the cancellation-aware criterion

The terminal report has both source gates false and both momentum gates true.
Observers 0 and 1 are (.8,.3,.4) and (1,0,0). All acceptance thresholds are 1e-3.

| Comparison | Observer | Integrated relative change | Absolute-node change / fine total norm |
| --- | ---: | ---: | ---: |
| source24 -> 32 | 0 | .02269008051 | .06047540793 |
| source24 -> 32 | 1 | .01708095391 | .06741606540 |
| source32 -> 48 | 0 | .004620312889 | .01006913995 |
| source32 -> 48 | 1 | .003111454359 | .01055462339 |

Thus the final integrated changes exceed threshold by factors 4.62 and 3.11;
the cancellation-aware changes exceed it by factors 10.07 and 10.55. The final
absolute integrated differences are 5.292193356e-5 and 2.781501623e-5. Summed
absolute node differences are 1.153338244e-4 and 9.435363243e-5. The largest
changed node is index226 for both observers, each in its own observer grid.

Across both sources and observers, maximum Fourier24 -> 32 integrated relative
change is 2.539031924e-10 and maximum absolute-node ratio is 5.482202574e-10.
Those pass comfortably but qualify only momentum quadrature order at the fixed
cutoffs, panels, collar and cap orders. They do not repair source failure.
Decreasing source differences neither certify an error nor establish a rate
for extrapolation. Preserve exit1 and all failed gates; do not relabel this run
as a converged exterior calculation.

Evidence: `scripts/holographic_bulk_exterior_source_extension.py:118-133`,
`:171-178`, and the completed extension `report.json`.

### 2. Hidden source/spatial coupling survives exact same-node comparison

There is no detected source-dependent change to the stored spatial geometry:
all128 extension jobs exactly clone source24 nodes, weights, indices, observer,
depth and total count. The source grid itself changes both nonnested Gaussian
orders together, `(ns,nphi)=(n,2n)`. Its conformal map moves discrete centers
and changes their weights. The evaluator computes stress separately for each
leg and then sums it with those original weights. Consequently changing n
changes spatial profiles sampled by the same radial4/polar4/azimuth8 rule.

In notation H(n,g)=sum_i V_i(g) K_i(g) T_n(Y_i(g)), the extension measures
H(48,g0)-H(32,g0). It does not determine the difference between the spatial
quadrature errors at n=48 and n=32. The eight fixed azimuths can alias angular
structure, and radial/polar undersampling can miss features whose amplitude or
location changes with the discrete source. Same-node matching isolates the
change in the sampled integrand, not a source error uniform over the exterior.
Neither mass agreement nor the absolute-node sum detects contributions between
sampled nodes. Aliasing is a plausible mechanism, not an established diagnosis
of the observed source failure. This is not FFT periodic-box aliasing.

There is also source/evaluator coupling: Fourier phases contain x-bx and the
cap transform depends on by. New centers or larger spatial domains change the
oscillatory burden even with fixed momentum panels. A small order24/32
difference cannot exclude shared cutoff or cap/radial bias.

Evidence: `scripts/holographic_bulk_metric.py:167-179`,
`scripts/holographic_bulk_continuum_collar.py:25-41`,
`scripts/holographic_bulk_exterior_fourier_ring.py:42-67`,
`scripts/holographic_bulk_exterior_geodesic.py:18-33`.

### 3. Generic assembly lacks a few semantic checks; current jobs satisfy them

The intended source24/32/48 path is structurally sound. Assembly is independent
of checkpoint completion order, validates exact job identity, unique complete
index coverage, finite correctly shaped fields/terms, independently recomputed
source mass and exact Q36. Comparisons require identical ordered nodes, volumes
and observer. The cancellation metric is sum_i ||term_lo_i-term_hi_i||_F divided
by ||sum_i term_hi_i||_F. It prevents inter-node cancellation from hiding the
sampled discrepancy. Zero total norm produces None and fails acceptance;
pointwise undefined relative values remain diagnostics as the protocol requires.

However, this is not yet a fully defensive generic assembler:

- `assemble` checks finite geometry after assignment but not exact input shapes
  for nodes/volumes. NumPy broadcasting can accept malformed declarations.
  It also does not require every node depth to equal job['z'], although
  `calculate` evaluates the entire chunk at that scalar depth and contracts
  with the stored nodes. A future malformed job could pass identity/coverage
  checks while evaluating stress at a different location from its kernel.
- Only observers0/1 are assembled. A consistently declared extra observer can
  pass expected/found identity and then be omitted from totals.
- `current.update(previous)` and `totals.update(old_totals)` silently overwrite
  overlapping source groups. The present caller passes only old source24, so
  this is not a corruption observed in this run. Future reuse should require
  disjoint old/new sources and the exact intended source/observer set.

Evidence: extension `:49-93`, `:113-117`; Fourier response control `:73-85`.
These are validation gaps for reuse, not grounds to discard the present failed
evidence. The verified frozen manifest satisfies the relevant geometry checks.

### 4. Tests cover core invariants but do not fully protect acceptance wiring

The tests exercise reordered rows, duplicate/missing rows, repeated indices,
wrong mass/Q36, NaN, malformed tensor shape, changed volumes and the cancellation
formula. The cancellation test calls `compare` only. It would still pass if a
future edit omitted the absolute-node gate from `aggregate`. Add a synthetic
aggregate case with unchanged integrated totals but opposing node changes and
assert that source_absolute_node_sum fails; do the analogous momentum case.
Also cover zero total norm, changed nodes/observer, cross-chunk overlap/gaps,
malformed geometry shapes/depths, overlapping old/new source groups and job
cloning without mutation. Current fixtures have only one chunk per observer.

These are recommendations for a later revision, not edits to the frozen run.
Tests were inspected, not executed. Evidence:
`tests/test_holographic_bulk_exterior_source_extension.py:14-69`.

## Input closure and environment

The extension inherits the old hash closure, adds its script/test/protocol and
previous report, verifies inputs before/after production, uses exclusive output
creation, verifies checkpoint files and manifest tokens, and retains the report
before failed-gate exit. It exactly reaggregates the previous source report
before launching, requires its Fourier gates, and retains source16_to24=false
in the new manifest. Original source weights and fixed Q36 are preserved; there
is no mass renormalization or coherent cross-leg stress substitution.

Independent receipt checks in this review found:

- All84 extension input hashes match. All50 statically reachable local Python
  modules from the extension are included in that hash mapping.
- All129 terminal extension artifacts verify, including the manifest and128
  checkpoint files; all payload digests and manifest tokens verify.
- Previous source-sequence129 artifacts/128 payloads and Fourier-response257
  artifacts/256 payloads verify. All extension job geometries exactly clone
  their frozen source24 counterparts.
- An independent ordinary-arithmetic source24 -> 32 re-sum from saved terms
  agrees with the displayed report values to rounding. Full terminal numeric
  replay is being handled by the parent; this review does not claim to have
  independently reproduced every report field.

The parent startup metadata records Python3.12.3, NumPy1.26.4, SciPy1.11.4,
SymPy1.12, mpmath distribution metadata0.0.0, platform, executable, NumPy build
configuration and six thread variables all set to1. This improves on the frozen
source sequence's original manifest. As explicitly stated in code/protocol,
it does not inspect loaded worker library thread counts. NumPy configuration
reports an unknown system BLAS version; mpmath0.0.0 is not a precise upstream
release identifier. Bitwise portability and a complete binary environment lock
are not established, and the new metadata does not retroactively establish the
old workers' environment.

One inherited trust boundary remains: `read_verified` authenticates listed
receipts/payloads but does not numerically regenerate reference totals/gates.
The extension replays the previous source aggregate against the reference
report, without separately reaggregating that Fourier report in this entry
point. The separate replay workflow supplies that control. No receipt mismatch
was found here. Evidence: extension `:24-32`, `:136-174`, and
`scripts/holographic_bulk_exterior_fourier_response_replay.py:13-38`.

Terminal report SHA256:
`af81b8d2acb9d572dbd96e66cc4e01f1245e44206c9826dfc4f112266879a90c`.
Manifest SHA256:
`3a32abc77e899620e5169a89263ced038f3a7d70edb0042b58050ac5697adfcc`.

## Next actual physical control

The next experiment should be a crossed source/spatial control of the integrated
exterior response at both observers, retaining source32/48 and adding source64
as the next source comparison. Source64 is a candidate refinement, not a
prediction of sufficiency. Reuse the completed coarse entries. At each chosen
source, independently refine radial, polar and azimuthal orders on the same
finite domain, then confirm on a combined refined grid. Include an azimuthal
offset at fixed order and a higher azimuthal order; a rotation alone can share
aliases. Keep each spatial rule identical across source orders.

Measure both source differences on each spatial grid and spatial differences
at each source. Report the mixed difference

    [H(n_high,g_fine)-H(n_low,g_fine)]
      - [H(n_high,g_coarse)-H(n_low,g_coarse)].

This directly tests whether apparent source convergence depends on spatial
resolution. Retain cancellation-aware same-node source comparisons on each
grid; do not subtract unrelated node indices between nonnested spatial rules.
Use fixed disjoint shell/sector totals for spatial localization. Independently
vary source s and phi orders in a follow-on control to identify which source
quadrature is limiting. Local stress/square and largest-node diagnostics help
choose refinements but must not replace the integrated exterior target.

Qualify the evaluator on the new near-collar and large-separation nodes with
separate k/q cutoff increases, panel subdivision, cap-transition/radial-order
controls at fixed Q36, and selected refined direct-image comparisons. Preserve
the earlier Fourier/legacy disagreement as unresolved until those controls
settle it. Then extend the domain in fixed disjoint geodesic shells, maintaining
source/spatial resolution, and close the omitted exterior tail for the same
target. A continuous Gaussian/collar tail bound requires a separately accounted
discrete-evaluator error; a finite-source bound does not certify continuous
source quadrature error. Do not infer tail closure from distance3 agreement.

The full exterior objective remains the integral over all z>R, followed by its
proper place in the state/metric/modular volume and surface/matter/shape/
counterterm/entropy ledger. This failed finite-ball source extension establishes
none of that completion. The protocol's scope limits are appropriate and must
remain attached to these results. No replica fit, local-diagnostic replacement,
full-metric, entropy or new-physics claim is justified.
