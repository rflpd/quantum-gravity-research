# Retention Plan

Last updated: 2026-09-13.

The project should keep searching for as long as possible by retaining the
evidence trail, not every large raw product forever. No science file should be
deleted just because a first pass was uninteresting. It becomes reclaimable only
when the local ledger records what was checked, why it was low value, and how to
fetch it again.

## Rule

Before deleting any large file, preserve:

- local path;
- file size;
- source URI or archive identifier;
- exact redownload command when possible;
- checksum when practical;
- derived CSV rows, plots, or notes showing how it was handled;
- processing status: not linked, processed to local output, or documented;
- retention recommendation and reason.

The ledger command is:

```bash
. .venv/bin/activate
python scripts/build_retention_ledger.py
```

For stronger provenance before a cleanup pass:

```bash
python scripts/build_retention_ledger.py --hash
python scripts/build_verification_manifest.py
```

## Recommendations

The ledger writes:

```text
data/retention/retention_ledger.csv
```

Core columns:

- `source_uri`: archive URI or URL used to recreate the raw file.
- `redownload_command`: resumable command to fetch the same file again.
- `handling_status`: whether the file is linked to local derived evidence.
- `handling_records`: CSV, derived output, or doc files that mention this raw
  input.
- `retention_recommendation`: keep/review/reclaim decision.

Important labels:

- `keep_active_evidence`: active target, anchor object, catalog, or current
  modeling input.
- `review_large_active`: large file still referenced by evidence; inspect
  before deleting.
- `reclaim_candidate`: large raw file not referenced by current evidence and
  has a source URI recorded.
- `review_reclaim_candidate`: known low-value or test lane that can probably be
  removed after confirming its ledger row.
- `review_source_before_reclaim`: large unreferenced file without a source URI;
  do not delete until provenance is recovered.

## Current Policy

Use disk in three tiers:

1. Keep catalogs, manifests, docs, scripts, and derived CSVs.
2. Keep active science anchors and all files feeding current ranked candidates.
3. Reclaim large raw FITS files only after they are ledgered and reproducible.

This lets future iterations say: "we checked this, it produced no useful
signal, here is the evidence row, and here is how to download it again."
