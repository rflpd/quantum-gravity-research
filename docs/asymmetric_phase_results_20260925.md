# Asymmetric Source Phase And Calibration Audit

## Reproduction

Source: https://arxiv.org/html/2502.03489v2, equations11-16 and experimental
parameters. Captured HTML hash6b3246946b126dd6588b7f4d7ec6794dc852f11d21e66a8cad6beb1a7a111ddd
verified against acquisition receipt. This is a2026preprint-version audit, not
a verified correction to the2025journal article.

The prose says3mm surface clearance, but its displayed d1 formula adds1mm.
The figure caption states0.6cm/s whereas the text states6cm/s for reaching10cm
in about1.67s. Both interpretations were retained without tuning geometry.

| Left surface gap | Hold rate rad/s | Hold phase rad | Ramp contribution rad | Total rad |
|---|---:|---:|---:|---:|
|1mm literal formula|.21940595|.87762380|.08864847|.96627227|
|3mm prose|.15167479|.60669915|.06772040|.67441955|

The3mm reading is consistent with the approximate quoted rate.152, hold.61,
ramps<.07 and total.675, allowing for rounded radii/constants/timing. It is not
an exact precision reproduction. The caption velocity gives1.002cm, versus
10.02cm using the text velocity. These checks support likely textual parameter
inconsistencies, not a novel theory, experimental failure or author-confirmed
erratum. No external review/contact occurred.

## Calibration Derivatives

For3mm, integrated classical-limit phase gradients, in variable order
(M1kg,M2kg,d1m,d2m), are

    (22.53740834, -11.26870417, -15.20229905, 10.74964875).

A midpoint displacement changes the two center distances oppositely, giving
-25.95194780rad/m. For a DIAGNOSTIC target of1% of the nominal full phase,
first-order one-at-a-time residual allowances are approximately .299g, .598g,
.444mm, .627mm, or .260mm for a midpoint shift. These are not measured
calibration uncertainties, simultaneous budgets or universal tolerances.

The full Schrödinger-phase gradients are

    (66.59130969, -16.43516609, -143.84076446, 23.16730390).

Thus controlling the classical cancellation is not enough to know the full
phase accurately: its left-distance sensitivity is substantially greater.
Use the full forward model and correlated geometry uncertainties before any
actual interpretation. No apparatus calibration covariance is available here.
Midpoint shifts, finite wavepacket sizes, nonspherical fields and3D trajectories
are not empirically bounded by this1D calculation. The paper itself reserves
the realistic3D apparatus analysis for future case studies.

## Verification And Decision

Analytic ramp integration agrees with independent numerical integration of
the potential difference to<1e-15rad for both readings. Classical cancellation
is<1e-16rad. Central differences verify analytic classical gradients to2.1e-10
relative; full-phase complex-step derivatives agree with central differences
to5.9e-9. Four tests pass, including source-exchange sign, symmetric null and
small-arm cubic expansion. Inputs/code/protocol/tests hashed before and after
execution. Design and full numeric results: data/derived/asymmetric-phase-audit-v1/.
No broader test suite rerun; no downloads/solver/active process.

The proposed discriminating phase is a standard Schrödinger prediction using
a Newtonian external potential. Reproducing it does NOT establish a quantized
gravitational field or a unification of GR and quantum theory. No empirical
discovery route is qualified by this batch.

Next bounded question: structural identifiability, not another parameter grid.
At one fixed geometry, can a proposed modification of the phase be separated
from an unknown source-distance or midpoint offset? Use the existing analytic
phase model to establish rank/degeneracy of the single-setting observation and
identify what additional calibrated setting or independent position measurement
would be necessary. Do not invent achievable measurement errors or call an
experimental design a completed measurement. Keep closed heavy-field production
and previous empirical data gates closed absent new evidence.
