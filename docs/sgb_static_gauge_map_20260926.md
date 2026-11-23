# Static Gauge And Boundary Contract

Previous goal turn: progress (interior linearized metric operator).
This batch establishes the gauge map needed for a four-function global ansatz.
No new physics or rotating metric solution.

## Transformation

Use the pullback R_areal=r+zeta*xi(r), keeping time unchanged. Then

    H1 = gtt1 - xi*f',
    hrr = -F1/f^2 - xi*f'/f^2 + 2*xi'/f,
    H3 = H4 = 2*xi/r,  f=1-2/r.

Imposing hrr=H3/f gives

    r(r-2)*xi' - (r-1)*xi = r^2*F1/2.

A trial with constant and inverse powers only had no solution. Including the
radial-scaling term gives the exact particular solution

    xi = -(1117r6-1117r5+19r4+404r3+5510r2+8176r+12880)/(2310r5).

The homogeneous freedom is C*sqrt(r(r-2)). The rational particular solution is
analytic at r=2. Nonzero C adds square-root behavior there, incompatible with
the chosen smooth metric-function representation. This selects C=0 for that
representation; it does not prove every possible coordinate choice is invalid.

## Asymptotics Are Not All Zero

For the smooth branch,

    xi/r -> -1117/2310,
    H3(infinity)=H4(infinity)=-1117/1155,
    coefficient of1/r in H3 = +1117/1155,
    H1(infinity)=0.

These match the static H3/H4 relation in archived2510.05208v2 Eq22, with M=1.
The physical radial distance is not asymptotically the coordinate r. The
geometric Misner-Sharp mass, R*(1-g^rr*(dR/dr)^2)/2, gives exactly the same
first-order m1 as the areal-gauge solution and tends to ADM mass1.

Setting xi/r->0 instead would require C=1117/2310, reintroducing the square-root
horizon term. Do not impose zero metric-function values at infinity alongside
analytic horizon behavior merely because Cartesian asymptotics feel familiar.
Use the paper's actual asymptotic mass/spin relations and the coordinate map.

## Horizon Checks

H1(2)=0 and H3,H4 are finite: the coordinate horizon remains r=2.
The areal shift is xi(2)=-49/40, identical to the earlier result. The transformed
surface-gravity coefficient is

    kappa1 = -(H1'(2)+f'(2)*H3(2))/4 =73/480.

Thus the differing coordinate horizon descriptions do not change these physical
quantities at the retained perturbative order. No finite-coupling extrapolation.

H2 is invisible at exactly a=0 because its t/phi prefactor vanishes. This static
test cannot determine H2, nor validate a rule for the rotating angular momentum.

## Verification And Next Step

The script solves polynomial coefficient equations, checks the differential
equation and homogeneous mode, transformed rr/angular equality, asymptotic
relations, geometric mass and horizon quantities symbolically.

    python3 scripts/sgb_static_gauge_map.py --verify

Artifact: `data/derived/sgb-static-gauge-map-v1/report.json`; exact input hash
and Hfunctions retained. Existing system SymPy1.12, no environment changes.

Next construct a STATIC constrained collocation pilot in this gauge, using the
known Hfunctions as a full boundary/rank regression. Explicitly exclude the
undetermined H2 static degree of freedom. Require convergence of source residuals,
boundary constraints and mass/horizon invariants before adding rotational
couplings. This prevents a spurious overconstrained rotating solver.
Ultimate goal remains incomplete; observational holds unchanged.
