# Constant-shear benchmark results

October13,2026. Active full reconstruction objective unchanged.
See [protocol](holographic_bulk_shear_protocol_20261013.md) and
[derivation and next tensor gate](holographic_bulk_shear_argument_20261013.md).

## Verified evidence

Four production gates pass and a fresh full replay matches. Four focused
shear tests pass, including direct x-momentum quadrature for the finite-s
Jacobian. Two separate symbolic tests check the proposed nonzero-momentum
pure-AdS pullback geometry, not its quantum response. Eight immediate
production provenance hashes match. No full-suite run was performed;
historical failing reports/tests remain preserved.

Report: `data/derived/holographic-bulk-shear-v1/report.json`

SHA256: `f14584b2de8a0b2a9fb469a6a114f81f4aba67588657ef146496a47e7f98cb2d`

Maximum finite-s central-difference discrepancy, normalized by max(1,F0),
is 1.17734e-8. Source quadrature and source-position differences on that
same component scale are below 1.50e-9 and 5.67e-9. Spacing comparison is
at roundoff, not a certified continuum bound. Independent columns are
interpolated, then summed, preserving their linear relationship.

| ell | sqrt(2)*pi*F'_0 | Absolute change L64 to L128 |
| --- | --- | --- |
| .16 | .00692645206798 | 1.07948550116e-6 |
| .08 | .00146531394629 | 1.08199063092e-6 |
| .04 | .0000310995618707 | 1.08206801340e-6 |

Box comparisons use the same 257-position grid on both sides; the main
column uses513. At ell=.04, box sensitivity is about3.5% of the main
response. Passing raw-component gates is not proof that the remainder
has a precise continuum limit. Values are finite-part source responses,
not full renormalized gravitational stress or an entropy correction.

The unfiltered unit-source cylinder derivative at ell=.04 is
-4.37884000348e-6 for L64 and -5.47357103642e-7 for L128, consistent
with the analytically expected leading -3*zeta_R(3)/(pi*L^3) image term.
This is not a detected physical violation of shear invariance on the plane.
Direct comparison with the analytic image coefficient has relative
discrepancies between5.9e-6 and8.1e-5 over the six saved unfiltered cases;
at the smallest residual, double-precision cancellation limits refinement.

## Assessment and next action

The constant polarization agrees with direct finite metric variation,
but reviewer Volta identified an exact reduction F_s=exp(3s)*F_0(ell*exp(s)),
so F'_0=3F-V. It is an implementation/transport consistency check, not
an independent physical constraint beyond existing scalar data. Two
separate postproduction scaling tests check this reduction. The full
conformal-primary target still depends on the composite/reference scheme.
Both scaling tests pass: eight new focused tests total (four shear,
two geometry, two scaling), plus three previous radial-shape tests rerun.
Reviewer is closed; all production/replay sessions are terminal. Goal active.

Read-only reviewer Volta confirmed that the tempting metric-asymptotic
calculation is largely already archived: a vanishing ordinary FG z^2
coefficient cannot determine the complete source-dependent renormalized
canonical momentum. No duplicate calculation is counted as discovery.
The reviewer also confirmed the new transverse pullback geometry and
highlighted background Weyl-anomaly, source-weight and global-extension
requirements. These are retained explicitly in the argument.
Completed shear code review found no blocking bug. It confirmed the
Fourier weights, both caps, source normalization and image coefficient;
the reviewer inspected but did not rerun tests or replay. Its predicted
leading actual-source L64-to128 change,1.08206239e-6, agrees with the
saved finest1.08206801e-6. The column called operator includes x heat
variation and is not a DN-only variation.

Next use the explicit nonzero-momentum FG pullback in the argument to
construct the transverse mixed response at fixed embedding. Carry source,
cap, heat, reference and radial contact through the accompanying graph and
tangential transformations. Resolve the contact-inclusive Ward identity
and ordered limits before selecting the physical homogeneous completion.
The published selected modular integral and QES surface term remain
unreproduced; no full matter contribution is inferred by subtraction.

Replay: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/holographic_bulk_shear.py --verify`
