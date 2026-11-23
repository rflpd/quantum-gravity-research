# Remaining noise integration checks passed

Twenty independent native processes completed the fixed paired checks in
17.574seconds. All20 residual files and native parameter maps match the
original frozen perturbations byte-for-byte. Every case has identical
pre-noise emission times and BATs to the captured baseline, identical spin
header, pulse counts, weights/errors, and only the selected noise field
changed to its exact native after-shift value.

Combined with the earlier quadrupole7 capture, all six RN_PL directions now
have this integration-independence check at the original four shifts. This
supports applying the analytic local noise tangent in a separately qualified
procedure; it is not a global parameter-independence theorem. We have not
silently replaced columns or reclassified the original nuisance batch.

Frozen protocol: `pulsar_sep_noise_integration_protocol_20260925.md`.
Artifacts: `data/derived/pulsar-sep-noise-integration-v1/`, including20 exact
captures, command records, logs, paired residuals, input/output hashes.
Executable reused from verified noise-capture-v1. No evaluator jobs remain.
All78 pulsar SEP regression tests passed in36.786seconds, including replay
of all20 integration checks and hash verification. These tests preserve
the failed original scientific qualification; they do not supersede it.

## Orbital direction source audit

`Parameters.cpp:1852-1871` passes oman+delta_oman to the inner 1PN state
constructor and oman to the outer constructor. `Orbital_elements.cpp:292-293`
applies om_an1 as a rotation in components0,1 for position and velocity.
The common node rotation therefore preserves their relative orientation at
initialization; finite angles need not produce a locally linear response.

The observer is not co-rotated. `Delay_brut.cpp:737-808` computes geometric
timing terms from the pulsar's projected position and fixed observer/proper
motion vectors. Its Kopeikin terms include dot products of the transverse
pulsar position with the observer position and proper-motion displacement.
Thus a sky-plane rotation can alter measured timing despite invariant
internal distances. This is ordinary observing geometry, not modified gravity.
The staged model enables Kopeikin and Shklovskii terms and uses integrator3,
parameter_set6, so these are relevant source paths, not merely unused options.

Next test the predicted sine/cosine rotation dependence against the SAME
four saved oman perturbations. This is a restricted diagnostic: full response
also involves implicit emission-time inversion, interpolation and phase
conversion, so do not assert an exact sinusoidal residual model without
verification. Freeze residual comparison metrics and tolerances before the
check; do not tune steps or drop oman to get a projection. The historical
reproduction mismatch and full nuisance qualification remain unresolved.
