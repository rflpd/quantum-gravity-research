# SEP Response Attempt: Phase-Count Guard Triggered

## Predeclared Experiment

Use the existing SEP_D scale in the released parameter file: +/-1e-6 around
zero, all other input fields fixed. Keep scale and fit flag unchanged; perform
no fitting, tolerance refinement or step-size search. Use the pinned
Boost1.55 executable and staged data/calibrations. The protocol was written
before either evaluation. Two evaluations completed with exit0.

Source inspection confirms that Parameters.cpp1629-1630 changes Gg[0][i] and
Gg[i][0] to1+SEP_D; the integrator3 RHS uses those couplings. Derived initial
conditions also depend on them. Fixed input nuisance parameters do not mean
every derived physical quantity or initial state is unchanged.

## Failure and Interpretation

The ordinary Reconstruct method computes fractional phases and assigns pulse
counts independently for each perturbed model. The fixed pulse-identity guard
found10711 changed counts for+1e-6 and10709 for-1e-6, spanning-12 to+12pulses
relative to the baseline. Other checked identities, errors and BATs match.

Therefore these wrapped residuals are not a valid fixed-pulse response vector.
The runner deliberately retained a FAILED receipt. No response/mismatch norm
ratio or physical constraint is reported from this attempt. This is a
diagnostic workflow issue, not evidence against GR, or a claim of an author
bug: ordinary reconstruction intentionally assigns turns from its model.

Do not lower the perturbation after seeing this result, unwrap residuals
heuristically, or relabel the failed experiment as a successful response test.

## Next Exact Control

The public overload Reconstruct(parfile,datafile,sorted_datafile,external_turns)
in Fittriple-init.cpp359-364 calls Reconstruct_noCompute and Set_turns instead
of reassigning turns. It explicitly requires a subsequent Compute_lnposterior
call to finalize initialization.

Create a separately versioned driver using this existing interface and exact
baseline pulse-count integers. First evaluate zero to verify that it reproduces
the frozen baseline. Only then evaluate the same +/-1e-6 files with those
fixed counts. Retain the same identity guards, fixed nuisance inputs and
no-fitting restriction. This corrects the phase-comparison protocol without
changing the perturbation or the scientific reproduction acceptance gate.

## Reproducibility

`data/derived/pulsar-sep-response-v1/` includes protocol, both parfiles,
both residual tables, logs, FAILED receipt and `phase-audit.json`. Scripts:
`pulsar_sep_response.py` and `pulsar_sep_response_phase_audit.py`. Session20488
terminated with1 because the analysis guard failed after both subprocesses
completed successfully. No active jobs. Full research objective stays active.

Verification:63pulsar tests passed in17.517s (44048terminal0). The new tests
explicitly expect the real experiment's phase-identity rejection, alongside
synthetic checks of the symmetric arithmetic; they do not mark it accepted.
