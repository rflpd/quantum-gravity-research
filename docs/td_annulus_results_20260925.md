# Fixed Annulus Noise Feasibility Result

## Plain-Language Purpose

We tested whether the Gaussian Tilloy-Diosi least-decoherence model predicts
detectable random twisting of the published Lee torsion-balance geometry.
This is a conditional test of an existing nonrelativistic model connecting
gravity and quantum dynamics, not a derivation of a theory of everything.

## Result And Scope

At the declared diagnostic sigma=100um, idealized two-annulus density with
54um thickness and contrast19300kg/m3 gives I=0.0014933875958007725kg^2/m.
One-sided TD torque PSD is2.102250284143303e-47N^2m^2/Hz. Its ratio to the
conditional thermal budget8.386349200992e-31 is2.50675262114608e-17.
That is about4e16 times smaller in POWER, not in amplitude.

This apparatus is unpromising at this fixed scale under these assumptions.
Stop this fixed-point empirical pursuit; do not spend more time obtaining
PSD bins to constrain a signal so far below this budget. This is NOT a
falsification of TD, an exclusion of other sigma values, a sensitivity result
for all apparatus, or a bound from measured noise. No new physics discovered.
The idealized geometry is from the published CSL analysis, not a faithful
reconstruction of every measured imperfection in the real apparatus.

## Numerical Audit

The original384/768-q-node pass returned small order changes but raised
IntegrationWarnings in the vertical integral. Its `passed:true` flag did not
cover those warnings and is NOT authoritative. Preserve v1 and its runner.
An analytic subtraction of the narrow Lorentzian was introduced for v2;
the stricter run then failed with a roundoff warning at high order. Preserve
its partial outputs and runner. Neither failed attempt is discarded.

Final v3 subtracts the known integral pi*erfcx(q)/q, integrates the smooth
finite-thickness correction, uses a stable small-argument series and marks
q as a quadrature breakpoint. Vertical correction absolute tolerance1e-10
is recorded in the runner. Executed with `-W error`; terminal exit0.

At q/radial orders768/160 and1152/240, total relative change is1.7642e-6.
Included harmonics above1000 contribute2.6847e-11 of total (maxmode1500).
This is a tail diagnostic, not a rigorous bound on every omitted mode.
Ten focused tests pass: analytic vertical thin limit, independent direct
vertical quadrature, angular coefficient, disjoint ideal harmonic sets,
earlier TD normalization and noise-convention controls.

Authoritative output: `data/derived/td-annulus-kernel-v3/report.json` and
per-annulus files. Earlier versions v1/v2 are superseded. Script:
`scripts/td_annulus_kernel.py`; tests: `tests/test_td_annulus_kernel.py`.
The original protocol remains immutable and describes the initial orders;
this report records the bounded numerical repair and higher orders.

## Research Direction

This closes the local Lee/TD100um sensitivity exercise. Reopening requires
a concrete new sensitivity argument, not another unmotivated parameter grid.
The broader objective remains unresolved. Next route selection must start
with an identifiable observable, a plausible signal-to-noise scale, and
available validation inputs BEFORE a long derivation or data campaign.
Keep the earlier heavy-field and thesis-only force-replay closures in force.
No next discovery route is selected by this report. No active processes remain.
