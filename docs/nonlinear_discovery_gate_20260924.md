# Nonlinear Ringdown Discovery Route: No-Go

## Decision

Close the present nonlinear-ringdown candidate as an event-level discovery
route. Preserve all source, configuration, numerical and provenance findings.
This is a local readiness decision, not a claim that nonlinear spectroscopy
cannot reveal new physics or that the published analysis is incorrect.

No noise-weighted deviation, frequency bias, significance or quantum-gravity
constraint is reported. The quantum-gravity objective remains unresolved.

## Evidence Revalidated

`ringdown_220_10M_source.nc` matches the pinned reference-subset SHA256 and
the existing noise-audit source hash. Both H1 and L1 autocovariance series are
finite with4096Hz sampling;122-sample Toeplitz submatrices pass Cholesky.
These checks demonstrate readable, numerically usable covariance, not that
the covariance is valid for a different conditioning and event-time window.
No strain sample values were newly fitted and no new PSD was estimated.

The earlier local/reference conditioned-strain differences remain unresolved:
H1 RMS4.189889e-21 and L1 RMS2.070078e-22. The saved audit explicitly warns
against substituting the cached bilby_prod PSD for the embedded high_f_cal
covariance. The reference is a later-start, differently configured analysis.
Stationary covariance transfer to the early-time nonlinear test has not been
qualified together with the necessary filtering, sample alignment and response.
Earlier independent-mode convergence/cost failures are not reopened here.

## Why Production Is Not Justified

1. The current nonlinear waveform uses random parent-fit draws. A fixed seed
   or grid mean is not a valid substitute for a specified nuisance-integrated
   likelihood, and no such validated model is assembled locally.
2. Its mirror reconstruction differs from the full surrogate baseline. That
   difference is explained for one aligned-spin binary, not validated over an
   event posterior or precessing population.
3. The selected January posterior and September configuration differ. Exact
   generating code and the released-run mapping remain unqualified.
4. Existing reference noise inputs are real and checked, but transfer to this
   different early-time analysis is not established. More CPU does not resolve
   these model and measurement-contract issues.

Reconstructing a synthetic detector metric with assumed transfer would be a
different conditional forecast, not the requested independent observational
test. We do not relabel such a forecast as a discovery or use it to bypass the
failed gates. No new speculative error bar is introduced.

## Retained Results

The exact custom runtime builds and passes package checks. Seeded waveform
replay succeeds; unseeded variation is experimentally confirmed. The tiny
zero-subtraction mismatch is attributed to mirror-mode reconstruction.
The public release-history mismatch is documented. These are useful
reproducibility findings but none is new fundamental physics.

Artifact:`data/derived/nonlinear-ringdown-inventory-v1/noise_readiness.json`.
Script:`scripts/nonlinear_noise_readiness.py`. Exact readiness replay passes.
No acquisition; cumulative scientific sources4,290,866,493bytes. No jobs.

## Continuation Rule

Do not automatically append more installation, provenance, synthetic-waveform
or start-time tests to this branch. Reopen only with a controlled nuisance/noise
contract and a concrete independent observational discriminator, or a specific
new source that resolves the production provenance. Those are reopening
conditions, not an assertion that work is permanently impossible.

Next return to the research-direction ledger and assess whether a different
observable has a specific beyond-GR prediction, demonstrated sensitivity and
accessible independent validation. Do not choose by anomaly size or merely
because data are downloadable. If no candidate qualifies, state that honestly
rather than promise progress toward a final theory from another reproduced
known-GR calculation. The standing goal stays active, not achieved or globally
blocked by this branch's failed production gate.
