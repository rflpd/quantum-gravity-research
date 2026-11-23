# Angular Cross Review, 2026-10-15

## Findings

1. **P2: Case semantics are not enforced by aggregation.** `scripts/holographic_bulk_exterior_angular_cross.py:50-59` checks case names and applies `validate_jobs` separately, correctly preventing case coverage from being pooled. However, `scripts/holographic_bulk_exterior_geometry_audit.py:5-38` checks internal consistency, positive finite measures, exterior depths and coverage, not agreement with the declared quadrature. Neither it nor aggregation requires a case's observer coordinates to equal the baseline coordinates, rotated8 to be the specified pi/8 rotation with unchanged weights, or midpoint16 to be the independent 512-node rule. A consistently changed observer in both source groups, or identical baseline geometry relabeled as both cases, can reach the gates. `compare` rejects different geometry between source orders, but spatial comparisons at angular-cross lines 73-75 only compare totals. Thus valid-looking receipts alone do not establish the advertised spatial experiment. **The actual manifests inspected here have the correct relationships**, so this is a reusable validation gap, not evidence that this running experiment used incorrect geometry. Future validation should bind each case to the baseline observer and independently reconstructed rule, with geometry tolerances distinguished from exact receipt identity checks.

2. **P2: The new tests do not protect the defining geometry and normalization.** `tests/test_holographic_bulk_exterior_angular_cross.py:24-46` checks rotation invariants, but an identity rotation or wrong rotation angle also preserves those invariants; its harmonic test evaluates standalone angle arrays rather than the jobs produced by `make_jobs`. It does not inspect generated midpoint16 geometry. The aggregate fixture at lines 49-62 intentionally gives all three cases identical two-node geometry, so it cannot catch a missing independent rule or accidental subtraction between nonnested node arrays. The mixed test at lines 71-79 checks failure booleans, not the tensor, absolute norm, or fine64 denominator. Add future tests for the actual pi/8 coordinate transformation about an off-axis observer, independent midpoint16 phases/half-weights, unequal spatial node counts, cross-baseline observer changes, an exact mixed tensor/ratio, cancellation, zero denominators, and the strict threshold boundary. Existing dependency tests cover several cancellation, malformed-field and zero-total cases, but do not substitute for these cross-case assertions. No frozen tests were changed or executed in this review.

No blocking arithmetic defect was found in the intended generation/comparison path. Acceptance of angular convergence remains pending production completion; the findings above constrain what the validators themselves prove.

## Evidence and Review Method

Read-only source/test/protocol inspection, JSON parsing, SHA-256 verification, static AST import traversal, and small arithmetic comparisons of saved geometry only. No local scientific module was imported, no solver or numerical production job was launched, and no test suite was run. Only this review document was written. The workspace has no Git repository metadata, so no Git diff or change-history claim is made.

Primary files reviewed:

- `scripts/holographic_bulk_exterior_angular_cross.py`
- `tests/test_holographic_bulk_exterior_angular_cross.py`
- `docs/holographic_bulk_exterior_angular_cross_protocol_20261015.md`
- Geometry, assembly/comparison, continuation/replay, geodesic quadrature, Fourier evaluator, source-grid, collar-weight, kernel-contraction and receipt dependencies; related geometry/source-extension tests.

Actual manifests compared:

| Artifact directory under `data/derived/` | Jobs | Geometry |
| --- | ---: | --- |
| `holographic-bulk-exterior-source-extension-v1` | 128 | Sources32/48, two observers, 256 nodes each |
| `holographic-bulk-exterior-source64-v1` | 64 | Source64, two observers, 256 nodes each |
| `holographic-bulk-exterior-angular-cross-v1` | 256 | Two cases x two sources x two observers x 32 depth rings |

Angular manifest SHA-256: `3c0cec3c43c2ddd22b3366a0e6031954349dba9aea41ea1484838963768a9e0e`.

At 10:43:12 UTC the angular directory contained only its manifest. A subsequent read during this review found 32 `rotated8-s48-0-*.json` checkpoints and still no terminal report. These are observations of an evolving run, not a completion count or failure diagnosis. Partial angular payloads were not certified or interpreted as a gate result.

## Geometry and Scientific Meaning

**Rotation is correctly observer-centered.** Angular-cross lines 27-32 subtract `point[1:]`, apply the planar rotation and restore that center. Depths and weights are copied, and input nodes are not modified. The actual observers are `[0.8, 0.3, 0.4]` and `[1.0, 0.0, 0.0]`. Saved rotated coordinates agree with the explicit pi/8 transformation to at most `8.89e-16`; weights are exactly unchanged. This rotates integration sample locations while leaving the physical state and coordinate basis fixed. Rotating the evaluated tensors as an extra operation would change the intended test.

**Midpoint16 is a separate quadrature.** Angular-cross line 34 calls `exterior_nodes` afresh at distance3, radial4, polar4, azimuth16. In `scripts/holographic_bulk_exterior_geodesic.py:16-33`, the radial interval splits at `log(z/R)`, polar integration is restricted by the exterior boundary, and azimuths are `2*pi*(j+1/2)/N`. The measure is `dr*sinh(r)^2*dmu*dphi`. At these observers, two radial panels x four radial nodes x four polar nodes yield 32 rings: 256 points for N=8 and 512 for N=16.

Saved midpoint16 phases agree with this formula to `1.78e-15` radians. Relative to saved baseline rings, depths, planar radii and half-weights agree to at most `1.78e-15` in the direct checks; total volumes are unchanged (`105.48287070643129` and `132.87607995760035`). Both source orders have exactly identical geometry within every case, and baseline48 and baseline64 geometry also match exactly. The midpoint16 grid is not the union of baseline8 and rotated8: that union has angles on multiples of pi/8, while midpoint16 is offset by pi/16. No shared spatial-node interpretation is warranted.

Baseline8 averages `cos(8*phi)` to -1; its pi/8 rotation averages it to +1; independent midpoint16 averages it to zero. This motivates complementary alias checks. It is not a general alias-free guarantee: for example the sixteenth harmonic can agree between the two eight-point grids. Agreement of finite grids is a refinement diagnostic, not a certified error bound.

**Strict checks are correctly separated by case, within the limits in Finding 1.** The validator demands both source orders and observers, unique keys, integer indices, complete single coverage, finite correctly shaped coordinates, positive volumes, consistent points/counts within each source/observer, and exact agreement between node depths and declared ring depth above R. `assemble` additionally validates finite result arrays, shapes, source mass and fixed Q36. The evaluator retains the original doubled source weights (`ContinuumCollar:34-37`); it does not normalize source48 and source64 to a common mass. Mass checks alone do not prove each individual weight, but the hashed evaluator and source-grid implementation establish the weight construction for this run.

## Comparisons and Gates

Let `H[s,c]` be the sum of Fourier32 weighted response tensors for source order s and case c at one fixed observer. Norms below are the implemented Frobenius norms in the fixed coordinate basis, not a new invariant metric norm.

- Source comparison: `||H[64,c]-H[48,c]|| / ||H[64,c]||`, plus the sum of same-node tensor-difference norms divided by `||H[64,c]||`.
- Spatial comparison: `||H[s,c]-H[s,baseline8]|| / ||H[s,c]||`, separately for s=48 and s=64. Only integrated tensors are subtracted across these spatial rules.
- Mixed comparison: `D = (H[64,c]-H[48,c]) - (H[64,baseline8]-H[48,baseline8])`, with `||D|| / ||H[64,c]||`. The full tensor and absolute norm are recorded. The implementation uses the requested new-case fine64 total, not the source difference or baseline norm.
- Momentum comparison: Fourier24 versus Fourier32 on the same nodes, separately for both sources and observers, with integrated and absolute-node-sum gates.

`source_extension.compare:96-110` enforces exact node/volume/observer identity for source and momentum comparisons. Angular-cross lines 64-75 sum each rule before spatial or mixed subtraction. This is valid for nonnested geometry provided the observers match, as they do in the actual manifests. The mixed difference measures variation of the source increment with spatial rule; it cannot bound either error, and can vanish under a source-independent spatial bias. The independent spatial gates are therefore necessary.

All six gates per case require every relevant ratio to be finite, defined and strictly below `1e-3`. A zero fine total produces `None` and fails. Finite fields are checked before summation; extreme overflow could still prevent JSON report serialization rather than yield a terminal failed-gate report, but there is no observed evidence of that condition here. Ordinary failed numerical gates are written to the terminal report before the nonzero exit.

The shared evaluator fixes q cutoff128, k cutoff48, collar radial36, cap transition64 and Q36, while comparing Fourier orders24/32 (`fourier_response_control:68-85`, `continuum_collar:32-41`, `exterior_fourier_ring:15-18`). Kernel contraction excludes source raising and measure; its caller supplies the source-depth fourth power, hyperbolic volume and `16*pi` factor. No extra weight normalization or spatial index subtraction was found.

## Receipts and Existing Results

Static traversal from the angular script found **54 local Python files**, all present in the angular manifest's **94 input hashes**. Every recorded input hash matched the current file bytes. There is no observed missing local import dependency in this manifest; inherited hashes do close the current dependency set. This conclusion is specific to these actual receipts, not a guarantee that manually extending an inherited dictionary will cover future imports.

For source-extension and source64, independently checked all recorded input and checkpoint hashes, all 128 and 64 payload digests respectively, each payload's manifest token, the report's manifest token, and equality of manifest/report input-hash maps. No mismatch was found. The source64 report transitively binds the source-extension report and earlier evidence. The source48/64 numerical aggregate was not rerun by this review; production preflight calls the continuation aggregate and compares all rebuilt fields against source64 (`angular_cross:93-103`). The source48 report's own gates are retained, not recomputed there. Thus distinguish verified receipt integrity, code inspection of replay, and an independently performed numerical replay.

Actual existing source ratios at observers 0 and 1:

| Comparison | Integrated relative changes | Absolute-node-sum / fine total |
| --- | --- | --- |
| Source32 to48 | `0.00462031289`, `0.00311145436` | `0.0100691400`, `0.0105546234` |
| Source48 to64 | `0.000268737523`, `0.0000922045622` | `0.000416722135`, `0.000444074714` |

Source32-to48 fails both source gates; both momentum gates pass. Source48-to64 passes all four recorded source/momentum gates. The angular manifest explicitly retains the failed source32-to48 gates. Those failures remain evidence of the coarser sequence and are not erased by the subsequent pass. Earlier historical failures remain accessible through bound prerequisite artifacts, rather than all being copied into the angular terminal result.

The manifest records 32 workers, all six declared thread variables equal to `1`, Python/runtime configuration and package versions (NumPy1.26.4, SciPy1.11.4, SymPy1.12, mpmath distribution metadata `0.0.0`). Actual loaded thread counts are explicitly not inspected by `environment`. The mpmath version string is weak environment identification for the kernel's precision fallback; it is not evidence of a computational failure. Local import hashes do not hash installed third-party package binaries. A later reproducibility receipt can record package locations/build identities without altering this frozen run.

## Next Actual Control and Scope

First let the authorized production run finish. Then read the exclusive output's terminal report and all 256 expected checkpoints, verify hashes/payload tokens and manifest identity, replay aggregation, and inspect all six gates for both cases and both observers. Apply the explicit case-to-baseline geometry checks documented above as part of that read-only acceptance review. A partial run supports no angular pass claim.

If source or momentum gates fail on the new nodes, resolve that failure at those geometries before treating spatial differences as isolated angular error. If angular spatial gates fail while those controls pass, the next numerical control should increase azimuth order and include a phase-shifted grid, retaining source48/64 and same-node Fourier checks. Do not infer success from a small mixed difference alone.

If all angular gates pass, the next unresolved spatial control is **radial/polar refinement at fixed distance3**, using midpoint16 (with the rotation result retained) and a crossed design: radial-only, polar-only, and joint refinement, for example `(radial,polar)=(6,4),(4,6),(6,6)` against `(4,4)`. Freeze the chosen design separately before any later launch. Keep source48/64 and Fourier24/32 checks on each new geometry so source/momentum errors cannot silently reappear; spatial comparisons remain integrated comparisons across nonnested rules. This is a proposed subsequent control, not an action launched by this review.

Even an eventual pass establishes only source/azimuth control at fixed radial4/polar4 and a finite geodesic distance3 domain in z>0.4. Radial/polar/joint convergence, cutoff and panel qualification, independent image qualification on relevant geometries, domain/tail closure, collar completion, and the full state/metric/modular volume-plus-surface/matter/shape/counterterm/entropy objective remain unresolved. Neither the script nor this review establishes a full exterior result, certified error, novelty, or new physics.
