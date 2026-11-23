# Overlap-normalized source integral

Date: 2026-09-26. Previous isolation batch was progress. This batch computes
a more stable ONE-frequency coefficient; it is not a waveform or discovery.

## Method

`scripts/direct_wave_overlap_integral.py` evaluates MST In along the spin .7
generic-energy trajectory at omega=.5,l=m=2. It does not evolve Up inward.
W is independently located in radial space, using the retained MST-In/GSN-Up
solutions at r=2.2 and3. Their hashes are verified against isolation receipts;
the two W values agree within1e-11 (actual difference about5e-15).
Their mean is4.941203897066582+6.53658766118564i.

Angular inputs, source coefficients, time origin and windows are unchanged
from the partial source-integral gate. Specifically, this is a raw modal
curvature coefficient per unit particle mass, with no observer angular factor
or frequency Gaussian. Every case runs in a child with a30second timeout.

Immutable output: `data/derived/direct-wave-overlap-integral-v1/`.
Nine cases: cutoffs rstar=-20,-30,-40 and1025,2049,4097 samples. All completed
with exit0. Script and all nine array hashes were explicitly verified after
completion. No preexisting outputs were replaced.

## Numerical results

At4097 samples:

| Cutoff | Integral | Last relative sampling change |
| --- | --- | --- |
| -20 | .19302893881630018-.7488517377771098i | 2.97e-10 |
| -30 | .19304725953710036-.7488376407175243i | 3.99e-10 |
| -40 | .19304699129654507-.7488374298740306i | 9.70e-10 |

Shallow cutoff-20 agrees with the previous reliable GSN calculation to1.05e-12
relative. Cutoff-30 to-40 changes the result by4.41e-7 relative. The MST In
value and derivative at-40 differ from their leading horizon asymptotes by
6.50e-8 and9.72e-8, respectively, decreasing with horizon distance as expected.

These support numerical stability through the tested endpoint. They do NOT
give a rigorous bound for the omitted-40 to-75 source contribution. Nor are
they an external-code replication: methods still come from pybhpt. Inward
propagation of Up has been removed from the integral, not magically repaired.
MST In must still be validated across new frequencies/spins before reuse.

Executed:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_overlap_integral.py
```

No new unit tests in this batch. Checks are nine executed numerical cases,
sampling/endpoint comparisons, overlap-W consistency, asymptotic comparisons
and artifact-hash verification. All parent and child processes exited.

## Next gate

Bound or calculate the remaining late contribution at this frequency before
scaling to a spectrum. Use endpoint and precision variations, with a regular
near-horizon source expression if ordinary-radius subtraction becomes limiting.
Also audit the cross-paper Fourier/angular normalization against a fixed-source
reference before claiming quantitative reproduction of published amplitudes.
Do not label the converged portion of an integral as a complete source model.

Broad research goal incomplete. No quantum-gravity parameter constraint or
new physics follows from this GR numerical control.
