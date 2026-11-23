# Closed-Branch Cleanup

## Latest Storage Check

Follow-up verification at 2026-09-25 16:08 UTC: all eight retired payloads
remain absent, their recorded sizes sum to 2,986,149,997 bytes, and all three
retained JADES cutouts match the SHA256 values in `retirement.json`.
No additional files were deleted. Reviewed raw storage and closure records;
nonlinear-ringdown qualification inputs are not automatically covered by the
older independent-ringdown retirement. Historical verification archives remain
because their redundancy has not been established. Free space remains 119 GiB.

Rechecked raw-directory sizes and the existing closure and retirement records
on 2026-09-25 following renewed authorization to delete proven dead ends.
`df -h .` reports 119 GiB available (86% used); `data/raw` occupies about
11 GiB. No additional payload was established as eligible for deletion in
this check, and no additional science files were deleted. The 2,986,149,997
bytes below are earlier completed deletions, not newly reclaimed space.
Keep the dated closure records and per-branch retirement manifests as the
record of attempted methods, outcomes and recovery instructions. The older
retention CSV is a scouting inventory, not proof that a file still exists or
authorization to delete every file marked as a review candidate.

## Consolidated Recheck

On the user's renewed cleanup request, verified that all eight previously
retired payload paths remain absent: three JADES full frames, one ringdown
archive and four strain files. Their recorded sizes total 2,986,149,997 bytes
(2.99 GB). All eight records contain SHA256 hashes; all three retained JADES
cutouts remain present. This was a path/receipt check, not a fresh hash audit
of every retained research artifact or a remote availability check.

No additional science data was deleted in this recheck. Filesystem free space
is approximately 120 GiB. Preserve results, failed fits, source receipts,
scripts and closure reasons even for stopped approaches. A failed local method
or null result alone does not establish that an entire dataset is disposable.

The three retirement directories below record what was tried, why each local
route stopped, and how to restore inputs:

- `data/retention/jades1175619-retired-v1/`: counterpart promotion rejected due
  to neighboring-source contamination; compact image evidence retained.
- `data/retention/ringdown-retired-v1/`: independent ringdown route stopped at
  convergence/cost and likelihood qualification; extracted references retained.
- `data/retention/ringdown-strain-retired-v1/`: same stopped route's raw strain;
  derived diagnostics and acquisition records retained.

## Additional Strain Retirement

Removed four GW250114 H1/L1 raw strain downloads (4 kHz and 16 kHz),
404,498,531 bytes total, from `data/raw/gw250114-pilot/`. This is additional
to the archive retirement below. The stopped local ringdown analysis failed
convergence and independent-likelihood qualification; this is not evidence
that these observations are scientifically useless.

Before deletion all four SHA256 hashes and sizes matched acquisition receipts.
All four source URLs returned HTTP 200 to bounded HEAD requests. Dry run passed;
the deletion pass rechecked inode, size and modification time, then rehashed
1,617 retained files. Posterior reference samples, derived fits, diagnostics,
scripts, configurations, tests and original acquisition receipts remain.

Records: `data/retention/ringdown-strain-retired-v1/manifest.json` contains
exact paths, hashes, source URLs, restore commands and closure references.
Per-file deletion receipts and `deletion.json` confirm completion.
Procedure: `scripts/retire_ringdown_strain.py` (exact four-file allowlist).
Raw-strain replay requires restoration and checksum verification first;
remote availability is not guaranteed forever. Evidence hashes are snapshots
at deletion time, before this cleanup note and handoff annotations were added.

Active GPS/optical-clock inputs, untested holdouts and other unresolved branches
were not deleted. No scientific analyses were rerun during this cleanup.

## Earlier Archive Retirement

User authorized deletion of proven local dead ends while preserving what was
tried. This pass removed only the redundant bulk source archive for the stopped
independent GW250114 ringdown analysis: 1,671,496,586 bytes (1.67 GB; 1.56 GiB).
Earlier JADES1175619 retirement is separate and is not counted again here.

## What Was Tried

Published reference/configuration extraction, independent ringdown sampling,
multiple seeds, mode choices, numerical/layout controls and a bounded repair.
Convergence/cost and independent-likelihood qualification did not establish a
usable discovery measurement. This is a stopped local approach, not proof that
the astronomical data are useless or that GR was contradicted. See
[route review](research_route_review_20260925.md),
[milestone](physics_bridge_v3_milestone_20260915.md), and
[target selection](target_selection_results_20260922.md).

## Deletion And Verification

Removed `data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz`.
The original publisher-sized payload's SHA256 matched its acquisition receipt:
`18d740c816285451532892466d05de603568dc38169f18057bddf78d01eced36`.
The seven reference subset products also matched their original manifest.
Dry-run verification passed before deletion. The exact inode/size/mtime were
checked before unlinking; all 548 retained evidence files were rehashed afterward.

Durable records (written before deletion, with a separate completion receipt):

- `data/retention/ringdown-retired-v1/manifest.json`: source receipt, checksum,
  exact restore and checksum commands, closure references, retained file hashes.
- `data/retention/ringdown-retired-v1/deletion.json`: successful deletion and
  retained-evidence verification.
- `scripts/retire_ringdown_archive.py`: narrowly allowlisted retirement procedure.

The original Zenodo URL returned HTTP 200 to a bounded HEAD request during this
pass, with content-length 1,671,496,586. No full redownload was attempted, and
future archive availability is not guaranteed. Restore then verify SHA256 before
rerunning scripts that read the bulk archive.

All extracted reference data, fit outputs, plots, scripts, notes, tests, source
receipts and historical checkpoints remain. Historical notes saying the archive
is present describe their original run; this retirement record supersedes those
storage claims, without changing their scientific results or acquisition totals.

## Deliberately Kept

Active cavity data and untouched holdouts; astronomical anchors and catalogs;
Mercury/pulsar evidence; GW selection inputs whose exact replication is deferred;
all historical checkpoints (not proven redundant). No blanket deletion based on
age, file size, weak significance or an unreferenced-file heuristic was applied.
Further retirement requires a specific closure record and reproducible source,
not simply a null result.
