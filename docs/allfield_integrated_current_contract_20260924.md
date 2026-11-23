# Integrated coupled-current numerical contract

Integrate the actual covariant mixed current at x=.4,field scale1 on the
verified curved one-coordinate background with weight exp(-t)/t^3. Include
both metric and EM potentials and all coefficient/connection/volume terms.
Keep the physical loop prefactor and dimensionful conversions excluded.

Before execution:50digits, t panels[0,.01,.1,1,5,20,60]. Settings
(t order,u order,outer variation step,inner coefficient step):
(8,12,.001,5e-5),(12,12,.001,5e-5),(12,20,.001,5e-5),
(12,20,.0005,2.5e-5). Tail60..90 at the last setting, order12.
This isolates t/u changes; the final variation-step refinement is COMBINED,
not a separate bound on the two errors. No automatic threshold relaxation.

Require t-order,u-order,combined-step changes<1e-5 normalized by
max(1,|fine integral|), tail fraction<1e-16, imaginary<1e-30. Omitting the
ordered-H EM contribution must change the integrated response>1e-7 on that
scale.32 native-single-thread process workers;100GiB disk reserve,1MiB output
budget. Persist each completed node, then freeze final receipt with source,
contract and verified input receipt hashes. Refuse overwrite. No downloads,
installs or deletion. A partial checkpoint does not count as a completed run.

No independent integrated scalar-action/current comparison or rigorous
improper-tail bound is claimed by this contract. Finite-time-kernel checks
do not automatically certify every proper time or a Lorentzian physical flux.
