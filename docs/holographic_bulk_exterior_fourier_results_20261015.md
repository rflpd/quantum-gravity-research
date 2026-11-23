# Exterior Fourier controls and discrepancy diagnosis

## Status and scope

The previous status-only turn added no research evidence beyond rerunning six
unit tests. This goal turn made concrete progress: completed the matched
integrated response control, independently replayed its receipts and totals,
localized a failed comparison, and refined the direct-image calculation on
the largest-discrepancy chunk. All owned sessions are terminal.

The full bulk reconstruction goal remains ACTIVE and unchanged. These are
finite-regulator, finite-source, partial-domain controls, not a complete metric,
modular volume/surface reproduction, matter entropy or new-physics result.

## Evaluator evidence inherited and checked

The Fourier ring evaluator retains original source legs and weights, fixed
Q36=0.9991528223929708, paired planar points and continuous (not periodic)
momentum quadrature. No compression or source renormalization is used.
See the frozen ring protocol and independent static review dated October15.

The ring-control report is
`data/derived/holographic-bulk-exterior-fourier-ring-control-v1/report.json`,
SHA256 `2e7a1a6df8ea22c8e2585d2f2b8c9fb75d54cbff7927d8eefdc49076f597d196`.
Its 69 input and 76 artifact hashes were checked in the matched-run preflight.
It retains failed coarse direct-image20/40 and Fourier16->24 geometry gates.
Fine local and geometry24->32 gates pass only at the sampled locations.

One four-point evaluation benchmark, source8 at z=.8, took .142776s with
Fourier16 versus 9.678969s with direct12/16: ratio67.7912. Setup excluded;
one numerical thread, one sample, not a whole-solver speedup. Fourier versus
direct20/28 tensor relative difference was 2.51755e-9 at these points.

## Matched response: complete, one failed gate retained

Runner: `scripts/holographic_bulk_exterior_fourier_response_control.py`.
Protocol: `holographic_bulk_exterior_fourier_response_protocol_20261015.md`.
Session1518 finished exit1 after all256 ring jobs (orders24 and32 per ring),
32 worker processes with each numerical library restricted to one thread.
Report: `data/derived/holographic-bulk-exterior-fourier-response-control-v1/report.json`.
SHA256 `acb2506e3478284896a1c56bd99594e1789f733d0a743ca9f3335dc243b2602d`.
75 input and257 artifact hashes verified. Original saved node arrays and
volumes from baseline, source12, azimuth12 and distance6 cases, both observers.

Max relative differences, fixed threshold1e-3:

| Diagnostic | Maximum | Result |
| --- | ---: | --- |
| Integrated Fourier24->32 | 2.9472196653e-10 | pass |
| Ring stress24->32 | 5.1700493792e-4 | pass |
| Ring square24->32 | 1.6763486210e-4 | pass |
| Legacy image8/8 versus Fourier32 | 1.6618475915e-3 | FAIL |

The failed legacy comparison is the distance6 case at observer(.8,.3,.4),
absolute tensor difference2.0935592284e-5. Other seven comparisons pass the
declared threshold, ranging from2.00786e-4 to6.73925e-4 relative.
Do not relabel this run as passing because only one comparison failed.
Momentum agreement is not a Fourier cutoff, continuous source or full-space
error certificate. The original pilot's large source/angular failures remain.

## Replay and discrepancy localization

Runner: `scripts/holographic_bulk_exterior_fourier_response_replay.py`.
Report: `data/derived/holographic-bulk-exterior-fourier-response-replay-v1/report.json`.
SHA256 `335462c19ab2ac873199206f7be2d804c3cdc553fd38eaf2c84da8482016e4cd`.
Session78837 finished exit0. Verified all256 response and336 legacy payload
digests and manifest identities; response reaggregation exactly matches the
stored report. Additional explicit check confirms every new normalization is
the declared Q36, not merely consistent within each case. Legacy node ordering
matches exactly. Reconstructed chunk discrepancies recover total discrepancies
to absolute1e-15; no underlying checkpoint was changed.

Largest chunk: domain-0-00160, indices160:176, 16 points with depths
.4284579348 through .5845316925. Difference norm2.0243045165e-5.
Ranking by individual norms does not account for vector cancellation, so this
is a diagnostic localization, not a rigorous fraction of total error.

## Targeted direct-image refinement

Runner: `scripts/holographic_bulk_exterior_image_discrepancy_probe.py`.
The selection is explicitly a posteriori: refine the largest discrepant chunk,
retaining all16 nodes, volumes, source8, radial36 and Q36. Compare direct
orders12/16 and20/28 against Fourier32 on those nodes. No gate or frozen input
is edited. This does not recompute the whole domain with higher image orders.

Session69307 finished exit0, all32 node/configuration jobs, 32 workers.
Report: `data/derived/holographic-bulk-exterior-image-discrepancy-probe-v1/report.json`.
SHA256 `fabcb910b7c6fd9a682d81954f170a4dfff9c1395dcd9f2f7549d4ca332e241e`.
Five direct input hashes,33 artifact hashes and32 payload digests verified;
input report hashes lead to the previously verified dependency closures.
Both refined totals replay exactly. All source masses .06194184551488516
and all Q36 normalizations agree.

| Image x/y order | Absolute discrepancy | Relative discrepancy |
| --- | ---: | ---: |
| 8/8 (legacy) | 2.0243045165e-5 | .0020441164482 |
| 12/16 | 4.7231631378e-6 | .0004769388883 |
| 20/28 | 1.0378733479e-6 | .0001048031047 |

The approximately19.5-fold reduction supports coarse image quadrature as a
contributor at this chunk. It is neither proof of the Fourier continuum limit
nor clearance of the failed whole-domain gate. The selected refined chunk
passes its1e-3 diagnostic threshold. Do not splice it into the old total and
call the full calculation converged.

## Tests and remaining work

21 focused tests pass (15.62s): Fourier ring6, separate derivative/KG2,
matched response6, disjoint shell geometry7. This is not the full historical
suite. The derivative test supplement was not in the original ring manifest;
its SHA256 is `3206ebad462c2050c860e57f6f71d77d04025a7e483f4d5231725b423381e99c`.

Next, qualify the evaluator on finer-source/finer-spatial nodes, using matched
direct-image controls near the collar boundary and independent momentum
cutoff/panel checks. Proceed to source16/24 and jointly refined angular/radial
integration with disjoint fixed radial shells. Source8/12 and the existing
coarse geometry remain insufficient; passing backend agreement does not fix
that. Do not infer that order24 suffices at larger lateral coordinates or deep
z merely because the present distance6 samples pass.

Maintain the full completion acceptance sequence in
`holographic_bulk_completion_acceptance_20261015.md`: collar spatial/depth
controls, exterior source/angular/domain controls, full physical metric with
trace once, actual modular volume AND surface, state mapping, independently
challenged matter feasibility, same-order shape/counterterms/entropy, and only
then an unfitted comparison with the frozen replica coefficients. Ideal
continuous-source tail bounds cannot be attached directly to an unresolved
finite quadrature. No completion, novelty, empirical evidence or unification
is claimed.
