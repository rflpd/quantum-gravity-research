# Documented Boost 1.55 Reconstruction

## Acquisition and Build

The [official Boost 1.55 release page](https://www.boost.org/releases/1.55.0/)
provides the archive URL and SHA256, extracted from its checksum input using
HTMLParser. The page is saved locally. The 58146647-byte tar.bz2 matches:
`fff00023dd79486d444c8e29922f4072e1d451fc5a4d2b6075852ead7f2b7b52`.

Only the boost/ header subtree was extracted: 9950 regular files totaling
95243623 bytes. Traversal and nonregular members are rejected. The release
Bulirsch-Stoer header matches the previously captured historical Git header.
Individual file hashes are retained; no global installation was changed.

All 12 core translation units and the minimal evaluator were rebuilt with
the isolated headers ahead of Tempo2/system include paths. The sole core
source change is the previously validated neutral bounds-order correction.
The original five-argument Stepper call is retained; it has the intended
interpolation-control semantics with Boost 1.55. Compiler flags remain
gnu++11/O2. Compiler dependency records (-MD) show all 1343 consumed Boost
headers originate in the verified tree, with no system Boost fallback.
The existing serial Tempo2/SOFA libraries were unchanged and revalidated.
Build concurrency was bounded to eight workers. Build completed in14.001s.

Executable SHA256:
`76ad4b19968b227e46fedd6fa85dbdbad44eb0fa4ac56c9630762e52ee3fc010`.

## Fixed Evaluation

Same staged model, timings, calibration files, grid and tolerances; no fit.
Evaluation completed successfully in19.009s. Results:

- Chi-squared: 15511.782192558136.
- Difference from publication: -0.10406543655 (allowed absolute0.02).
- Whitened residual difference: 0.2340353711 (allowed8.029112706e-5).
- Maximum residual change from original baseline: 1.059753302ns.
- Row identities as checked locally, turns, errors and BAT coordinates unchanged.
- Reproduction fails both frozen gates; no discovery.

Compared with the previous explicit-constructor-settings Boost1.83 control,
maximum residual difference is0.02158705ns, whitened norm0.000465786.
The old library implementation is therefore close to that correction, but
neither is a sufficiently accurate reproduction. This does not certify a
numerical error bound or prove the remaining discrepancy is numerical only.

## Interpretation and Next Action

The documented Boost version has now been tested. Further version/stepper
searches are not justified by this result. The compatibility issue is real
but does not explain the full publication mismatch. Keep the original and
all controls frozen rather than silently replacing the baseline.

Next assess a bounded reconstruction of the documented compiler environment
(Nutimo README lists GCC9.4; our build uses the existing system compiler),
including standard-library/math dependencies and feasibility without changing
the host toolchain. Do not assume matching one compiler binary recreates the
publication environment. Freeze a concrete environment contrast before any
evaluation; no compiler-flag sweep, fit or relaxed acceptance criterion.

## Reproducibility

- Source/receipt: `data/raw/pulsar-sep-boost155-v1/`.
- Isolated headers: `.tools/boost-1.55-headers-v1/`.
- Build: `.tools/pulsar-nutimo-boost155-v1/` and
  `data/derived/pulsar-sep-boost155-build-v1/`.
- Evaluation and audit: `data/derived/pulsar-sep-boost155-control-v1/`.
- Scripts: `scripts/pulsar_sep_boost155_{source,build,run,audit}.py`.
- Tests: `tests/test_pulsar_sep_boost155.py`.

Sessions5734,5615,65466 all terminal success. Full research objective remains
active; no running acquisition/build/evaluation from this batch.

Verification:57pulsar regression tests passed in16.386s (36903terminal0).
Receipt and source checks passing do not mean scientific reproduction passed.
