# Earth-orientation candidate qualified

Previous turn: progress (library build and stale EOP coverage identified).
This bounded batch acquired one3,648,336byte source file, below5MiB cap,
serial HTTPS with30s request timeout and100GiB disk floor. No runtime file
overwritten; no timing evaluation. Browser directory reads were not retained
source downloads. Acquisition session4746terminal0; no live jobs.

Provider URL:
https://hpiers.obspm.fr/iers/eop/eopc04_14/eopc04_IAU2000.62-now

The named14C04 directory was chosen because the bundled table identifies
itself as14C04. The provider also distributes newer series, so following a
generic current C04 link would not establish the same series. This selection
does NOT authenticate original-author calibration input or publication-date
identity. Source HTTP Last-Modified2026-02-04T19:48:37GMT; response headers,
retrieval timestamp, URL and SHA256 retained in acquisition.json.

Raw path:data/raw/pulsar-sep-eop-v1/eopc04_IAU2000.62-now.
SHA256:9e26da8bc2c8490828f0c1e6ef9587b5d40716e8bac590cf3ab4149f855e5531.
Receipt:data/derived/pulsar-sep-eop-v1/checks.json.
Frozen parser/acquisition:scripts/pulsar_sep_eop.py.

File has the exact format declaration recognized by historical eop.C and
16numeric/date columns. Calendar-to-MJD equality, finiteness and strict
one-day spacing pass. Following Tempo2's year>1966 loader filter yields
21555nodes spanningMJD39491..61045. Every one of12474selected site arrivals
has a lower and strict upper bracket. This removes the bundled table's
1976uncovered-record problem for this candidate only; it is not yet installed.

Comparison over2642common nodes fromfloor(first observation) through59133:
maximum absolute x-pole difference0.000019arcsec, y-pole0.000032arcsec,
UT1-minus-UTC0.0000009seconds. These are input differences, NOT timing
residual errors or a gravity signal. Do not infer that they are negligible
relative to the residual acceptance budget without propagating them.

All30pulsar tests pass in8.587s, including receipt/hash replay, full coverage,
wrong-series rejection, gaps and duplicate nodes. Session80168terminal0.
Existing parsed-source SyntaxWarning remains; no author Python execution.

Next: separate serial Tempo2 build using the actual ax_cv_cxx_openmp=unknown
macro cache variable (inspect generated flags to confirm; don't assume).
Preserve pinned OpenMP-enabled pilot artifacts. Then minimal Nutimo evaluator,
runtime manifest including this EOP candidate, frozen five-link clock route
and DE430. Verify row identity before fixed-parameter PL3 baseline. Compare
residuals against frozen acceptance bounds without parameter/clock tuning.
No need for another general EOP search before trying this qualified candidate.
No new physics; full goal active.
