# Read-Only Storage Review

## Subsequent Authorized Cleanup

The review below is historical. Following user authorization, three full-frame
JADES1175619 NIRCam images were retired from the rejected X-ray-counterpart
search (neighbor contamination). About 907 MB net was reclaimed. This is a
closed search interpretation, not proof that the field has no scientific value.

The deletion manifest, events, original SHA256 checksums, archive identifiers,
restore commands, and retained FITS cutouts are in
`data/retention/jades1175619-retired-v1/`. The candidate note and derived
photometry/plots remain. Archive products may change: restoration must compare
checksums, not assume byte-identical recovery from a stable URL.

Rechecked on 2026-09-25: `test_retired_jades1175619.py` passes (one test).
`df -h .` reports 119 GiB available. No additional deletion was performed in
this verification pass. Other datasets and historical checkpoints remain:
an unsuccessful model alone does not make its inputs disposable. Preserve
negative results, scripts, provenance, and failure records for future work.

## Original Review

User asked whether data can be cleaned up. No files deleted or moved.

Filesystem reports118GiB available; project occupies about24GiB allocated.
Project totals: data18GiB, tools5.9GiB, primary venv708MiB, prior venv169MiB.
Raw data14GiB; derived products399MiB; verification/checkpoints3.8GiB.
Totals use du and count hardlinked inodes only once within each invocation.
They must not be added to separately measured overlapping directory totals.

## Candidates, Not Deletion Approval

- Existing retention-ledger review candidates still present:0.84765GiB.
  Most is three JADES1175619 NIRCam image tiles. Source URIs, re-download
  commands and handling notes exist; SHA256 fields are currently empty.
  Capture hashes and verify retained cutouts/analysis before any deletion.
  The target was deprioritized as an X-ray counterpart because of neighboring
  source contamination, not proved devoid of scientific value.
- Mamba cache:894537728allocated bytes (~0.833GiB) in single-link files.
  Full isolated cache traversal counts2963832832bytes, but much is hardlinked
  to environments and would not be reclaimed by removing cache links.
  There are210package archives totaling489936138logical bytes, a subset rather
  than an additional saving. Inspect package-manager references and preserve
  package URLs/versions/hashes before removal; do not remove installed envs.
- Verification directory3.8GiB: many historical checkpoint tarballs, largest
  about114MB each. Potential consolidation only after content-level comparison;
  no proof that any entire checkpoint is redundant or safe to delete yet.

Keep current pulsar inputs/toolchains, small results, scripts, source manifests,
checksums, scientific negative results and documentation. The existing ledger
is historical and not a blanket declaration that all other raw files are active.
No larger raw-data deletion has been qualified by this review.

First cleanup review would cover about1.68GiB across images and single-link
cache entries, not a guaranteed reclaimed amount. Existing118GiBfree remains
above the100GiB research reserve. No whole-home/system cleanup inspected.
