# Total finite-map sourced gauge balance

Continue the verified two RT charge forms. Use the same actual preparation
and total linearized map with cutoff1 over the closed finite wedge.
G=1, coordinates(t,z,x), epsilon_tzx=-z^-3, omega_P(A,B)=delta_B theta(A)
-delta_A theta(B). Hold the other covariant tangent and its coordinate
derivatives fixed in each variation of theta. Compute that variation by
centered differences of the full metric-dependent potential, step1e-3.

Use h=h_part, H=h_comp=h+Lie_gamma g, A=Lie_K h, B=Lie_K H,
zeta=[K,gamma]. Sources are T_h=h/(16pi), T_B=A/(16pi), NOT B/(16pi).
Compute full scalar derivatives through order4 and metric second jets
before restricting to t=0. K is nonzero in the interior; do not reuse
RT-only derivatives there. Keep both charges and both matter terms.

Finite region z>=wall, z^2+x^2<=R^2 has slice orientation -dz wedge dx.
For coordinate-positive dz dx integration, LHS=-integral omega_zx;
bulk RHS=integral(M_zeta-M_gamma)_zx. Let q=-k_zeta(h)+k_gamma(B).
Bottom is increasingx, contribution integral q_x dx; RT decreasesY,
contribution -integral_positiveY q(u)dY. Compare LHS to all four terms.

Initial local samples(z,x)=(.12,.05),(.23,-.08),(.32,.03): check
omega_zx=(d q)_zx-M_zeta+M_gamma using centered spatial derivatives
step5e-5, relative1e-5. This is distinct from integrated quadrature.

Production walls .04,.08; quadrature orders12,18,24; source24x48,
radial16. Use x=R sin(theta), theta between +/-acos(wall/R),
z=wall+(R cos(theta)-wall)*v. Include RT and bottom independently.
Gate finest balance relative<2e-5; order18/24 LHS change<2e-5;
at wall=.08 source32x64/radial24 and potential-step5e-4 changes<2e-5.
Dropping bulk stress must change balance by>1e-4 relative; report bottom
omission without requiring a preselected size. Preserve any failures.

No finite-domain identity proves the physical inverse, source/reference
contacts, endpoint exhaustion, full modular contour or entropy. Do not
reinterpret that scope if a numerical gate passes or fails.
