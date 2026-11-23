# Nuisance-Degeneracy Interface Audit and Frozen Protocol

## Source Findings

The released parfile enables27 nuisance inputs: four astrometric, two spin,
15 orbital/system parameters and six RN_PL noise parameters. None of the SEP
parameters is enabled for fitting. The RN_PL implementation repurposes
quadrupole1/2/3/5/7/8 as a frequency, amplitude, phases and spectral exponent;
dropping them as inactive physical quadrupoles would omit fitted noise terms.
See Fittriple-compute.cpp343-385.

Serialized values and scales do not always have the same units. For example,
Save_parfile divides internal spin frequency by daysec but writes its internal
Parameter_scale unchanged; orbital projected lengths are divided by clight
without corresponding scale conversion. Therefore adding the printed scale
directly to the text value is not the intended perturbation.

The supported Set_fitted_parameter_relativeshifts interface uses the native
fitted_parameters map and sets each value to parameters_ini[p] plus its native
scale times the requested relative shift (Parameters.cpp2216onward). Capture
and match that map before execution; do not infer native indices from file order.

The released Compute_gradients.cpp turns remove_mean off and changes dx in
response to a chi-squared difference, with up to five attempts. A failed last
attempt can modify dx before dividing the last numerator by it. We do not
execute this helper; preserve it as inspected source. This is not a claim that
the publication exercised its failed-retry path.

## Frozen Execution Contract

Machine-readable: `data/derived/pulsar-sep-nuisance-protocol-v1/protocol.json`.
Status is FROZEN_NOT_EXECUTED. This batch does not claim a projected response.

- One fixed-turn zero control must match frozen baseline bytes.
- Every one of27native nuisance directions gets +/-1 and +/-0.5 of its native
  scale, for108perturbed evaluations plus the zero control. No step search.
- Use independent processes, up to32workers, each native/BLAS thread count1.
  Stop if available memory falls below8GiB, free disk below100GiB, outputs
  exceed1GiB, a case exceeds180s, or batch exceeds1800s. Last observed machine
  resources:55GiB available memory and119GiBfree disk. Recheck at execution.
- Preserve residual centering and fixed pulse counts. Preserve index, SAT,
  frequency and uncertainty identity. Astrometric parameters legitimately
  change BATs: record them and require finite values, not baseline equality.
- Require derivative agreement within1% between the two predefined scales,
  even/odd norm ratio<=1% at each scale, and small-step odd whitened norm>=0.01.
  These are screening heuristics, not rigorous numerical-error certificates.
- If any column is unqualified, report it; do not silently omit, tune, or claim
  full nuisance marginalization. Do not fit the data or publication mismatch.
- Whiten, normalize columns and use SVD, reporting singular values and rank.
  Rank threshold1e-10; also report1e-8 and1e-12 sensitivity, without selecting
  whichever produces a preferred conclusion.
- Project the existing finite SEP secant only as a degeneracy diagnostic.
  It is not an infinitesimal derivative certificate or a new SEP constraint.

Historical reproduction remains failed. This protocol addresses how much of
the large raw response can lie in known nuisance directions, not a way to
bypass reproduction, provenance or finite-step limitations.

## Next Implementation

Build a separately versioned fixed-turn native-shift driver; capture the native
map and scales, verify all27names and unchanged SEP settings, run zero, then
the frozen109case batch with persistent logs and process-aware budget checks.
Test projection algebra separately using known synthetic column spaces.
No numerical evaluations or jobs were started in this interface-audit batch.
