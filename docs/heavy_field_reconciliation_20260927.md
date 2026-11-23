# Heavy-Field Evidence Reconciliation

## Outcome

The previous status-only turn did not advance the calculation. This batch
repairs an upstream provenance gap and independently of the audit reruns
the existing quartic calculation. It does not provide independent physical
replication, a new gravitational QNM, or a discovery.

The closure audit previously asserted `leading_plane_wave_R4_phase_match_replayed`
while only inspecting selected fields in a saved report. That claim is now
replaced by saved-report verification and an explicit false flag for arithmetic
rerun by the audit. All three upstream reports have pinned SHA256 hashes.
A negative test changes the upstream tensor settings while leaving its summary
flags intact; the audit rejects the altered bytes.

## Actual Replay

Command: `.venv/bin/python scripts/quartic_phase_matching.py --run`.

New result:
`data/derived/quartic-matching-v1/matching_20260927T184146813905Z.json`.
SHA256: `fa547705cb236808ea237d87ea287b668ce4a16a901f962857a89d6a2013e4c3`.
Elapsed arithmetic/source-validation time: 5.62 seconds; one worker.

Compared against `matching_20260918T182930501969Z.json`, all 15 fields agree:
status, settings, action_coefficients_times_pi2_m4, all_checks_pass,
full_contact_terms, full_curved_Ward_identity, global_causal_contour,
subleading_curvature_operator_matching, physical_gravitational_QNM_shift,
limitations, sources, dependencies, config_sha256, contract_sha256,
script_sha256. All 16 tensor settings match, not merely the success flag.
Wall time and creation date are deliberately not compared.

The updated closure report was generated and verified; four focused tests
pass. The full repository suite was not rerun. No downloads, observations,
fits or deletions were performed.

## Research Direction Restored

Read the existing `eikonal_hierarchy_results_20260918.md` and
`quartic_sign_audit_results_20260918.md` before extending this branch.
They already show why the leading plane-wave cubic zero cannot remove the
full cubic black-hole response. The saved leading splitting ratio is
`abs(S8/S6)=(2/5)*(omega_local/m)^2`, at most 0.004 under the declared
`omega_local/m <= 0.1` screen. This is a restricted hierarchy, not a bound
on the full EFT remainder or a finite-ell gravitational spectrum.

The sign audit already found corroboration from an independent source's
master equations while retaining a conflicting literal published formula.
Do not restart that version search without new evidence or report an
author-confirmed correction.

Next work must identify the actual missing gravitational response terms,
retaining the cubic sector and specifying whether the target is a local
effective-action prediction or a full finite-mass causal response. The latter
requires state and nonlocal/contact information not furnished by the local
coefficients. A missing full nonlocal kernel must not be treated as proof that
no controlled local EFT prediction is possible. Conversely, a local prediction
must not be described as the complete finite-mass answer.

The broad research goal remains incomplete and active.
