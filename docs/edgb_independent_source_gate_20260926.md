# Independent Spectrum Source Gate

Previous goal turn: progress, with a completed two-mode response calculation.
This batch identifies the comparison inputs and convention map. No new event
fit or independent numerical spectrum comparison has yet been performed.

## Available Predictions

[Blazquez-Salcedo et al. v2](https://arxiv.org/html/2412.17073v2) supplies
nonperturbative rotating EGBd spectra. Its action has alpha*exp(-varphi)*GB,
with canonical scalar kinetic normalization and gamma=1. The sixteen appendix
tables use M_z=2. In particular l=3 here is 320, NOT the 330 needed by our
current pair. Tables 1,5,9,13 can check the polar 220 branch at matching spins;
they do not validate our whole pair. The arXiv revision is March 2025;
the rendered August 2026 date is not a new version.

[Chung and Yunes v2](https://arxiv.org/html/2406.11986v2) provides leading
shift-symmetric scalar-GB corrections for 220,330,210, separated by parity,
with tabulated numerical values and polynomial fits. Its action, equations
1,6,10, and comparison section VI.4 establish the small-coupling correspondence.
Prefer direct numerical rows at common spins to introducing fit interpolation.
The reported numerical uncertainties are not full physical truncation bounds.
The unavailable v3 URL was an initial lookup error; the abstract confirms v2.

Both HTML sources were acquired, 1,634,901 bytes total, each capped at 4 MiB.
Receipts contain versioned URLs, server dates, sizes and SHA256. Structured
table inventories contain 16 and 6 tables. Offline hash/inventory replay passes.
The extracted GitHub links are HTML infrastructure links, not solver code.

## Coupling Map Derived From Actions

Use A for alpha_GB in our Pierini-Gualtieri convention and B for the coupling
in the other two actions. The kinetic normalization is identical.

For the exponential theories the field change phi=-varphi gives exactly
B=A/4 in the vacuum action. For the linear METRICS theory, expanding
exp(phi)=1+phi+... around asymptotic phi=0 removes the constant topological
term from local field equations; the linear interaction likewise has B=A/4.
This is a leading gravitational-led comparison, not finite-coupling equivalence
of the linear and exponential theories or an equivalence of scalar-led modes.

    q_ours = (A/M^2)^2
    zeta_METRICS = (B/M^2)^2 = q_ours/16
    d(M omega)/dq_ours = omega_METRICS^(1)/16
    xi_nonperturbative = B/M^2 = sqrt(q_ours)/4

The relation follows from matching coefficients, not from matching similarly
named symbols. The METRICS footnote 7 wording for the dimensionless relation
appears inverted relative to its action; its Eq.131 coefficients instead agree
with the action-derived factor: 16*(-0.01406)=-0.22496. That example uses the
older polynomial-fit coefficient, not the -0.01411 Table5 Taylor coefficient
used in our latest script. Preserve this distinction in the comparison.
This is a convention audit, not a new physical result or verified code bug.

## Event Gate

The existing [target audit](target_selection_results_20260922.md) retains a
GW240621_195059 spectroscopy contamination caveat. Do not confuse that event
with GW240621_214041 returned by an event-name search.

The [LVK GW250114 paper](https://arxiv.org/abs/2509.08099) describes 220/221
ringdown tests and an IMR-based 440 constraint. These results do not supply
an independently resolved 330 measurement for our particular pair. This is
not proof that 330 cannot be constrained in any event; event selection is
still open. No existing sampler was restarted.

## Next Bounded Calculation

Extract polar 220/330 METRICS rows at spins 0.2 and 0.5, verify their column
labels and complex-frequency signs, divide corrections by 16, and compare
to the frozen Taylor/Pade responses. Evaluate the mass/spin-projected
discrepancy using the same stored Kerr nuisance matrix construction, with
published numerical uncertainties clearly separate from theory errors.
Do not interpolate 0.68 before testing exact common grid points.

Reproduce source checks:

    .venv/bin/python scripts/edgb_independent_sources.py

Artifacts: `data/raw/edgb-independent-sources-v1/`.
No upstream code executed, no live jobs, no new physics. Goal remains active.
