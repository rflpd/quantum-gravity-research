# Cached Import Resolved, First Radial Case Still Pending

## Progress Classification

The preceding turn made infrastructure progress but timed out before a radial
result and during an uncached import. This turn completes controlled parallel
precompilation and demonstrates a successful cached import. It is progress
on the runtime, not an independent physical result or a discovery.

## Controlled Precompilation

Pinned source and resolved manifest unchanged. Up to16 precompile tasks,
one Julia/BLAS/OpenMP thread per worker, in the existing isolated project.
436 new cache files/dependencies successfully precompiled in272seconds;
24 were already available. Parent exit0 within the360-second limit.

Live child-process inspection localized a dependency critical path to
BoundaryValueDiffEqFIRK and BoundaryValueDiffEqMIRK; recorded final compile
times105.15s and130.02s. DifferentialEquations then compiled in11.94s and
GeneralizedSasakiNakamura in21.39s. These are overlapping task durations,
not additive elapsed runtime. Requested16 workers does not mean16 remained
busy throughout dependency ordering.

The StochasticDiffEqCore identifier-conflict warning was retained. It did
not prevent this precompilation or the subsequent import from succeeding.
No source, package-version or physical-parameter changes were made.

## Cached Import Passes

Ran the existing import-marker script with compiled modules enabled and the
normal compiler configuration. It reached after-import in14.2214seconds,
exit0 within60seconds, and reported the expected pinned local source path.
Thus the earlier import timeouts are resolved for this tested configuration.
This does not retrospectively establish the exact stage of the original
300-second attempt.

## Radial Attempt Still Incomplete

A fresh cached output directory retained the original eight-case contract:
omega=+/-.5, IN/UP, two resolutions, same six exterior radii and unit
transmission convention. Its module-loaded marker appeared, but the180-second
limit expired before the first case was saved. Process group killed/reaped,
exit-9, no radial.toml. Do not call this a completed radial calculation.

Static inspection identifies the package default ODE algorithm as
AutoVern9(Rosenbrock23(autodiff=false)). First-call specialization/compilation
is a plausible cost, but this attempt did not instrument inside the solve:
it cannot distinguish compilation from other work in that first case.
The comparator remains prepared and unexecuted; its default input now names
the fresh cached attempt. Two existing local radial tests pass, but they
do not validate the independent implementation.

## Next Bounded Action

Do not rerun uncached imports or repeat the whole eight-case timeout unchanged.
Isolate one positive-frequency IN solve with explicit before/after markers.
The documented ODE_algorithm keyword permits testing an explicit Vern9
integrator to distinguish automatic stiff-branch compilation overhead, without
changing the radial equation, source, boundary conditions or accuracy gates.
Record this as an algorithm variant and retain the failed default attempt.
If it remains too costly, profile or assess the pinned package's independently
implemented ISEM route; do not keep expanding runtime budgets blindly.

Only after a completed smoke case should the full refinement and direct
local-vs-independent comparison run. No arbitrary complex normalization fit.
Any eventual agreement is radial-only, not full particle-source/waveform
validation. Finished frequency-refinement work remains closed.

## Artifacts

- `data/derived/direct-wave-gsn-precompile-v1`: terminal report, cache inventory,
  source-script hashes, full precompile log.
- `data/derived/direct-wave-gsn-cached-import-v1`: successful timing/path markers.
- `data/derived/direct-wave-gsn-cached-radial-v1`: failed bounded radial attempt.
- Scripts: `direct_wave_gsn_precompile.py/.jl`, `direct_wave_gsn_cached_run.py`,
  `direct_wave_gsn_radial_cached.jl`; existing comparator not executed.

All under the unchanged Manifest SHA-256
`d89e3c4945a0fb2f0c4911a827e9f8c468f0756ecbc48cd88b41326fd870562e`.
Completed experiment directories refuse overwrite. Source and result hashes
reverified. All owned processes terminal. Safe diagnostic actions remain;
the broad goal is active, not blocked or complete. No new physics result.
