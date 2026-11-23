# Public pyRing Implementation Check

Previous goal turn: no progress toward research (user-requested status explanation).
This batch checks concrete public source rather than repeating toy controls.
No observations were fitted and no new physics was found.

## Evidence And Scope

The GitLab API for project 10295 is publicly readable. Two branch snapshots
were selected from its public branch list:

- EFT_QNMs: a4b1cc7c1a2d8fbec0e88730081eddfac8c05b81
- EFT_QNMs_updated_coefficients: cc22a2a7e03d5b6a88572b31c107e4cee537fa71

These are August 2026 snapshots, not an established historical environment
for the July 2026 paper. Branch names are leads, not provenance links.
The source acquisition script is `scripts/pyring_implementation_inventory.py`.
Cached responses and URL/size/SHA256 receipts are under
`data/raw/pyring-implementation-inventory-v1/`. Downloaded source is not executed.
Git blob identities are checked for selected source files against pinned trees.
The initial broad coefficient inventory encountered HTTP 429. Acquisition was
narrowed to source/configuration files and given serial pacing and bounded
rate-limit retries. Partial inputs were preserved rather than downloaded again.

## Source-Level Findings

At the first pinned commit, `pyRing/initialise.py:1047` identifies the EFT
option with arXiv:2307.07431 and offers cubic_even, cubic_odd, quartic_1,
quartic_2 and quartic_3. `pyRing/waveform.pyx:72` contains the corresponding
plus/minus coefficient dictionaries. This is not evidence of implementation
of the scalar/pseudoscalar theories in 2506.14695v2.

The separate EsGB option (`initialise.py:1046`) cites 2103.09870 and
2207.11267. `utils.py:1088` defines `EsGB_corrections`; its explicit coefficient
dictionary contains only domega_220 and dtau_220 and rejects other modes.
This does not provide the missing validated high-spin 220/330 response.

The EFT waveform does include independent plus/minus amplitudes and their
negative-frequency conjugates (`waveform.pyx:1320` onward), with a common
angular response in the final sum (`waveform.pyx:1359`). Similar structure
does not prove identical coupling normalization, prior restrictions, excitation
assumptions or event configuration to the target publication.

Some archived coefficient files, including the updated coefficient README,
are Git LFS pointer text, not coefficient payloads. Hash agreement for a pointer
verifies only the pointer. Do not read these as tables or claim a numerical
prediction is reproducible from them. No LFS numerical payload was acquired.

The target paper's Data availability section links GWOSC strain and the general
pyRing repository, without pinning a commit/configuration in that section.
This is a bounded source audit, not a proof that exact code is unavailable.

## Decision

Do not substitute these branches for the paper's implementation. Keep the
paper as background pending an explicit code/configuration link. No further
generic branch browsing or toy support controls are justified without a new
specific lead. No author-bias claim follows from this audit.

Next research batch should compare an independently usable public likelihood
and event against an explicitly supported modified-gravity spectrum, including
mode content, spin coverage and source-frame mass. A candidate must pass those
checks before expensive fitting; preserve the current high-spin hold.
The ultimate quantum-gravity goal remains incomplete.

## Completed Verification

The paced retry completed successfully. Archive: 140 HTTP response files,
763,704 bytes, including 114 Git LFS pointers retained from the initial
inventory. Full tree metadata covers 157 and 508 entries respectively; selected
source/configuration inspection covers 8 and 9 files, not every tree entry.
The updated branch's `initialise.py:1046-1047` repeats the same EsGB and EFT
theory descriptions. No exact paper implementation link was established.

All cached response hashes and sizes pass; the selected source Git blob IDs
match pinned tree metadata. Inventory regeneration matches offline:

    .venv/bin/python scripts/pyring_implementation_inventory.py --verify

The script also passes py_compile. These checks establish source integrity,
not scientific correctness or full numerical reproducibility. All jobs terminal.
