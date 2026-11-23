# Exterior finite-ball pilot protocol

Proceed after verifying the completed cached collar report, its input hashes
and checkpoint hashes. This is the first actual exterior tensor convolution
pilot, not the completed metric or an entropy comparison. Previous goal turn
made concrete progress; no live jobs are inherited for this pilot.

The source is the same minimally coupled real scalar with epsilon=.04,
R=.4, ell=.16 and both original reflected capped-source supports. Source
weights are not renormalized or combined before forming stress. Every case
uses the SAME stored Q36=CollarWeight(.04,.4,36).normalization, even when
refining radial quadrature to48. This approximates the continuous raw/Q36
density used by the exterior tail bounds; it does not switch normalization
prescriptions during a refinement. The Gaussian/cap quadrature remains an
approximation, not certified by the ideal-source tail bound.

Observations are (.8,.3,.4) and (1,0,0). Observer-centered exterior nodes
include only source s>R. Their invariant volume multiplies s^4 to raise
both source stress indices before the lower-index kernel contraction.
The resulting coefficient is 16*pi*dvol*s^4*(G_lower:T_cov), per unit G.
No local conformal or collar contribution is included here.

Baseline source order8, Gaussian x/y orders8, radial-smear quadrature36.
Integration distance3, radial order4, polar order4, azimuth8. Separate
cases change just one setting: integration radial6, polar6, azimuth12,
source12, Gaussian x12, Gaussian y12, radial-smear48, or distance6.
There are18 case/observer combinations and5376 spatial nodes, split into
336 disjoint16-node jobs. Up to32 processes use one numerical-library
thread each. Each process caches its immutable scalar calculators.

Compare each refined tensor to baseline using Frobenius relative AND
absolute changes. Fix the relative diagnostic threshold at1e-3 and the
relative output-trace threshold at1e-10. An undefined relative difference
fails. Record source mass separately, retaining original weights. Preserve
the report and all checkpoints even if any gate fails; do not fit values
to the replica result or change thresholds after seeing outputs.

Distance3->6 is only an empirical domain comparison, not a tail certificate.
The proven direction-aware exterior tail bound currently supports D>=8,
with D12 a practical candidate. Passing this pilot would not certify the
whole exterior; failing it identifies a numerical refinement requirement.
No uniform state, gauge, counterterm, matter or entropy conclusion follows.

Outputs use exclusive creation and no resume interface. Manifest hashes
cover the import closure, protocol and tests. Each checkpoint records its
full job identity, node/volume list, source configuration, fixed radial
normalization, manifest digest and payload digest. Final checks require
complete nonoverlapping coverage and unchanged input/artifact hashes.

Run with all numerical thread variables set to1:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_bulk_exterior_response_probe.py
```

Do not overwrite frozen reports or restart solely because observation of a
live process times out. Record terminal outcomes in a separate results note.
