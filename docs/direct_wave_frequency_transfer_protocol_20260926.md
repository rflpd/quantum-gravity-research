# Frequency Transfer Protocol

Declared before running the new independent controls. Frequencies omega0.2 and
0.7 have existing local angular/source work, but were not used for the recent
independent-solver tuning at+/-0.5. They are transfer checks, not blind discovery
data or newly acquired observations.

Freeze physical spin0.7,s=-2,l=m=2, direct ISEM explicit controls xm=-1,rhom=1,
tol1e-14,N64/80, all expansion/transformation flags false. No selector or GSN
fallback. Five smoke radii: horizon gaps1e-5,1e-4,1e-3,.01, and r1.8. Use the
existing independently implemented MST radial values and local IN/GSN UP
Wronskian at r2.2,2.5,3. Reference uncertainty remains a limitation.

Acceptance thresholds unchanged: relative radial/derivative/incidence and
cross-N changes<1e-6, angular eigenvalue difference<1e-10, transmission error
<1e-12, split mismatch<1e-8, no warnings. Require Wronskian constancy<1e-8.
Record all failures and do not select only the passing frequency. Four jobs,
four single-thread workers,180seconds each, process-group cleanup on timeout.

Input angular values are reused from `direct-wave-frequency-gate-v1/angular.json`.
Its recorded cutoff errors are0 at0.2 and5.552e-17 at0.7; those are convergence
diagnostics, not independent proofs of exact eigenfunctions. The ISEM eigenvalue
comparison is an additional check, not a full angular-function crosscheck.

Only after both smoke controls pass should corrected-trajectory source grids
be run. Classify signal strength/cancellation from data; do not assume either
new case is weak. Keep the earlier negative0.5 weak-signal control as such.
This numerical transfer test is not a new-physics claim. The original heavy-field
falsifications and completed local frequency-resolution studies remain closed.
