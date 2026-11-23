# Independent spatial partial diagnostic review, 2026-10-15

## Findings

The source48/64 difference is real in the saved numerical payloads. It is
not a measured error relative to the continuum solution, and source64 is
not established as the truth. No substantive arithmetic or pairing bug was
found in the partial diagnostic for this sealed inventory.

The maximum reported stress change, 0.06495653165192092, is a Frobenius norm
over all 16 nodes and all tensor components in a chunk, divided by the
source64 chunk norm. It is not a maximum pointwise relative change.
The maximum terms and chunk-sum ratios also occur at
`joint6-s48-0-05-00` versus `joint6-s64-0-05-00`, at Fourier order32:

| Quantity | Absolute difference norm | Source64 reference norm | Relative difference |
| --- | ---: | ---: | ---: |
| Stress tensor | 5.068659220238064e-4 | 7.803155573944767e-3 | 0.06495653165192092 |
| Weighted contracted terms | 2.0491500897795328e-7 | 2.9229945051522682e-6 | 0.07010447970967999 |
| Sum of contracted terms | 8.079981003072197e-8 | 7.2917162006404055e-6 | 0.011081041528141978 |
| Square, same chunk | 6.190004512713313e-6 | 3.990090283846693e-3 | 0.00155134447402673 |

The sum of nodewise difference norms is 3.9279065691554956e-7, or
0.05386806701021252 times the source64 chunk-sum norm. The reference sum of
node norms is 7.623968052208119e-6. Thus summing the difference tensors
cancels appreciably: the chunk-sum difference is smaller than both the
stacked difference norm and the sum of nodewise difference norms.

A separate nodewise calculation within this winning chunk gives maximum
stress relative difference 0.08080394119758892 at global node4239,
`(0.413589140727133, 0.5268092234492754, 2.702832691161741)`.
This is a maximum within this chunk only, not a scan of pointwise maxima
over the entire partial inventory.

The source square maximum over chunks is instead
0.001627950250705994 at `radial6-s48/64-0-05-00`.
The Fourier24/32 maxima over the sealed inventory are:

| Quantity | Relative difference | Checkpoint key |
| --- | ---: | --- |
| Stress tensor | 1.0389531995541949e-10 | radial6-s64-1-10-48 |
| Square | 6.577905857785832e-11 | polar6-s64-1-10-00 |
| Terms | 1.3692784792920054e-10 | radial6-s48-0-10-32 |
| Chunk sum | 1.9252461729470276e-10 | polar6-s64-1-11-00 |

## Exact checks and reproducibility

All checks used the sealed `progress-0544.json` inventory under
`data/derived/holographic-bulk-exterior-spatial-run-v1/`, never a live glob
of newly arriving production checkpoints. The snapshot is 544/2688 jobs:
46 chunks per source/observer for joint6, and45 per source/observer for
each of polar6 and radial6. No case/observer/source grid is complete.

An ephemeral Python calculation, without importing the diagnostic's
comparison functions, performed the following checks:

1. Recomputed all6 report-listed SHA256 values, all125 manifest-listed
   dependency hashes, all5 guard-before dependency hashes, all544 checkpoint
   file hashes and all544 canonical payload digests. Canonical serialization
   was `json.dumps(payload, sort_keys=True, allow_nan=False)`. All matched.
   Checked the manifest digest and file hash against progress, the guard
   before/after linkage, and the guard's exact inventory/count/contraction
   declaration against progress. Verified all jobs against manifest jobs,
   canonical checkpoint filenames, unique job keys and the total2688.
2. Verified each row's input digest, both exact result keys24/32, finite
   tensor/terms shapes `(16,3,3)`, square shape `(16,)`, binary-before mapping
   against the manifest, and binary-after digest against binary-before.
   This checks recorded binary identity; this review did not reload or
   rehash the109 runtime binary files or rerun backend field spot checks.
3. Independently rebuilt all six case/observer spatial geometries from
   Gauss-Legendre rules: radial panels `[0,log(z_observer/.4),3]`, orders4/6
   as appropriate, truncated polar interval, aligned64 angles, analytic H3
   coordinates and `dr*sinh(r)^2*dmu*dphi` measure. Indexed every checkpoint
   into those arrays. Maximum coordinate residual was
   2.4424906541753444e-15; maximum volume residual was
   5.551115123125783e-17. All passed rtol/atol5e-14 coordinate checks and
   rtol5e-14, atol0 measure checks. Independently checked positive volumes,
   exterior depth, constant ring z and full-grid node counts. Across each
   source pair, saved geometry and weights matched exactly, not tolerantly.
4. Rebuilt the source masses from the explicit conformal source map and
   Gauss rules of orders `(48,96)` and `(64,128)`, including both legs.
   Both masses matched; every saved normalization matched fixed Q36.
5. Recontracted every saved stress array using the frozen kernel helper and
   the stored original volume and z^4 factors. All1088 arrays matched
   stored terms bit for bit (maximum absolute residual0). This is an exact
   replay of tensor-to-response arithmetic, not an independent derivation
   of the Green kernel or recomputation of the fields.
6. Independently computed every reported comparison from payload arrays
   using `sqrt(math.fsum(float(x)*float(x) for x in array.ravel()))` for
   norms, ordinary componentwise subtraction and node sums. Reproduced
   all544 Fourier and272 source comparisons, including absolute norms,
   reference norms, relative ratios, sums of node norms and every maximum's
   identity. Maximum relative residual across reported scalar values was
   1.2085381783973214e-15. Checked comparison-set completeness separately.

Artifact SHA256 anchors:

| Artifact | SHA256 |
| --- | --- |
| Partial0544 report | `f7da6d042dde289cf56faae34d653c7a64531c8f859f304fc853906e347bf2e0` |
| Spatial-run manifest | `e87baf0e8d9110bfdeed39b7b52541683746ecc0c1c6bd6ad84000e5528c140b` |
| progress-0544.json | `f948c3315b7c96e702586eb38623aa1c50d1ccb89f024a85a62f9a05e676baf9` |
| checkpoint-joint6-s48-0-05-00.json | `740c8665f228293b1b3b9242929935ca06d8b275057f274fafba7f4af660bc11` |
| Its payload | `422b5937b98a619db23522cd1f2b3eeb6443121d49d6cf4743cd31ad8bc9175d` |
| checkpoint-joint6-s64-0-05-00.json | `6145a8442e6ba9f98dfc90f9dcc4f909fa026914fe21e0830bdf8f90b7c7ca66` |
| Its payload | `81fccaadc926340f0268f8aba68d020bc3c0f6f1b8178c56db269e5b2f9cf9fb` |

The guard pair is `guard-1792069153661145574-before.json` and
`guard-1792069153661145574-after.json`, both anchored by the partial report.
The older baseline's aggregate numbers below were read from its hashed
report, not independently reaggregated in this bounded review.

## Geometry and state identity

The winning pair has exactly equal observer `(0.8, 0.3, 0.4)`, nodes,
indices4224 through4239, volumes, depth, case, observer index and total
node count4608. The depth is 0.413589140727133, only
0.013589140727133 above the collar radius0.4. Each volume is
0.029960392935906174. These are the first 16 azimuths of a 64-point ring,
with radius2.3139751138084635 around the observer's planar coordinates,
at angles `2*pi*j/64`, j=0 through15.

The response formula is
`terms[n] = 16*pi*volume[n]*z[n]^4 * G(point,node[n]):tensor[n]`.
For this ring its scalar prefactor is 0.04406500964757196. The z^4 factor
raises the source tensor indices; the volume is already the H3 measure.
No extra weighting belongs in the diagnostic's subsequent chunk sum.

The frozen runner maps source48/64 to `source_grid(n,2*n)`, so both source
quadrature orders change together. The original source weights are copied
to both reflected legs, without source-mass renormalization. The recorded
masses are 0.06356570836879079 and 0.06356570838083163; their near equality
does not imply accurate stress at every observation node. The fixed collar
normalization is 0.9991528223929708 at radial order36.

The Fourier comparisons hold the source and geometry fixed and compare
orders24 and32. The source comparisons hold Fourier order32 and geometry
fixed. Inspection of the hashed runner and evaluator shows fixed k cutoff48,
q cutoff128, panel widths4 and8, collar radial order36, transition64 and
heat length0.16. Small Fourier order differences do not test those fixed
approximations or exclude a common evaluator bias. Identity here means
verified payload metadata bound to the frozen code and manifest; no fields
were independently recomputed.

At the winning source chunk itself, Fourier stress relative differences
are 4.4943832540259515e-11 for source48 and4.5024853725114196e-11 for
source64. Thus the observed 6.50% source change cannot be explained by the
measured Fourier24/32 order change on those same payloads.

## Relation to prior integrated agreement

There is no contradiction with the prior scoped integrated result. The
accepted aligned64 baseline uses radial4/polar4/distance3, whereas this
winning chunk belongs to radial6/polar6. It samples different positions,
and the current report is only a subset of each new spatial grid.

The hashed midpoint32 report records aligned64 source48/64 integrated
relative differences 1.9021625315265298e-6 and 2.115408683638222e-6 at the
two observers. Its absolute-node sums divided by the full reference norms
are 4.983663769548218e-4 and 5.176754071050951e-4. Those denominators and
domains differ from this chunk's denominator and domain. The earlier
source64 continuation already explicitly reported percent-level pointwise
stress changes despite passing its integrated source gates.

The new evidence demonstrates unresolved local sensitivity to source
quadrature on newly sampled spatial nodes. It invalidates an extrapolation
of the earlier agreement to uniform local source accuracy, an extrapolation
the earlier results explicitly disclaimed. It neither reverses the old
finite-grid arithmetic nor determines the new complete-grid integrated
source or spatial gates. Differences between two source resolutions alone
do not identify which resolution is closer to the continuum, establish an
error bound, or prove a convergence rate. The near-collar location suggests
a useful diagnostic region but does not prove the mechanism of the change.

## Code and test assessment

Relevant diagnostic locations: `difference` at lines14-19,
`compare_results` at lines22-33, pairing and geometry at lines36-61,
maxima at lines62-71, and receipt validation at lines79-108 of
`scripts/holographic_bulk_spatial_partial_diagnostic.py`.

The actual 544-checkpoint report contains exactly 544 unique Fourier
comparisons and 272 unique source pairs, with no missing or duplicate
expected comparison identities and no unpaired geometries. All reference
norms used for relative comparisons are nonzero. The report's explicit
partial-grid/non-error scope is appropriate.

No substantive diagnostic defect affecting these findings was identified.
Two boundaries merit retaining in future use: maxima exclude undefined
relative values when the reference norm is zero, although the full rows
retain the absolute change; and `compare_results` is not a standalone
physical-array schema validator. It checks pairwise shapes and the terms'
3x3 trailing shape, but relies on the guarded checkpoint pipeline for tensor
shape, node-count consistency, normalization and Fourier-result identity.
Neither boundary is triggered in this inventory. These are not explanations
for the observed source differences.

The focused suite passed: 7 tests, 2.88 seconds, using
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m pytest -q -p no:cacheprovider tests/test_holographic_bulk_spatial_partial_diagnostic.py`.
It covers zero denominators, malformed basic arrays, cancellation, changed
volume, missing source partners and duplicate source/geometry. It does not
exercise the complete command-line receipt-validation path or independently
check physical fields; the read-only payload audit addresses the actual
inventory separately.

## Scope

Only this review document was written. Frozen scripts, tests, reports,
checkpoints and production were not modified. Calculations ran in memory
with single-thread BLAS settings and Python bytecode writing disabled.
No fields, production runners, additional agents, source80/96 calculations
or full-grid aggregation were launched. The separate source80/96 post-hoc
check remains the main agent's work. No full-domain convergence, tail
closure, continuum error, full metric or entropy conclusion is made here.
