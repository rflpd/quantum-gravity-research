# Clock-chain audit: a connected reconstruction candidate

2026-09-24. Previous batch progressed by identifying historical tail coverage.
This batch pins maintained inputs and checks the paired clock convention.
No timing model, author code or gravity fit was executed. No discovery.

## Provenance and retained files

IPTA pulsar-clock-corrections commit
52f68d9545fff367a9ceac525ee3c73482d2f0f7, dated2026-09-23, supplies the
maintained candidates. The historical pair uses Tempo2 commit
f9fd985de1bf923afe2f98fd9207a291abf4f5e2. Both were resolved through primary
GitHub API tree records; sizes and git blob SHA1 values were checked during
acquisition, with local SHA256 also retained.

Eight files add2,356,770 retained source bytes, within5MiB. All pulsar batches
now total250,376,076 retained acquisition bytes. Files are under
data/raw/pulsar-sep-clock-v1/. Receipts in derived/pulsar-sep-clock-v1/:
acquisition.json, route-acquisition.json and audit.json. No clocks installed
into an existing environment, overwritten or substituted into a fit.

## Endpoint and coverage findings

The retained candidate route is:

    UTC(NCYOBS) -> UTC(OP) -> UTC(GPS) -> UTC -> TAI -> TT(BIPM2019)

Files in order: ncyobs2obspm.clk, obspm2gps.clk, gps2utc_tempo2.clk,
utc2tai.clk, tai2tt_bipm2019.clk. Endpoint strings connect exactly. This is
not yet a proof that Tempo2 will select precisely this route in an arbitrary
runtime directory. A future isolated runtime must constrain and log the route.

The generic maintained gps2utc.clk ends at UTC(USNO), not UTC. We retain it
as an inspected alternative but do NOT silently identify those endpoint
strings. It also has64 duplicate epochs. The Tempo2-specific file has the
needed UTC endpoint, no duplicates or descending epochs, and last ordinary
entry59879, after the selected data endpoint59480.15976.

Both maintained Nancay and Paris files have last ordinary entry60944. Their
header prescribes cancellation after58000. Exact decimal arithmetic finds
identical post58000 epoch sets and zero paired correction at all2916 nodes,
excluding the far-future sentinel. This is a documented convention, not two
independent measurements whose agreement confirms zero clock error. Between
common nodes the cancellation also holds for identical linear interpolation;
we did not execute or certify Tempo2's full interpolation logic.

Historical Nancay ends before its sentinel at59283.583333; historical Paris
ends at59089. Thus checking only Nancay understated the old pair's coverage
problem. We also found7 duplicate Nancay epochs and2 descending epoch pairs,
both around MJD50822/51112, before our dataset. They are preserved, not sorted
or repaired. We have not shown an impact on the published analysis.

UTC->TAI has ordinary steps through57754 and a far-future constant extension.
This is a leap-second convention, not an observatory measurement stream.
BIPM2019 reaches59879 before its sentinel and explicitly includes recommended
extrapolation. Accordingly, file ranges alone do not establish measured
calibration accuracy or original-author provenance. Maintainer descriptions:
[Nancay policy](https://ipta.github.io/pulsar-clock-corrections/T2runtime/clock/ncyobs2obspm.clk.html),
[GPS conventions](https://ipta.github.io/pulsar-clock-corrections/T2runtime/clock/gps2utc.clk.html),
[BIPM2019](https://ipta.github.io/pulsar-clock-corrections/T2runtime/clock/tai2tt_bipm2019.clk.html).

## Decision and next action

The missing-late-node issue can be addressed with this connected maintained
candidate under its stated policies. That does NOT authenticate the original
runtime or prove a residual replay will pass. This candidate is for a
versioned reconstruction/sensitivity test, not an assertion of historical
identity. Keep the discarded generic GPS alternative and old pair for audit.

Before a build, perform one bounded history comparison: resolve the clock
repository snapshot at the paper's2025-01-24 version date and compare these
five links' blob identities, headers and coverage with today's candidate.
This tests whether the cancellation policy or selected chain changed after
publication. Cap additional metadata/clock acquisition at5MiB, serial; no
new raw observations. Do not claim a difference between snapshots is the
authors' error, or make later calibrations retroactively part of their setup.

After that comparison, freeze a complete reconstruction manifest and cost
the isolated Tempo2 baseline build, with the already declared residual/chi2
tolerance. No further generic clock search is warranted without a concrete
missing link. Exact original runtime may remain unknown; distinguish that
from whether a modern explicitly specified experiment can be reproducible.

## Verification and failure retained

Initial audit code rejected any nonmonotonic file and stopped on the old
Nancay records before producing audit.json. This was an audit limitation,
not a download corruption. Before freezing the successful receipt, the
inspector was changed to retain original order and report descending pairs;
no data were altered. The current candidate files are monotonic. Tests ensure
the parser preserves duplicate/descending samples and rejects nonfinite data.

Ten focused tests passed in1.244s:3 new clock tests,2 runtime and5 residual
tests. Coverage includes all acquisition hashes, exact node cancellation,
route connectivity and the generic-GPS mismatch negative control. No full
science suite, clock interpolation or timing integration was run. Downloader
98210 completed0; no process remains. No installs, fits, outreach or deletion.

```bash
.venv/bin/python -m unittest tests.test_pulsar_sep_clocks tests.test_pulsar_sep_runtime_gate tests.test_pulsar_sep_residuals
```
