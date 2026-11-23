# GW input audit results

Decision: **BASELINE_BLOCKED_WITH_SPECIFIC_INPUT_AND_RESOURCE_GATES**.
Approved steps 1-2 executed as an inventory and blocked baseline specification.
No baseline fit, empirical power calculation or new-physics experiment ran.
The dependency map is documented; not every likelihood dependency is verified.

## Concrete progress

All 235 events in the released cosmology selection map to public PE containers
with matching published MD5 values. Counts: O1 3, O2 7, O3a 33, O3b 22, O4a 76,
O4b 94. Each event's waveform group, release URL, size, checksum and license are
recorded in `data/derived/gw-input-audit-v1/manifest.json`. These are metadata
matches, not downloaded-file integrity checks or verified HDF contents.

The catalog differs from the 236-event list only by GW170817_124104; all selected
events have FAR below 0.25/year and exclude GW231123_135430. The catalog's exact
event identifiers are preserved, not inferred from rounded dates or sky position.

Version drift is real: the currently resolved GWTC-3 release is record 22685054
(v3), while all 22 O3b entries match record 8177023 (v2). Resolved historical
records are pinned in the manifest. Do not silently substitute latest releases.
The GWTC-5 documentation also distinguishes Stable Release 6 from 9; the selected
cosmology list identifies Release 6 and its O4b checksums match those containers.

The [cosmology release](https://zenodo.org/records/20378418) contains a real
reference output, `icarogw_fullpop_spectral.json`: 37,371,566 bytes, MD5
`19a8f54c381eff035b90def3bd56001f`. Its mapping was parsed with Python AST literal
evaluation, not imported. The source has a top-level file write, so importing it
would not have been read-only. That file is a posterior reference, not the input
likelihood. The small H0 summary has a 236-CBC label and is not the comparison
target for our selected 235-event baseline.

## Dependency inventory

| Dependency | Verified | Still required |
| --- | --- | --- |
| Event membership and waveform groups | 235 IDs, catalog hashes, source URLs and sizes | Read exact sample groups and schemas from containers |
| Sampling priors | 7 explicit prior-kind labels; metadata describes embedded priors | Resolve 228 unlabeled catalog entries from HDF/configuration, including bounds, measures and normalization; absence of a label is not absence of the underlying prior |
| Calibration and likelihood assumptions | Release metadata describes embedded configuration and calibration envelopes | Inspect each adopted PE setup and whether uncertainty was marginalized; do not double-apply calibration corrections |
| Selection injections | Public cumulative O1-O4b candidate, size/checksum and detailed README | Confirm authors' exact file/version, weighting and threshold adapter |
| Population and cosmology | Named FullPop-4.0 spectral GR reference; software routes identified | Exact prior/configuration, rate normalization and production commit; present-day defaults are not evidence of the production settings |
| Software | Pinned source inspection for icarogw and gwcosmo; dependency declarations read | Reviewed isolated environment and production-version reconciliation |
| Galaxy data | Not required by selected spectral baseline | Dark-siren extension still needs complete galaxy/redshift/selection inputs; no independence claim |

Public injection candidate: record [19500052](https://zenodo.org/records/19500052),
`mixture-semi_o1_o2-real_o3_o4a_o4b-polar_spins_20260410130052UTC-clipped.hdf`,
1,142,135,648 bytes, MD5 `1498cc813a770e6b5da86c8fbf2b3126`.
Its README specifies real injections for O3/O4 and semianalytic estimates for
O1/O2, draw-density fields, generated count, observing time and search FARs.
The O1/O2 detection treatment must therefore not be replaced with an O4 FAR cut.
This candidate is available, but exact identity with the authors' input remains
unconfirmed. Polar and Cartesian draw densities cannot be mixed without the
appropriate Jacobian. The README examples were read, not executed.

## Resource accounting

- Full selected PE containers: **89,295,221,112 bytes (89.30 GB)**.
- Plus one cumulative injection candidate and reference output:
  **90,474,728,326 bytes (90.47 GB)**, before environments and derived arrays.
- Free at final audit: **131,588,739,072 bytes**; above the 100 GiB reserve:
  **24,214,556,672 bytes**. The full-container route cannot fit within that floor.
- The 90.47 GB figure is a container acquisition/storage scenario, NOT the minimum
  science payload or measured RAM demand. Existing local cache reuse was not
  deducted, and extraction/transient storage needs are not yet measured.
- It also exceeds the standing 10 GiB cumulative scientific acquisition cap.
  Deleting files later would not undo transfer accounting.
- Selected-field remote HDF reads or a compact public sample bundle could be much
  smaller. Neither method, its bytes, nor checksum strategy has been validated.
  Do not promise range support or treat partial-file hashes as full-file checksums.
- Sampling runtime and peak RAM remain **unknown**. No fabricated CPU-hour estimate
  or automatic 32-worker launch; timing requires usable input and approved code.

Source inspection commits (not certified production commits):
icarogw `f8277b79d233393b8ac9f2db00a9ec9b12014ca1`,
gwcosmo `5a4f8c2d56dcdb1c67c8f7606af2a819da81cdcc`.
Icarogw setup declares Python >=3.12 and pinned Bilby/mhealpy/ligo.skymap and other
dependencies; local Python is 3.12.3, but both inference packages and most required
dependencies are absent. No installation was attempted. Latest source contains
ESS/likelihood-variance controls, but those defaults cannot stand in for the
unverified paper configuration. Source license/provenance recorded in receipts.

## Stop and unblock

Do not start step 3. The next useful action is a **bounded selected-field access
and configuration pilot**, not another target-selection or literature batch:
prove extraction of the exact waveform sample group and its prior/calibration
metadata for one pinned event, with remote version identity and transfer-byte
receipts; locate the matching FullPop run configuration and injection adapter.
Only then estimate total bytes, environment cost and likelihood runtime.
A successful one-event pilot is not a 235-event replication. If a compact route
cannot be verified, full acquisition needs revised resources and budgets.
No new acquisition pilot is authorized or running by this results document.

## Reproduction and provenance

Scope: `docs/gw_input_audit_scope_20260923.md`.
Baseline specification: `docs/gw_baseline_spec_20260923.md` (BLOCKED, not runnable).
Sources: `data/raw/gw-input-audit-v1/`; receipts:
`data/index/gw_input_audit_sources_v1.json`.
Manifest and environment snapshot: `data/derived/gw-input-audit-v1/`.

```bash
.venv/bin/python scripts/verify_gw_input_audit.py --test
```

Five tests pass: every retained source hash/size and available publisher checksum;
event membership/FAR; all 235 metadata matches; AST-only reference mapping; exact
manifest replay and local-code hashes. These are provenance tests, not physics.

Added **821,262 retained source bytes**, below 8 MiB; cumulative **2,318,326,869**.
Browser traffic is excluded, consistently with previous accounting. A browser
429 and inaccessible README route were not treated as absence of data; sequential
direct APIs succeeded. No bulk HDF downloads, source execution, installations,
samplers, outreach, spending, deletion or background jobs. Older closures remain.

Primary release navigation: [GWTC-5](https://gwosc.org/GWTC-5.0/),
[GWTC-3](https://gwosc.org/GWTC-3/), [GWTC-2.1](https://gwosc.org/GWTC-2.1/).
Exact versioned API responses and per-event links are saved locally.
