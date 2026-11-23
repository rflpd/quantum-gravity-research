# Momentum refinement and reusable radial moments

Completion update: the coupled run described below subsequently finished
all512 jobs and passed its radial/spatial/mass gates. See
`holographic_bulk_cached_collar_results_20261015.md` for the terminal report,
hash verification, exact aggregation replay and remaining scope limits.
The launch description below is historical, not a live-process assertion.

## Fixed observable and completed comparison

The previous turn passed fine spatial-panel and source64 comparisons at
s=.08,.28, but not a coupled radial integral. The next check keeps source64,
spatial panel order7, square[-2,2]^2, regulator epsilon=.04,R=.4,ell=.16
and observations(.8,.3,.4),(1,0,0) fixed. It compares momentum quadrature
order12->16->24 and transverse ky cutoff384->512 at order24.

The x momentum cutoff remains48 throughout and is NOT independently varied
by this run. The inherited Gaussian damping is not a substitute for a
documented total-error bound. Source, spatial and radial numerical errors
also remain distinct from momentum error.

holographic_bulk_collar_momentum.py schedules96 jobs with32 workers and one
BLAS thread each. Six cases (three settings times two depths) each use16
paired source partitions without renormalizing weights or introducing
cross-source Wick products. The order12 reference is the frozen source64
report. Per-part absolute integrals are not full-source cancellation ratios.
Thresholds are fixed at1e-3 for tensor/trace refinement and1e-14 for total
source-weight agreement. All96 jobs completed and the report exits0.

| Refinement | Maximum tensor change | Maximum trace change |
|---|---:|---:|
| momentum order12->16 | 4.33516e-6 | 9.81735e-11 |
| momentum order16->24 | 5.25622e-10 | 1.96392e-11 |
| ky cutoff384->512 at order24 | 9.55545e-8 | 2.50097e-9 |

Every1e-3 gate passes; partition mass has zero reported difference.
These are finite-square, fixed-depth observable checks, not uniform or
whole-space error bounds. Momentum16/cutoff384 is the conservative setting
selected for the next coupled radial integration.

Report: data/derived/holographic-bulk-collar-momentum-v1/report.json
SHA256 a9a528011721a59524c031cb268f08ad9c44b292cb94da690da75969c93c1779.
All28 recorded input hashes match current files; no full replay is claimed.

## Validated reusable moments

U,V,W depend on source depth, moment quadrature, radial regulator and the
ordered momentum magnitudes, not on the cap-source quadrature or its
partition. holographic_bulk_moment_snapshot.py saves these arrays in an
exclusive NPZ artifact. Metadata records depth, moment order, epsilon,
radius, inner radial order/normalization and SHA256 of the moment,
Dirichlet cross-kernel and collar-weight implementations. Loading requires
identical metadata and momentum ordering, finite correctly shaped arrays,
and disables pickle loading. Returned moment arrays are read-only.

CachedMomentPlane wraps an already constructed source partition and
rejects moment requests at other depths/orders. It reuses only U,V,W;
the P/Pz leg kernel and source contractions are still computed normally.
No interpolation, truncation or physical-state change is introduced.

Three cache tests check exact source2->source4 plane equivalence at the
same moment settings, wrong depth/order/momentum/radial-regulator rejection,
exclusive writes, and changed-code-manifest rejection. The last test was
added after the initial benchmark had captured the original two-test hash;
it was moved to test_holographic_bulk_moment_snapshot_code.py so the
already-hashed test file and benchmark remain intact. The numerical cache
implementation was not changed.

## Production-setting cache checks

At z=.08,momentum order16,ky cutoff384,moment order24, a snapshot takes
5,719,038 bytes. Under concurrent load, computing and writing it took
105.848s; loading and validating took.0284937s. These are component timings,
not an overall solver speedup. The snapshot is not used by the running96
momentum jobs, whose original implementation/provenance remains unchanged.

The first fresh/cached plane check used source64 partition0/16, whose weight
is only3.55464e-27. Although its arrays matched exactly, that partition
alone is a weak representative of actual signal size. A separate retained
control uses partition8/16, weight.00169682233747, at six spatial points.
Its reference peaks for T,S,F are7.57915e-4,1.42269e-5,7.42160e-6. All three
cached outputs are bitwise identical to fresh computation. The nontrivial
weight/signal gates pass. This is still not a full integrated-source test.

Reports under data/derived:

    holographic-bulk-moment-snapshot-v1/report.json
    d949b1efb8c7db9e308b64464ef0a4271267c1497b7092e5dd931dccc24d1dd6
    holographic-bulk-moment-snapshot-control-v1/report.json
    cb0d8b25898f94ee46936297c2ed581942529bd2f1c6e101410700556b7f17df

Snapshot artifact z0.08-order16-cutoff384.npz in the first directory:
SHA256 d3c9824898d31b64b0c3ddde3e396fd8396ad447b87c84575d15a2cd6826570f.

## Next coupled integral

A delegated implementation prepares a new finite-collar radial integrator
with strict source, spatial and momentum report/hash prerequisites. Planned
cases are spatial5/radial4,spatial5/radial6,spatial7/radial6, with the same
radial panels0,.02,.08,.2,.4. At fixed momentum16/cutoff384 there are40
unique depths, so prepare40 moment snapshots instead of repeating radial
moments separately for every source partition. Eight paired partitions per
depth give512 source-response jobs over the64 integration slices.

Parfit the 2nd (01a13e91-bff8-74a2-bc00-a18fca515292) implemented only the
new driver and its tests, with no production launch. Parent reviewed the
contraction factors, aggregation, source mass, upper-bound labeling and
prerequisites. Parent then added rejection of conflicting input hashes
between preflight and import-closure collection, instead of allowing a
later hash dictionary to overwrite an already verified dependency.
The final grouped run of driver/cache tests passes14 tests. This is not
an independent physics review or a whole historical-suite result. Agent
is CLOSED.

Actual preflight first failed on the missing momentum report and created
no output directory. After the96-job report finished, preflight passed
all required fine gates and input hashes while preserving historical failed
panel/source gates in its evidence. The old source16 helper remains blocked
by its own prerequisite; it was not bypassed.

The new source64 coupled integral was then launched with all six numerical
thread environment variables set to1 and32 worker processes. Output is
data/derived/holographic-bulk-cached-collar-integral-v1. Runtime session14305,
parent PID1977230 at launch; these handles must be revalidated, not assumed
live from this note. It is currently preparing40 snapshots before512 response
jobs. No final report or converged radial result is asserted at this point.
No resume interface exists; do not blindly restart into the exclusive output
directory or treat partial checkpoints as completed evidence.
