# S0-2 Release Closure

## Evidence And Decision

Previous turn identified and acquired author software, but no measured rows.
This batch acquired the accepted paper and supplementary methods from
[arXiv:1907.10731v1](https://arxiv.org/abs/1907.10731v1). Its explicitly linked
author data archive returned HTTP404 in a bounded local request. The earlier
Caltech table/supplement requests returned403. One publisher URL check through
the browser also failed. No exact observation release or posterior chain was
retrieved, and no fit ran. Close this local replay route pending a new working
release pointer; this does not imply the data are unavailable everywhere.

## Full-Paper Checks

Supplement Table S2 identifies Data S1 as 115 RV entries; Table S5 identifies
Data S2 as 46 astrometric entries. Both printed tables are excerpts, not full
substitutes. The terminal data legend repeats the S1 label for astrometry;
Table S5 resolves the intended mapping. Corrected our earlier reversed labels.

Supplement Eqs.S39-S42 use separate RA/Dec covariances with a shared spatial
correlation model, fitting its scale and mixing fraction. Priors are uniform,
but this alone does not specify all reproduction settings. S3 is described as
three weighted posterior chains for Newtonian, GR and free-redshift fits.
These summaries describe the source, not results we have reproduced.

## Consequences For Our Pipeline

No diagonal-error approximation can silently replace the published correlated
astrometric likelihood. Instrument offsets, reference-frame parameters and
light-travel conventions must remain explicit. A few printed rows cannot
establish a fit or a held-out check. Existing software is not a measurement
release; neither illustrative scheduling configurations nor notebook outputs
will be substituted for missing observations.

The redshift parameter tests a combined relativistic observable, not an
independently isolated quantum-gravity effect. Recovering a known GR signal
would be a reproduction prerequisite, not a novel discovery. An external S2
analysis has not been qualified as an independent numerical validation set.

## Durable Records

- `data/raw/s02-source-gate-v1/paper_receipt.json`: accepted PDF, 2,844,679
  bytes, SHA256 and exact acquisition command.
- `data/raw/s02-source-gate-v1/receipts.json`: earlier three HTTP403 outcomes.
- `data/raw/s02-source-gate-v1/software_receipts.json`: two verified ZIPs,
  2,377,358 bytes; source inspected but not executed.
- `data/raw/s02-author-archive-v1/receipt.json`: author-linked URL, retrieval
  time, 50MiB cap and HTTP404; no archive payload retained.
- `scripts/s02_author_archive.py`: bounded, reproducible author-release check.

The combined retained S0-2 payload size is 5,222,037 bytes, excluding tiny
receipts. Keep these references; no bulk cleanup is needed. No background jobs.

## Stop Rule

Do not retry the same URLs or hand-build an orbit fit without the full inputs.
Reopen only for a working public release with verified measurement identities
and sufficient configuration. This is a branch-specific access/qualification
closure, not a global research blocker. Next selection must establish retrieval
of actual numerical data before investing in another model implementation.
The full objective is unachieved; no new physics or independent finding exists.
