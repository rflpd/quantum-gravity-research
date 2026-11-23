# Full SPARC Conditional Baseline

## Outcome

All153 galaxy records and2696 selected points are accounted for. Fixed priors,
fixed empirical RAR, signed forces and the labelled sample were unchanged.

| Outcome | Galaxies | Meaning |
| --- | ---: | --- |
| Passed joint and separate-axis numerical gates | 132 | Conditional integrals stable under the specified checks |
| Failed joint refinement | 15 | Not qualified; kept with all resolution values |
| Empty after point cuts | 6 | No velocity information remains under frozen cuts |
| Passed joint but failed axis refinement | 0 | No such outcome in this batch |

The132 qualified records contain2019 points. The remaining677 points belong to
the15 unresolved curves. There are147 nonempty selected galaxies, not153
informative curves. Earlier153-galaxy wording counted galaxy-level eligibility.
This correction does not change membership or the2696 points.

Empty curves: UGC05005, UGC07559, UGC07577, UGC07866, UGC09992, UGCA444.
The runner records them as exceptions with points=0 and a specific input-check
message. They are no-data outcomes, not model rejections or sampling failures.
Mathematically an empty likelihood contributes1; no scientific score was assigned.

Refinement failures: CamB, D631-7, NGC2403, NGC2903, NGC3198, NGC5055, NGC6015,
UGC00128, UGC02953, UGC05253, UGC06786, UGC06787, UGC08837, UGC09133, UGC11914.
Some have a small last change but fail the unchanged requirement that BOTH joint
refinement changes be<0.1. Do not relabel those as passed retrospectively.

No outlier ranking, hypothesis scan, model comparison or discovery claim was made.
An absolute log marginal likelihood is not a goodness-of-fit significance score.

## Computation And Audit

- Script: scripts/sparc_full_baseline.py.
- Output: data/derived/sparc-full-baseline-v1/; one result per galaxy, provenance
  and final summary. Every completed galaxy was saved immediately.
- Exactly32 worker PIDs recorded; process inspection confirmed one compute
  thread per worker. OPENBLAS/OMP/MKL_NUM_THREADS=1 enforced at startup.
- Wall time261.55s. Maximum per-worker peak RSS138956KiB (about136MiB).
- CPU active throughout remaining jobs; no process was restarted on a timeout.
- All raw-source hashes, sample hash and implementation hashes retained. Final
  membership/point-count comparison against sample.json and script rehash passed.
- All153 identities unique and present; per-galaxy selected row counts agree.
- Twenty-one SPARC tests pass, including failure retention, empty selections and
  prohibition on running axis checks after a failed joint gate.
- No raw inputs removed or redownloaded; approximately120GiB disk space remains.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_full_baseline`.
Output directory must not already exist. All workers have finished.

## Next Bounded Batch

1. Preserve this result. Diagnose the15 failed integrals with separate axis
   checks from the highest existing resolution. Do not vary physical priors,
   drop galaxies or rank failures as astronomical anomalies. Record whether
   amplitude, inclination, stellar integration or positive-force domain
   conditioning dominates the numerical uncertainty.
2. For any revised resolution policy, specify it before inspecting new outcomes
   and require fresh two-level and independent-axis agreement. Retain original
   failure status alongside any later repaired estimate; cap refinement work.
3. Define a predictive discrepancy statistic before inspecting residual ranks.
   Evaluate it with integrated shared nuisance parameters and simulated reference
   datasets. Do not use optimized training residuals as held-out evidence.
4. Before physical interpretation, quantify radial-error covariance, gas
   normalization, geometry and stellar-prior sensitivity. The current independent
   Gaussian velocity errors and observed-velocity selection are not a complete
   generative observational likelihood. Nuisance/model shortcomings can mimic
   deviations from the empirical relation.

Exploratory galaxy folds remain available but are not pristine or external
validation. RAR consistency alone cannot distinguish dark matter from modified
gravity and is not a derivation of quantum gravity. The long-term objective
remains unmet; this batch establishes a reproducible conditional baseline and
its limits rather than a new law of physics.
