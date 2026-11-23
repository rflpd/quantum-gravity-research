# Static Metric Correction Regression

Previous goal turn: progress (exact static metric-source/conservation check).
This batch solves the static response to the implemented published source.
It is a known-physics regression, not a new black-hole solution claim.

## Fixed Conventions

M_ADM=1, zeta=alpha^2 at M=1 for the action
16*pi*L=R-(grad phi)^2/2+alpha*phi*GB. Areal radius r and time normalized
at infinity. Work ONLY to first order in zeta:

    ds2 = -exp(2*zeta*psi1)*F*dt2 + dr2/F + r2*dOmega2,
    F = 1 - 2*(1+zeta*m1)/r.

From the stored Einstein source S, integrate

    m1' = -r2*S_t^t/2,
    psi1' = r*(S_r^r-S_t^t)/(2*(1-2/r)).

Set m1(infinity)=psi1(infinity)=0. This fixes the mass-shift and time-rescaling
integration freedoms; it is not a freely chosen observational prior.

## Result

    m1 = -(15r5+15r4+260r3+30r2+48r-1840)/(30r6),
    psi1 = -(15r4+40r3+210r2+384r+720)/(30r6).

Here r5 means r^5, etc. Exact machine-readable SymPy expressions for these
functions, F1, gtt1 and grr1 are in the report.

At fixed ADM mass the formal leading horizon and surface gravity are

    r_H = 2 - (49/40)*zeta + O(zeta^2),
    kappa = 1/4 + (73/480)*zeta + O(zeta^2).

These are predictions of the assumed classical effective theory, not measured
shifts and not quantum-gravity discoveries. They are not justified at arbitrary
coupling. No independent published-solution coefficient comparison yet performed.

## Checks Actually Executed

`scripts/sgb_static_metric_solution.py` constructs Christoffels and Ricci for
general F(r),psi(r) from the metric, obtains the mixed Einstein tensor, then
substitutes the integrated solution and differentiates at zeta=0.
ALL16source-subtracted components simplify to zero, including both angular
components not used in the integration. Asymptotic normalization limits also
vanish exactly. Input source-report SHA256 is retained in the new artifact.

This is independent tensor assembly for the check, but not an independent
derivation of the physical action/source. The check can detect integration and
tensor-assembly inconsistencies; it cannot establish observational validity.

## Coordinate Caution

The perturbative grr1 has a double pole at the old r=2. Expanding1/F around the
unshifted Schwarzschild horizon is nonuniform; this alone is not a physical
singularity. At the formal level the ingoing transformation gives

    ds2 = -exp(2*psi)*F*dv2 + 2*exp(psi)*dv*dr + r2*dOmega2,

whose displayed coefficients have finite leading corrections at r=2.
A full curvature/horizon-regularity audit is not claimed here. The paper's
fixed-coordinate-horizon ansatz uses a different radial gauge; do not compare
individual metric coefficients without an explicit transformation.

## Replay And Next Work

    python3 scripts/sgb_static_metric_solution.py --verify

Uses existing system SymPy1.12. Exact replay passes; artifact:
`data/derived/sgb-static-metric-solution-v1/report.json`.

Next generalize SOURCE assembly, not the solution by interpolation, to Kerr
with the validated scalar coefficients. Check Ricci-flat geometry, Riemann
conventions and covariant source conservation at exterior points while refining
derivatives. Reproduce this static source as spin approaches0. Only then tackle
the coupled rotating metric equations and their gauge/boundary constraints.
No observation fit or gravitational QNM is unlocked yet. Broad goal incomplete;
previous heavy-field falsifications remain closed.
