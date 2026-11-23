# Original source modes and first mean-field preflight

The later [integrated results](holographic_bulk_mean_window_results_20261024.md)
now complete the four prepared finite-window cases and their reviewed radial
postprocessing. The unstarted-integration statements below describe the
earlier preflight checkpoint, not the current execution status. Full
continuum accuracy and physical entropy remain unestablished.

2026-10-24. This records completed preparatory work toward the original
source-integrated Euclidean response. It does not claim that the integrated
response, original modular diagram or full reconstruction is complete.

## Exact finite-source basis change

The [protocol](holographic_bulk_source_modes_protocol_20261024.md) and
[seven-check report](../data/derived/holographic-bulk-source-modes-v1/report.json)
qualify the implemented continuous L2 Gram and full source-mode sum for
source orders8 and12. Four cases ran with four workers in59.46seconds.
Complete tensor sums agree with the unrotated prepared source within
3.50e-15 relative; the scalar quadratic product agrees within1.16e-15.
The two Gram transition quadratures differ by at most4.71e-17 relative.
Small negative numerical eigenvalues, as low as-1.14e-17, are retained
in the report and are not silently classified as exact null modes.

The [completed analytic model review](holographic_bulk_source_modes_review_20261024.md)
accepts the Gram normalization, exact all-mode identities and fixed-reference
Gaussian-ledger basis invariance. It supplies an H6 discarded-subspace trace
and spatially weighted L2 trace criterion for sufficient source/response
error bounds. Those constants and derivative Grams have not been numerically
enclosed; no truncated rank has a certified global response error here.
The earlier October15 source-compression feasibility argument is reused,
not claimed as a new discovery. This batch adds the explicit continuous
Gram, its implementation and the more explicit norm certificate.

The modes are linear combinations of the original capped Gaussian probes
of ONE scalar field. Spatial L2 orthogonality does not make their quantum
fluctuations statistically independent. All source coefficients, weights,
normal preparation and reference terms rotate together. The first mean
pilot retains all128 source8 ket modes and the reflected bra.

Truncation diagnostics show why a rank cannot be picked by appearance:
at source12, retaining32 modes changes the sampled total stress by up to
13.64%, while64 modes changes it by up to4.02e-4. The source8 rank64
L2 tail is1.52e-8, but that is not itself a derivative or response error.
The crossed sector retains the double mode sum over T(g_n,h_m); it cannot
be replaced by the separately summed diagonal mean stresses.

## Failed first Fourier-grid preflight, preserved

The [first finite-window protocol](holographic_bulk_mean_window_protocol_20261024.md)
builds continuous-source Fourier samples at periods32 and48, initially
with mesh1/16 in both directions. Build stages completed in4.97s and10.47s.
The [preflight](../data/derived/holographic-bulk-mean-preflight-v1/report.json)
terminated exit1 after31.68s. Three checks passed; the imaginary-leakage
check failed. No integration was launched under that failed receipt.

The L32 pack has a global conjugacy discrepancy4.34e-16, but a nearly
cancelling group of source modes amplified relative imaginary leakage to
1.02e-8, above the declared1e-10 limit. The L48 pack did not have this
defect. Inside the collar both boxes differ from the nonperiodic reference
by about0.456%; the weak box dependence motivated a separate frequency
diagnostic even though the original5e-3 point gate passed.

## Separate diagnosis and selected refinement

The [diagnosis protocol](holographic_bulk_mean_resolution_protocol_20261024.md)
and [five-check report](../data/derived/holographic-bulk-mean-resolution-v1/report.json)
retain16 direct original-source Fourier point sums at four y meshes and
two periods, avoiding the rotated-mode arithmetic for that comparison.
All checks pass; runtime20.93s with16 point jobs.

At y mesh1/32, the interior discrepancies are1.13e-4 and1.15e-4 for
periods32 and48. At mesh1/64 they fall to1.82e-5 and9.18e-6. Exterior
discrepancies stay3.04e-4 and9.08e-5 as y resolution increases. This
separates a frequency effect from a remaining finite-box effect at the
sampled points; it is not a global or integrated error certificate.

Projecting the existing L32 Fourier pack onto discrete Hermitian symmetry
in memory changes its global norm by2.23e-16 relative. The largest
individual relative correction is3.97e-9 in mode114, whose Fourier norm
is only9.09e-11. The corrected imaginary leakage is below1.10e-16 and
the two real stresses change by at most3.74e-16 relative. Thus the original
reality failure is a floating symmetry defect, not evidence for a complex
physical source. Both original packs and the failed receipt remain intact.

The [new rectangular protocol](holographic_bulk_mean_rectangular_protocol_20261024.md)
selects hx=1/16, hy=1/32 and explicit Hermitian projection, retaining every
source mode. It requires a stricter1e-3 point comparison plus the unchanged
reality/conjugacy checks before any integration. This remains a bounded
finite-window diagnostic with source quadrature, window/radial omissions,
image/frequency errors and contact/modular requirements explicitly open.

## Corrected preflight recovered and verified

The rectangular rect-v2 preflight completed with all five checks passing.
Its [saved report](../data/derived/holographic-bulk-mean-rectangular-preflight-rect-v2/report.json)
contains three observation points at each of two scalar periods. The largest
relative discrepancy against the nonperiodic reference is 8.38591417e-4
(0.08386%); maximum imaginary leakage is 1.24092e-16. These are sampled
implementation checks, not a bound on the integrated response or continuum
error. The reference uses the same finite source-center quadrature.

Both rectangular Fourier packs pass their five checks and retain all 128
source8 modes. Build times were 18.26 and 41.18 seconds; the preflight took
112.48 seconds. Its completed report was recovered after the earlier tool
output was lost; no duplicate preflight was launched.

The [checkpoint audit](../data/derived/holographic-bulk-mean-preflight-audit-20261024/report.json)
on October 24 at 15:48 UTC verified all 207 recorded input/output hash
entries across seven reports, hashing 63 unique files. The original failed
preflight retains its recorded hash and failed status. All four audit checks
pass. The audit verifies file integrity, not scientific validity by itself.

At the status check no holographic research process was running, and the
rect-v2 integrated-window output directory did not exist. Thus the four
period/radial-order integrated diagnostics remain unstarted. No integrated
mean response, physical modular diagram, entropy completion, new physics
or full string-theory embedding is established by this checkpoint.

The application goal was checked and remains active with the older scalar
AdS3 reconstruction objective. The user's approved broader reassessment is
recorded locally, but its three-direction comparison and resource decision
remain unfinished. Complete that decision before committing sustained
production. The bounded four-case diagnostic remains prepared under its
existing protocol if the selected route needs it. This status checkpoint
does not pause, complete or replace the application goal.
