# All-field mixed-current comparison contract

At x=.4,t=.7,field scale1 on the established curved one-coordinate profiles,
compare omega=delta_a Theta_metric-delta_h Theta_EM with the boundary current
of the independently differentiated scalar action Hessian. Metric mode h00
and gauge mode delta A_y are the established polynomials. No on-shell claim.

Before execution:50 digits,u order12; outer variation steps .002,.001 and
inner coefficient steps1e-4,5e-5. Run combinations(.002,5e-5),(.001,1e-4),
(.001,5e-5) to separate errors. Require route agreement, outer-step change
and inner-step change<1e-5 normalized by max(1,|canonical omega|). Deleting
ordered-H contribution from EM potential must fail>1e-7. Retain failures;
no automatic tolerance relaxation. Scalar action coefficients C_ij have
i=0..2 metric derivatives,j=1..3 gauge derivatives, and coordinate derivatives
through max(i-1,j-1), including entries expected to vanish.

31 independent tasks, up to32 single-native-thread processes. 100GiB reserve,
1MiB output budget; no downloads, installs or deletion. Retain all task values,
source/contract hashes and decision replay; refuse overwrite. This compares
current values, not yet their curved divergence against the bulk Euler identity,
and does not integrate proper time or establish a physical energy flux.
