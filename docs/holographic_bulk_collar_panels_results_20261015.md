# Resolving response panels and source quadrature

## Evidence that changes the next action

The previous full radial runs failed spatial convergence by29% even at
broad-panel order10. This turn holds the physical state/regulator fixed,
splits x,y into panels of width at most.25 (also splitting at cap joins),
and first checks two radial slices s=.08,.28 at both observation points.
This separates spatial integration error from source-quadrature error
before spending time on another radial integral.

The eight-job panel probe used source16, cutoff384, spatial orders3/5/7,
plus source24 at order7. It completed and exited1, retaining:

| Comparison | Maximum tensor change | Maximum trace change | Gate |
|---|---:|---:|---|
| panel order3->5 | .00217553 | .000277429 | tensor fail |
| panel order5->7 | .0000669175 | .0000188701 | pass |
| source16->24 at order7 | .0161916 | .000565893 | tensor fail |

Every threshold is1e-3, fixed before execution. The finer spatial check
passes at these two depths, but source resolution16 is not adequate for
the integrated tensor at that tolerance. Earlier pointwise source checks
did not cover this integrated observable. No global or integrated-radial
convergence follows from the two-depth panel checks.

The tensor absolute-integral / norm-of-signed-integral ratios are about
5.2-7.7 for source16; these quantify spatial cancellation, not catastrophic
machine-precision loss. Trace contributions at these sampled depths have
ratio1. The panel order5/7 grids have80x100 and112x140 spatial nodes.

Report: data/derived/holographic-bulk-collar-panel-probe-v1/report.json
SHA256 8b62727a05896265f901bd4011fd57c68a31a3c5d85e9b65924f8ea764122bb7.

## Tested implementation changes

Frozen predecessor scripts and reports were not edited. New
holographic_bulk_continuum_plane_blas.py makes real Fourier derivative
arrays contiguous and reuses C_dx times each radial multiplier across y
derivative orders. New holographic_bulk_euclidean_kernel_fast.py uses the
previously tested60-digit elementary fallback in place of hyp2f1 outside
the ordinary closed-form interval. Geometry and all five kernel structures
are unchanged. Tests compare new/old plane tensors, S and F, and kernel
contractions at near and far separated points. No altered source weights,
zero-mode deletion, fitted normalization or tolerance relaxation is used.

## Source partition and integration prerequisite

The source-order probe keeps spatial order7 and cutoff384, comparing
source24/32/48 at the same two depths. It splits each original ket source
array into four disjoint pieces and retains the paired reflected bra
indices, original weights and full radial/momentum prescription. The
responses are linear in the source sum after per-source Wick products.
Therefore piece responses add; individual source legs are NOT summed
before forming stress products. A small test reproduces the unsplit
tensor, S, F and total source weight without renormalization.

The source24 run also repeats the prior unsplit production result as a
matched-settings check. Per-part absolute-integral/cancellation figures
must not be summed as the true cancellation ratio of the combined source.
Only the tensor and scalar response contributions are added in the report.

holographic_bulk_collar_panel_integral.py is a prepared64-slice radial/
spatial runner with a strict source/panel prerequisite. Invoking it on the
current panel-probe report exits1 BEFORE creating outputs or scheduling
integration, because source16->24 failed. This is verified guard behavior,
not an executed or completed integrated response. A subsequent justified
runner must use a validated finer source and corresponding prerequisites,
not bypass this failure or quietly rerun source16.

## Independently derived alternative

Lagrange the 2nd,01a13e78-e264-7711-8804-a6d744b514d4, independently derived
the finite-square preparation weak form in
holographic_bulk_collar_weak_form_review_20261015.md. The useful first form
transfers div(f grad Wf) onto the smooth separated response kernel and
retains all four outer face fluxes. It removes explicit grad f and second
derivatives of Wf from the volume, but does not eliminate all source
derivatives under further integration by parts. Mixed-index factors and
the C/2 plus preparation trace signs are derived explicitly.

This is an analytic alternative, not a computed response, performance
claim or repair of source convergence. No numerical jobs were delegated;
reviewer CLOSED. Review SHA256:
9f2ab835db360d871574dd6ac5d763fb4633bd6b1ec96ec77ec226742868f05e.

## Completed source24/32/48 probe

All24 partition jobs completed. Report exits1 and retains:

| Source refinement | Maximum tensor change | Maximum trace change | Gate |
|---|---:|---:|---|
| source24->32 | .00717888 | .000195183 | tensor fail |
| source32->48 | .00105856 | .0000132400 | tensor fail |

The last tensor change is just above1e-3; it is still a failure. No threshold
was relaxed. The partitioned source24 production agrees with the earlier
unsplit run to5.29364e-15 relative tensor error and zero reported trace
difference. Input hashes22 verified against current files, not full replay.

Report: data/derived/holographic-bulk-collar-source-probe-v1/report.json
SHA256 f89306439173d30fa962a31676dbb4ee21242f96741bb0220c52a353df66028a.

The order64 supplement uses eight paired partitions per depth plus two
matched source48 partition controls,18 jobs. To avoid building every source
amplitude in every worker, holographic_bulk_source_partition_build.py builds
the radial/momentum operators independently and constructs amplitudes only
for the assigned original source nodes. A unit test compares its parameters,
amplitudes and actual plane contractions to full construction then slicing.
It preserves original source weights and bra/ket pairing, without rescaling.

All18 jobs completed, report exit0. Source48->64 maximum relative tensor
change1.22895e-4 and trace7.21934e-7 pass the unchanged1e-3 thresholds.
Both matched source48 partition controls have zero reported difference;
the source64 summed weight agrees with the unsplit quadrature exactly to
reported precision,0.06356570838083163. The source32->48 failure remains
intact and was not reclassified. Current evidence supports source64 for
these two slices at fixed panel/momentum settings, not a whole-domain bound.

Report: data/derived/holographic-bulk-collar-source64-v1/report.json
SHA256 697367a310fbdd51ae23bd10767297dea348015c772bde39f0467e2210bbd8a2.

## Required subsequent checks

Now that the finer source passes these slice gates, next test momentum order/cutoff on the SAME
finite-square observable before promoting it to a radial integral. Earlier
pointwise scalar/source tests at x=.3 do not certify Fourier integration
throughout x/y[-2,2], especially when the source centers and observation
coordinates are far apart. Initial planned comparisons are momentum
order12->16->24 and cutoff384->512 with unchanged state and source weights;
retain failures and use the same1e-3 observable criterion. Couple the
validated spatial/source/momentum choices before integrated-radial checks.
Source64 convergence at two depths, even if successful, is not a uniform
source or momentum error bound. Full spatial tails, exterior TT response,
metric/Einstein checks and the entropy ledger remain required.

## Reproduction and checkpoint

All50 numerical jobs completed (8 panel probes,24 initial source partitions,
18 source64/control partitions), with up to24 independent single-BLAS-thread
workers. Nine focused tests pass in the final combined run, covering fast
plane/kernel equivalence, partitioning, direct partition construction and
prior coefficient/kernel/real-plane controls. No whole historical-suite
pass is claimed. Reports'18/22/26 input hashes verified, not full replay.
The independently derived weak form has not been numerically implemented.

In a separate workspace with corresponding output directories absent:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_panel_probe.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_source_probe.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_source64.py

The first two commands should exit1 after writing their failed-gate reports;
the last exits0. Run them independently, not through shell success chaining.
The prepared panel_integral runner still refuses the original source16
prerequisite and creates no output directory. It is NOT a completed radial
integration or a suitable bypass for the new source64 configuration.

Prior/current turns progress. Current authoritative improvement is passing
fine spatial and source slice comparisons after retaining failed coarse
ones. It does not repair the older full-radial amplitudes retroactively.
All owned processes terminal; reviewer closed; full goal ACTIVE.
