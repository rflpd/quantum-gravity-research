# First ORCA Nominal Oscillated Spectra

Previous turn made progress: executable propagation controls passed. This
batch computes real response-folded standard-oscillation spectra, with
nominal nuisances. No optimization, fitted residual, or newphysics result.

## Artifacts and Execution

- Protocol set before inspecting spectrum output:
  `docs/orca_spectrum_protocol_20260925.md`.
- Drivers: `scripts/orca_probability_grid.jl`, `scripts/orca_oscillated_control.py`.
- Authoritative outputs: `data/derived/orca-oscillated-control-v2/`.
- Includes6400probability rows per grid, spectrum arrays, run log, grid
  receipt with32Julia threads/manifest hash, driver snapshots and report.
- v1failed before calculation on local driver syntax (`div` used as infix).
  Its log and drivers are preserved. v2corrects this syntax, no model change.
- v2exit0; grid times17.46s,8.25s,16.33s excluding setup/folding. BLAS1thread.

Physical settings and averaging measure are specified in the protocol.
Uniform-dE Gauss-Legendre averaging; flux at true-bin centres; depth2km,
Ye0.5, no extra atmospheric height. These conventions are explicit local
choices aligned with inspected code, not proven identical to original fit.
Inputs and upstream source hashes checked before execution; probability rows
have unique addresses. Every computed probability matrix passes range,
finiteness and double-stochasticity checks within1e-9.

## Nominal Counts

Finest configuration:200path points (199segments),8energy nodes.

| Class | Nominal oscillated | Observed |
| --- | ---: | ---: |
| High-purity tracks | 1874.62354518573 | 1868 |
| Showers | 2069.9275269553373 | 1958 |
| Low-purity tracks | 1903.7804410503904 | 2002 |
| Total | 5848.331513191458 | 5828 |

The earlier no-oscillation total was7198.39. Including ordinary oscillations
changes the prediction substantially. Near agreement of the grand total is
NOT a validation of spectral shapes, mass ordering, or newphysics. The class
differences are not statistically interpreted here; nuisances remain nominal.

## Numerical Comparisons

| Refinement | Largest bin change | Fractional L1 | Sum(delta^2/prediction) |
| --- | ---: | ---: | ---: |
| Energy order4to8,100path points | 0.00237107 | 8.01503e-6 | 3.88309e-6 |
| Path points100to200,energy order8 | 0.00682516 | 2.34931e-5 | 2.20466e-5 |

Both pass the protocol thresholds (0.1event,1e-3,0.01 respectively).
The last column measures numerical differences only, NOT goodness of fit.
One refinement per axis is provisional evidence, not an asymptotic proof.
The previous2.78%column-density error cannot be substituted for these actual
response-folded checks, which use finer path grids.

## Next Scientific Gate

1. Independently check serialization/flavor-axis folding with identity and
   conserved-neutral-current controls using the cached arrays; add one final
   energy/path refinement to test stability of these conclusions.
2. Reproduce a published nominal or best-fit spectrum benchmark, using the
   stated nuisance values/definitions, selection and MC-variance treatment.
   No free offsets or data-driven normalization to hide disagreements.
3. Resolve energy-scale shifting and flux-normalization conventions before
   a likelihood replay. Document remaining production-height/averaging
   assumptions. Only then qualify a physically valid decoherence extension.

All jobs terminal. Full research goal active, no discovery or external review.
