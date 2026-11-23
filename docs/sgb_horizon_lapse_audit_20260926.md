# Horizon Lapse Audit

## Purpose

Independently derive the first-order surface-gravity coefficient used in the
rotating fits, rather than assuming the inherited K(r,u) derivative formula is
correct. Check the leading coordinate pole in a local ingoing transformation.
This is a known-geometry consistency test, not a new physics result.

## Derivation

Write the stationary circular metric as

    ds^2 = -N^2 dt^2 + g_phiphi (dphi - omega dt)^2
           + g_rr dr^2 + g_uu du^2
    N^2 = -g_tt + g_tphi^2/g_phiphi
    omega = -g_tphi/g_phiphi

Let epsilon=r-p, where p=r_plus, and use M=1, a^2=p(2-p), 1<p<2.
Assume smooth Taylor fields, a fixed null horizon, and a nonextremal background.
Then N^2=A(u)*epsilon+O(epsilon^2), and
g_rr=B(u)/epsilon+O(1). Proper radial distance to leading order is
rho=2*sqrt(B*epsilon), so N^2=(A/(4B))*rho^2 and kappa^2=A/(4B).
This derivation requires a smooth stationary horizon with the appropriate
constant angular velocity, not merely a zero of a coordinate component.

With Sigma_H=p^2+a^2*u^2:

    A0 = Sigma_H * (p-1)/(2*p^2)
    B0 = Sigma_H / (2*(p-1))
    kappa0 = (p-1)/(2*p)
    B1 = B0*H3
    kappa1 = (A1/B0 - A0*B1/B0^2)/(8*kappa0)

The script derives A1 by directly differentiating the perturbed metric lapse.
Symbolic algebra proves it equals the existing solver expression and recovers
the fixed-horizon null relation. No numerical fitting is used for these identities.

For C=1/(2*kappa), locally use

    dt = dv - C/epsilon dr
    dphi = dpsi - Omega_H*C/epsilon dr

Constant C and Omega_H make these ordinary radial coordinate shifts.
Because omega-Omega_H=O(epsilon), the angular square contributes no radial pole.
The remaining simple radial pole has coefficient B-A*C^2. Its first-order
coefficient B1-A1*C0^2-2*A0*C0*C1 vanishes symbolically when
C1=-kappa1/(2*kappa0^2). A nonzero horizon lapse would instead produce a double
pole, so the null condition is essential. Omitting C1 leaves a generically
nonzero simple pole; the explicit negative-control value is 7/3.

## Executed Checks

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_horizon_lapse_audit.py`

For all twelve stored refinement fits, compare the independently derived
kappa1 expression against the production row formula at 43 angles. Maximum
absolute difference is 2.203e-13, below the 1e-9 sampled comparison tolerance.
The symbolic identities are exact. Inputs and scripts are hashed in
`data/derived/sgb-horizon-lapse-audit-v1/report.json`.

Use `--verify` to repeat the symbolic and numerical checks against the report.

## Limits And Next Work

This supports the implemented kappa coefficient and leading-pole cancellation
under the stated smoothness and nonextremality assumptions. It does not prove
the numerical fields solve the equations, possess bounded curvature everywhere,
or admit a globally regular extension. It does not test the extremal limit.
Finite remaining ingoing metric terms and their derivatives have not been
audited here. The stationary scalar source and perturbative metric ansatz are
still inherited, not independently rederived from the action in this batch.

Continue with denser clustered collocation, separate angular/radial refinement,
and field/derivative stability checks. The rotating metric remains unqualified;
no ringdown or observational inference is justified yet.
