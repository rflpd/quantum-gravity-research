# Fixed-Pulse SEP Response Diagnostic

## Protocol and Controls

Use exactly the previous +/-1e-6 parameter files; no perturbation-size change,
fit, tolerance adjustment or acceptance relaxation. A new minimal driver reads
baseline pulse counts as integers, calls Reconstruct_noCompute, checks the row
count, then calls the existing Set_turns and Compute_lnposterior(0). This is
the public external-turn reconstruction workflow with a row-count check before
the memcpy. Every other evaluator output operation is unchanged.

A zero-perturbation run was required to produce byte-identical output to the
frozen Boost1.55 baseline before either perturbed run. It did. All perturbed
row identities, pulse counts, frequencies, uncertainties and BATs also match.
The prior rephased experiment remains failed and preserved separately.

## Measurements

Let r+,r-,r0 be residual vectors in microseconds with the same fixed pulse
counts, and e the published per-row uncertainty vector. Define
odd=(r+-r-)/2 and even=(r++r-)/2-r0. Norms below are ||vector/e||2.

- Step h=1e-6, selected from the existing parameter-file scale before runs.
- Odd-response norm:944863.8520.
- Even-response norm:8309.3570.
- Even/odd norm ratio:0.00879424 (about0.879%).
- Maximum odd response:33981703.86ns (33.9817ms).
- Maximum even response:318744.46ns (0.318744ms).
- Frozen baseline/publication mismatch norm:0.2340353711.
- Maximum frozen baseline/publication discrepancy:18.4934ns.
- Mismatch/odd-response norm ratio:2.47692e-7.

The plus/minus residuals are not wrapped to a fraction of one spin period,
unlike the rejected rephased run. Large fixed-pulse excursions are permitted
in this diagnostic; the held pulse counts are not inferred separately per run.

## What This Does Not Establish

This is a raw response with nuisance input parameters fixed, including orbital
and spin inputs. The response can be largely degenerate with changes in those
parameters. The norm ratio is NOT an uncertainty, exclusion, detection, or an
equivalent SEP_D measurement; do not multiply it by h and report a limit.
No nuisance projection or covariance analysis has yet been performed.

The even component measures asymmetry at one step. It includes physical
nonlinearity and possible numerical effects; it is not a global linearity or
numerical-accuracy certificate. The model's derived initial conditions can
change even though nuisance input fields are fixed. A large raw response
therefore does not prove the meaningful SEP-specific signal is resolved.
Both historical reproduction gates still fail; no new physics established.

## Next Decision

Inspect parameter-set6 and the existing derivative interfaces to identify
which orbital/spin changes can absorb this raw response. Predeclare a bounded
nuisance-degeneracy diagnostic before any additional evaluations. Do not fit
the publication mismatch or optimize a new constraint. The objective is to
learn whether numerical/provenance limits matter after the relevant nuisance
directions are removed, while preserving the failed reproduction status.

Artifacts: `data/derived/pulsar-sep-fixed-response-v1/` includes protocol,
exact integer turns, all3parfiles/residual arrays, executable, logs and hashes.
Scripts: `scripts/pulsar_sep_fixed_turns.cpp` and
`scripts/pulsar_sep_fixed_response.py`.
Session54991terminal0; no active jobs. Full research objective remains active.

Verification:65pulsar tests passed in17.836s (64544terminal0), including
exact integer-turn provenance, artifact replay and zero-baseline equality.
Scientific historical reproduction remains failed.
