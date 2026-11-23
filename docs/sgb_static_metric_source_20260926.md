# Static Metric-Response Source

Previous goal turn: progress (full scalar field/derivative check).
This batch implements the curvature-coupled source needed for metric response.
Known physics only; no corrected metric or gravitational spectrum yet.

## Conventions And Implementation

Archived2510.05208v2 Eqs8--14 specify

    16*pi*L = R - (grad phi)^2/2 + alpha*phi*GB,
    phi = alpha*vartheta, g = g0 + alpha^2*g1  (M=1).

The metric equation is trace-reversed: R_mu^nu = zeta*(Tbar_mu^nu-A_mu^nu),
with Tbar_mu^nu=(partial_mu vartheta)(partial^nu vartheta)/2.
At M=1 zeta=alpha^2. This alpha is NOT automatically the older A/4 convention;
do not mix stored EdGB-response couplings without the explicit conversion.

The new script computes Schwarzschild geometry in(t,r,u=cos(theta),phi),
signature(-+++), directly from its diagonal metric. Riemann convention:

    R^a_bcd = partial_c Gamma^a_db - partial_d Gamma^a_cb
              + Gamma^a_ce Gamma^e_db - Gamma^a_de Gamma^e_cb.

The generalized Kronecker delta in Eq11 is implemented using permutation signs,
not raised/lowered spacetime epsilon tensors. Its contraction gives C_mu^nu;
A=C-(trace C)/2*I. Form S_R=Tbar-A and then S_G=S_R-(trace S_R)/2*I.
The trace conversion is necessary before checking Einstein-source conservation.

## Executed Exact Checks

- All Ricci components vanish for the background metric.
- Riemann contraction gives48/r^6 in M=1 units.
- vartheta=2/r+2/r^2+8/(3r^3) satisfies box(vartheta)=-48/r^6.
- All four components of covariant divergence of S_G simplify to exactly zero.

All source matrix entries are stored symbolically in the report. For example,

    (S_G)_t^t = -(r^5+2r^4+52r^3+8r^2+16r-736)/r^9,
    (S_G)_r^r = (r^2+2r+4)(r^3-16r+40)/r^9.

These are coefficients of the leading metric response, not measured stress,
new physical matter or novel solutions. Conservation checks are necessary but
not sufficient: zero divergence cannot identify every possible conserved
normalization error. The action and explicit published contraction fix the
normalization; a static metric solution and independent comparison remain useful.

## Environment And Replay

The workspace .venv lacks SymPy; its initial invocation failed before work ran.
Used existing system python3 with SymPy1.12 instead; no environment modified.

    python3 scripts/sgb_static_metric_source.py --verify

Report: `data/derived/sgb-static-metric-source-v1/report.json`, including the
primary-source hash. No downloaded notebook/code executed.

## Next Concrete Work

Solve the static metric response from this source using asymptotic mass/time
normalization, then verify every linearized Einstein component, not just the
two radial equations used to construct the solution. Track coordinate gauge
and any horizon shift. This supplies an analytic regression test before
generalizing source assembly to the rotating scalar background. Do not mistake
this static check for a validation of the rotating tensor contractions.
Previous observational holds and heavy-field falsifications remain unchanged.
No new physics; broad goal active/incomplete.
