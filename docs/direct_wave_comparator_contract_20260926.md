# Independent Comparator Scope Audit

## What Changed

The preceding goal turn completed the finite-band resolution budget. This
batch stops frequency refinement and audits independent physical comparison
routes. Eight primary-source artifacts were acquired with URL, timestamp,
status and SHA-256 receipts. One optional pyproject.toml request returned 404;
the failure is retained, not retried or treated as a missing entire project.
No external code was installed or executed and no authors were contacted.

No matched independent source-to-waveform comparator was established by this
bounded search. That does not prove that none exists. Candidate scope matters:

| Candidate | Available scope | Current mismatch |
| --- | --- | --- |
| GeneralizedSasakiNakamura.jl | Radial solutions and bound-orbit source | No drop-in one-way plunge source established by earlier pinned audit |
| BHPToolkit Teukolsky | Generic bound-orbit source | Not our continuous-frequency finite plunge |
| GremlinEq | Circular equatorial source | Not our plunge |
| Teukode paper 2603.19413v1 | Radiation-reaction-driven inspiral/plunge | Different trajectory and spherical strain representation |
| Junquan Su plotting data | Schwarzschild Green-function decomposition | Not spin .7 Kerr |
| KerrGeoPy | Analytic plunge trajectory | Component-only; no emitted waveform |

Primary sources:
[Teukolsky documentation](https://bhptoolkit.org/modules/teukolsky/),
[GremlinEq documentation](https://bhptoolkit.org/GremlinEq/),
[Teukode study](https://arxiv.org/html/2603.19413v1),
[Schwarzschild plotting data](https://github.com/JunquanSu/Schwarzschild_Greens_Function_Decomposition_Data),
[KerrGeoPy plunge API](https://kerrgeopy.readthedocs.io/en/latest/_autosummary/kerrgeopy.plunge.PlungingOrbit.html).
No unrelated bulk waveforms were downloaded to manufacture a comparison.

## Concrete Trajectory Candidate

Pinned KerrGeoPy to commit `58dac1d06edaeb6774d8e0775ead2b34bae573e1`.
Saved README, plunge source and frequency source. Reviewed the complex-root
radial branch, polar solution, initial offsets and trajectory assembly.
[Pinned plunge implementation](https://github.com/BlackHolePerturbationToolkit/KerrGeoPy/blob/58dac1d06edaeb6774d8e0775ead2b34bae573e1/kerrgeopy/plunge.py).

A local algebra preflight using our unchanged E,L,a and Q=0 finds real roots
0 and 3.5454955682613445, and a complex conjugate pair. Applying the pinned
radial formula locally shows:

- Default radial phase zero gives r=0, NOT our exterior release point.
- Radial phase pi gives r=3.5454955682613445, differing from the stored release
  radius by -4.44e-15 M.
- Increasing phase slightly beyond pi moves inward on the required branch.

This is a setup check, not execution of KerrGeoPy and not independent
trajectory validation. It prevents an invalid comparison initialized at the
wrong turning point. Exact equatorial Q=0 runtime behavior, coordinate offsets
and near-horizon branch handling remain untested.

## Next Bounded Action

Acquire the remaining pinned package metadata/dependencies into an isolated
environment, then run a limited same-parameter trajectory comparison at radial
phase pi. Compare t(r), phi(r), equatorial theta and inward branch at selected
exterior radii; keep source-release offsets fixed, not fitted. Do not silently
perturb Q away from zero to make a failing test pass. Record failures and any
domain limits separately from successful points.

Successful trajectory agreement would validate only a component. The radial
response and particle-source normalization still require independent checks;
a complete waveform validation requires all of them plus matching windows,
Fourier/angular conventions and observable definition. If the component route
does not work, close it with evidence and reassess the independent-comparator
strategy. Do not resume the finished frequency-refinement loop.

## Records And Reproduction

```sh
.venv/bin/python scripts/direct_wave_comparator_acquire.py
.venv/bin/python scripts/direct_wave_comparator_contract.py
```

Immutable raw `data/raw/direct-wave-comparator-audit-v1` contains receipt-backed
primary sources. Derived `data/derived/direct-wave-comparator-contract-v1`
contains candidate scope, pinned commit, function locations, phase preflight,
explicit false solver-executed flag and hashes. Both runners refuse overwrite.
Fresh reproductions require versioned output paths; acquisition HEAD may change,
so use the recorded commit for the same source revision. All jobs terminal.
No new physics and no independently validated full waveform.
