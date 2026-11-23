# Physical mode inventory contract

Audit existing six-field primitive slots at r=2,theta=1,eta=.5. Reuse the
frozen hypothetical species: coupling=.3,m*r_plus=1000,chi_h=1. Strict
one-loop about RN remains the expansion; no resummation or production run.

With canonical Maxwell -F^2/4 and Einstein R/(2*kappa^2), define
q=chi_h*(m*r_plus)^2/coupling and kappa_bar^2=2*eta/q^2.
All canonical gauge jets must be multiplied by coupling/(m*r_plus)^2
before use in the mass-scaled kernel, not merely the background charge.
Metric jets are unchanged; covariant_jet mass argument is m*r_plus.

Inspect every stored profile direction, reporting primitive support and
the coordinate F Pfaffian's linear change. Do not call a nonzero Pfaffian
an instability, a loop result, or evidence of black-hole activity.
Use50digits and1e-40 only to classify numerically nonzero Pfaffian changes;
check the relevant nonzero coefficients independently using harmonics.
Retain actual zero support; unused local-density slots may still be needed
by later spatial derivatives in field equations/current construction.

One serial lightweight inventory, no proper-time kernel calls or downloads.
Budget1MiB output,100GiB reserve; no frozen dependencies edited. Retain
source hashes and refuse receipt overwrite. The outcome selects the next
missing physical derivative test, not an observable or discovery.
