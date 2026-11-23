# Frozen Paired Injection Protocol

Before computing any injected predictive probabilities, fix the32 existing
prior-generated cases9500..9531 as the entire sample. Retain their exact latent
parameters and noise, original priors, errors and six-radius design. No real
galaxy is scored. Two branches only; no strength/pattern scan:

1. Amplitude branch: add0.2 times the generating noiseless velocity vector to
   the saved noisy data. Hold error bars fixed. The known-shape projected
   discrepancy is invariant, but a posterior-averaged probability need not be:
   the changed data can alter stellar posterior weights under fixed priors.
2. Shape branch: center log(radius) over the six radii, project it perpendicular
   to the generating noiseless velocity/error direction, and normalize the
   projected vector to unit RMS. Add2*error*vector to the saved noisy data.
   This produces an amplitude-orthogonal smooth shape perturbation with RMS2
   noise units. It is a phenomenological stress test, not a new-gravity theory.

Use the unchanged posterior evaluator and32/32/128 versus64/64/256 refinement
checks. Retain every exception/nonconvergence. Summarize paired differences and
counts below descriptive0.05/0.01 cutoffs only if all32 cases in that branch
are numerically qualified. Report unavailable cases explicitly otherwise.
Do not interpret those cutoffs as calibrated discovery significance. This small,
single-design injection exercise does not establish detection power for general
physical alternatives, heterogeneous galaxies or correlated measurement errors.

Save every injected vector, known-shape statistic change, source hashes and
fixed design before inference. Preserve the baseline outputs. A negative power
result is informative; do not redesign the statistic or perturbation afterward
to manufacture a detection.
