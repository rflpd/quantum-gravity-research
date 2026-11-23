# ORCA Propagation Runtime Controls

Previous turn made progress with pinned source and path geometry controls.
This batch installs an isolated runtime and executes the actual Neurthino
matrix API. No physics discovery or event-spectrum fit.

## Environment

Julia1.10.10 Linux x86_64 from the official archive:
https://julialang-s3.julialang.org/bin/linux/x64/1.10/julia-1.10.10-linux-x86_64.tar.gz
SHA256 `6a78a03a71c7ab792e8673dc5cedb918e037f081ceb58b50971dfb7c64c5bf81`,
checked against https://julialang.org/downloads/oldreleases/ before extraction.
This is a pinned older runtime for local research, not a claim of latest support.

Acquisition runner: `scripts/orca_julia_setup.py`; receipt/download log and
copied environment Project/Manifest under `data/raw/orca-julia-runtime-v1/`.
Runtime: `.local-tools/orca-julia-v1/julia-1.10.10/bin/julia`.
Environment: `.local-tools/orca-env-v1`; depot `.local-tools/orca-depot-v1`.
No global shell configuration or existing Python environment changed.

`scripts/orca_julia_environment.jl` develops the verified local Neurthino
source as a path dependency. The resolved Manifest SHA256 is
`b377b1f76a6c09c2f9c5088e8182a8b029035819b767a946d439e5e91a7ec811`.
All12 acquired source files were independently hash-rechecked unchanged after
installation. This resolved environment is NOT the original paper's or
example notebook's exact environment. Preserve this distinction.

## Executed Controls

Command:

```bash
env JULIA_DEPOT_PATH=/home/rfl/jwst/.local-tools/orca-depot-v1 JULIA_NUM_PRECOMPILE_TASKS=8 JULIA_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 .local-tools/orca-julia-v1/julia-1.10.10/bin/julia --startup-file=no --project=.local-tools/orca-env-v1 scripts/orca_propagation_controls.jl
```

All95 assertions passed, exit0. This includes PMNS unitarity, zero baseline,
vacuum versus zero-density propagation, vacuum conjugation/antineutrino
transpose checks, homogeneous-path subdivision invariance, an upstream
rounded constant-density benchmark and the unchanged upstream path tests.
Matter-path probabilities were checked for finiteness, range and both row
and column sums at3energies,4directions,both particle signs (24matrices).

- Maximum stochasticity defect: `2.2160051571518125e-13`.
- Constant-density maximum deviation from rounded upstream reference:
  `0.0037698951351820553`, within its0.01tolerance.
- Report: `data/derived/orca-propagation-controls-v1/report.toml`.
- One first-compilation upstream Polynomials warning: unused type variableN
  in ChebyshevT.jl showterm. No test failure; not hidden as a warning-free run.

These are local executable controls, NOT independent external confirmation,
not the full upstream HDF5 reference suite, not a strict high-accuracy matter
benchmark, not validation of all convenience API overloads, and not a proof
of the likelihood or of a new-physics generator.

## Next

Use the validated matrix API to generate the40x80 true-bin probabilities,
with particle signs separated, the paper's fixed mixing values and explicitly
declared theta23/dm31. Compare energy-bin quadrature and Earth-path resolutions
in response-folded spectra. Cache probability grids by all physical/numerical
settings; parallelize independent directions with BLAS kept single-threaded.
Do not call center-only nominal predictions a best-fit replay, and do not
start a decoherence scan until the standard prediction/nuisance gates pass.
All installation/test sessions terminal. Goal active and unresolved.
