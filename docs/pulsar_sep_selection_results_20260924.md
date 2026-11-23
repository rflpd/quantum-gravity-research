# Pulsar timing: data qualified, inference not yet qualified

Date: 2026-09-24. The preceding physical-scale batch made progress and
stopped automatic extensions of the microscopic magnetic benchmark. This
batch identifies and verifies a new empirical input. No discovery claimed.

## Physical question

Test a differential gravitational coupling involving the neutron star in
PSR J0337+1715. GR predicts the departure parameter Delta=0. This is a test
of strong-field gravity, not a unique quantum-gravity prediction. A confirmed
departure would constrain candidate theories, not identify a final theory.
No heavy-field correction calculated locally is being reassigned to Delta.

[Voisin et al., 2411.10066v2](https://arxiv.org/html/2411.10066v2)
uses a pulsar/white-dwarf triple and compares planet and red-noise explanations
of timing structure. Its quoted 95% limits are |Delta|<1.5e-6 or2.3e-6,
respectively. These are published limits, not ours or evidence of a violation.
Sections2,3.3 and4 are the relevant data/model entry points; version header
is24 January2025. The paper identifies instrumental calibration concerns
between MJD58631 and58780 and excludes that interval. It also already tests
both main nuisance explanations, so merely repeating that comparison is not
novel. Initial searches were bounded and do not establish that this is the
latest or best available test.

## Verified local acquisition

[Author release, Zenodo13899771](https://zenodo.org/records/13899771)
provides data, software and analysis separately. Acquired only:

| Product | Exact retained bytes |
| --- | ---: |
| record.json | 6,402 |
| Readme.md | 845 |
| Data.tar.bz2 | 493,129 |
| Total added retained source bytes | 500,376 |

The two published file MD5 checksums match; all three have local SHA256 and
retrieval URLs/timestamps. Checksums establish file integrity, not scientific
correctness or author authentication. The metadata response is locally hashed,
not accompanied by a publisher checksum. No Analysis, Paper or Nutimo archive
was fetched. No author code was executed. All acquisitions completed.

Archive inventory and receipt: data/derived/pulsar-sep-v1/inventory.json.
No members extracted onto filesystem. The archive contains two timing files
and a readme. Its data readme labels one as the published selection and notes
existing solar-angle and outlier cuts in both; neither is unselected raw radio
data. File SHA256 for Data.tar.bz2:
7d223daff5b1f8c1a36007ab97f02354dddf48b5838306818370d116119ce161.

## Offline row checks

We parsed the released fixed FORMAT1 schema, preserving decimal MJD precision
and excluding commented records. This is a narrow inventory parser, not a
replacement for an established pulsar timing parser or barycentric pipeline.

| Check | Published selection | Before instrumental cut |
| --- | ---: | ---: |
| Active timing rows | 12,474 | 13,534 |
| Comment lines | 429 | 429 |
| Exact duplicate active rows | 0 | 0 |
| Rows in closed interval58631..58780 | 0 | 1,060 |
| MJD ordering | sorted | sorted |

Both span56492.305416889269051 to59480.159759980791637 and identify
observatory ncyobs. Comparing complete tokenized row multisets proves that
the published file equals the companion file with precisely that interval
removed. There is no unexplained membership difference. Line counts alone
would have overcounted the observations because of comments and a header.
These are our file checks, not a reproduction of the timing inference.

## Decision and next bounded batch

Data-access gate passes. Scientific production remains unqualified. A
candidate question is whether Delta remains stable across independent
instrument-epoch subsets after complete nuisance refitting. Such a check
must first be compared with existing analyses and assessed for information
loss; splitting data is not automatically a useful independent test.

Next inspect the released timing-model source and analysis manifest, without
running author code, to locate: exact initial parameters; ephemeris and clock
dependencies; masks and pulse-number handling; likelihood and parameter
priors; Delta derivative; planet/noise fit configuration; and baseline
reference residuals. Start with the small software archive and metadata;
do not download the247MB analysis archive until its contents are needed.
Cap that inspection at2MiB newly acquired source and one serial download.
Then decide whether a bounded baseline reproduction is feasible and whether
the proposed robustness test adds anything not already reported. No new
fit, anomaly claim or custom timing engine is authorized by this data audit.

If that gate fails, preserve the dataset and its precise missing-input
record rather than filling gaps with a sinusoidal residual fit. Pulsar
timing is one candidate; this batch does not establish it as the optimal
route to quantum gravity. Ultimate objective remains active and unmet.

## Reproduction and verification

Frozen acquisition script: scripts/pulsar_sep_inventory.py. Frozen row audit:
scripts/pulsar_sep_rows.py. Receipts pin both scripts and the scope. Existing
outputs cannot be overwritten by rerunning these entry points. Offline replay:

```bash
.venv/bin/python -m unittest tests.test_pulsar_sep_inventory
```

Four tests pass in2.165s: publisher/local hash and size replay; exact row/mask
replay; schema, comments and decimal precision; unsafe archive rejection.
This is not the full research test suite. The initial shell inspection printed
too much of one timing file and was truncated; the row counts above come from
the complete archive parse, not that display. No installations, fits, large
downloads, active jobs, deletion or outreach. Prior frozen science unchanged.
