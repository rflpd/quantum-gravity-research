# Cavity comparison source pilot

## Concrete progress

Previous goal turn screened duplicate/historical sources. This batch acquired
a real numerical time series, verified it against the repository checksum, and
checked its layout. No oscillation search, coupling bound, or discovery claim.

Source: [Zenodo 5717954](https://zenodo.org/records/5717954),
[API](https://zenodo.org/api/records/5717954). This is a cavity-stabilized laser
comparison, not itself a comparison of atomic transitions. Metadata describes
one-second Lambda-counter measurements, zero-coded invalid samples, and removal
of a 40 mHz/s linear drift for the selected figure-2 segment. Time origins are
relative to 2019-07-06 00:00 UTC. The longer figure-3 product is high-pass filtered;
it must not silently be substituted as an unfiltered longer baseline.

The [existing dark-matter analysis](https://arxiv.org/html/2312.13723v2)
already uses the 41000-second segment. Its response accounts for active link
noise cancellation: the temporal-delay contribution is removed, leaving a
spatial response with sidereal dependence. Thus 2220 km of fiber must not be
treated as an unsuppressed propagation-delay detector. This is prior art,
not a new hypothesis invented here. A scalar coupling is not quantum gravity.

## Local integrity and sample audit

Directory: `data/raw/cavity-source-pilot-v1/`.
File: `833000_s_874000_s_data_for_fig_2.txt`, 956909 bytes.
Repository MD5: `0d87b650b42b3627f1d93a73d7075a08`, matched.
Local SHA256: `70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947`.
The full source metadata and acquisition receipt remain alongside it. The
receipt pins the acquisition script and actual UTC timestamps. No overwrite.

One column, 41001 finite values. Nonzero valid samples: 28804. Invalid zeros:
12197. At the documented one-second spacing, the largest separation between
successive valid samples is 7005 seconds. Preserve the uncompressed time grid
and original file; never reinterpret missing values as measured zero or remove
them and reconstruct contiguous times. Absolute per-sample counter timestamp
convention (start/center/end of integration) remains to be established from
the instrument documentation; the endpoint check alone does not establish it.

Two focused tests pass: file/metadata hashes and repository checksum; shape,
finite values, inferred grid endpoints and presence of gaps. They do not
validate a physical transfer function, noise covariance or likelihood.

    .venv/bin/python -m unittest discover -s tests -p test_cavity_source_pilot.py -v

## Next bounded test

Inspect the original measurement paper's counter averaging, noise budget, drift
removal, link control and overlapping-release definitions. Establish which
parts of the preprocessing can be applied to injected signals. Freeze a
frequency band and noise/coverage validation before any periodogram. First
reproduce a published stability statistic, accounting for invalid samples and
counter weighting. Do not claim a new search merely by repeating the existing
analysis. Any extension must identify independent data or a demonstrably
different identifiable observable; overlapping released windows are not
independent replication. No additional download, author code execution or
parameter scan is authorized by the pilot result alone.

Earlier branch closures remain unchanged. No jobs remain; overall goal active.
