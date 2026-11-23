# Finite-Mass Channel Decision

## Inventory And Change Of Direction

The preceding batch made progress: the direct mixed local scalar operator
passed. This batch inspected the existing finite-mass records before choosing
another calculation. The flat retarded form factor, plane-wave stress
bitensor and light-front response are already calibrated in
`retarded_response_results_20260918.md`,
`stress_bitensor_results_20260918.md` and
`lightfront_response_results_20260918.md`. Repeating their grids is not useful.
The black-hole state-dependent response remains missing. The corrected local
on-shell matching scope does not resolve this nonlocal problem.

## Source Evidence

[Castineiras, Costa e Silva and Matsas, gr-qc/0211053v1](https://arxiv.org/abs/gr-qc/0211053v1),
Eqs. 4-5 and discussion immediately following Eq. 5, distinguishes
horizon-origin modes with positive frequency from infinity-origin modes
with frequency at least the particle mass. Equation 13 describes submass
horizon modes that decay at infinity and reflect back toward the horizon.
The paper studies a scalar source, not gravitational stress susceptibility.
Its Unruh prescription populates the horizon sector thermally and leaves
the incoming sector empty. These are established results, not a discovery.

The versioned PDF is retained with a retrieval receipt:
`data/raw/massive-horizon-channel-v1/castineiras_0211053v1.pdf`.
148106 bytes; SHA256
`c86bfd323e4f72fb89bebc60e1ad9e97de8b81d7aee80e842f4af29cd86f3a10`.
Reviewed the equations and channel discussion; no numerical figure was
reproduced. Broad web queries returned predominantly test-field spectra or
one-point stress results. This bounded search is not an exhaustive novelty
or absence claim.

## Exact Local Controls

Our symbolic transcription, with L=ell*(ell+1), gives

```
V = (1-2*M/r)*(m^2 + L/r^2 + 2*M/r^3)
V(2*M) = 0
V(infinity) = m^2
V'(2*M) = (4*M^2*m^2 + L + 1)/(8*M^3)
```

Five exact checks pass. A fixed example M=m=1, omega=1/2 has squared
asymptotic wave numbers 1/4 at the horizon and -3/4 at infinity. Thus a
blanket omega>=m restriction would remove a permitted horizon channel.
This checks asymptotic classification, not a normalized mode or amplitude.

Our inference: the flat-vacuum two-particle threshold cannot simply be
imposed as a universal Killing-frequency cutoff in the black-hole stress
mode sum. The magnitude, angular selection rules and measurable consequences
of any subthreshold contribution remain uncomputed. No enhancement or
observable violation of GR follows from the existence of a channel.

## Next Bounded Calculation

Select the exterior Unruh-state mode basis on fixed Schwarzschild as a
leading-order background, explicitly not a self-consistent stationary
evaporating geometry. Before a quantum response sum:

1. Implement only submass horizon-origin radial modes for a small fixed set
   of mM, omegaM and ell, with decaying infinity boundary data.
2. Include the long-range radial correction to the decaying asymptotic
   solution; test outer-radius and horizon-offset convergence.
3. Normalize by the horizon incident wave and verify conserved flux and
   unit reflection. Independent integration directions must agree.
4. Derive the axial stress angular projection before choosing internal
   partial-wave cutoffs; do not confuse the gravitational ell=2 with the
   individual scalar angular momenta.
5. Only then propose a separated-point or disjointly smeared retarded
   stress observable. A full gravitational pole calculation still requires
   contact terms, Ward identities, renormalization and background response.

The pilot is an enabling calculation with a falsifiable numerical target,
not yet a novelty claim. Do not expand it into a broad spectrum search or
claim a quantum gravitational frequency shift from scalar modes alone.

## Reproduction

```
python3 scripts/massive_horizon_channel_gate.py --fetch-source
python3 scripts/massive_horizon_channel_gate.py
```

The second command verifies the retained source without downloading. Report:
`data/derived/massive-horizon-channel-v1/report.json`. No full-suite test claim,
package installation, observation, deletion or new gravitational QNM solve.
