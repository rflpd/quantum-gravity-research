# SPARC Printed-Precision Gate

## Outcome

Maximum one-to-one matching capacity is 2673 of 2693 published central-value
pairs, using the 2696-row reconstructed sample. Thus at least 20 published
entries cannot be accounted for under this fixed rounding model. One maximum
assignment leaves 23 reconstructed entries unused. This is not an observational
anomaly: neither the historical source version nor exact selection is established.

There are 3572 feasible edges. Twenty reconstructed rows have no compatible
published pair at all: 19 from UGC07524 and one from UGC00128. Fifteen published
rows have no candidate; the remaining five unmatched published entries arise
from one-to-one capacity limits. There are 703 reconstructed and 716 published
rows with multiple candidates. A saved maximum assignment is not a source-ID map;
unmatched membership can depend on which maximum assignment is chosen.

## Fixed Test

The author Table 2 header declares two decimal places for R, Vobs and the three
component velocities. The test permits independent closed +/-0.005 intervals
around each, with fixed disk/bulge M/L 0.5/0.7 and frozen sample membership.
The anonymous RAR log accelerations have +/-0.005 dex rounding cells. These
are conditional round-to-nearest bounds, NOT measurement-error bars. Even
printed zero components receive the same conservative bounds. No tuning ran.

Signed component function v*abs(v) is monotonic. Its endpoint sums provide
baryonic numerator bounds; positive Vobs endpoints provide observed numerator
bounds. For each target acceleration interval [g_low,g_high], a compatible
radius lies in [numerator_low/g_high,numerator_high/g_low]. BOTH accelerations
must admit the SAME radius in the printed radius interval. This avoids the
false matches that separate acceleration rectangles could permit.

SciPy sparse maximum bipartite matching enforces one-to-one capacity. Saved
assignments were checked for unique targets and actual graph edges. This is
ordinary floating-point interval arithmetic, not a formally outward-rounded
proof; closed endpoints conservatively include rounding ties.

## Evidence

- Script: `scripts/sparc_rounding_gate.py`.
- Results, every candidate edge and one maximum assignment:
  `data/derived/sparc-rounding-v1/results.json`.
- All four raw input receipt hashes checked; selection hash retained in results.
- Nine tests passed across the four SPARC test modules. New controls cover
  shared-radius rejection, signed-force bounds and matching capacity.
- Local catalogue and ZIP distances agree for both no-candidate galaxies:
  UGC07524 4.74 Mpc, UGC00128 64.5 Mpc. No distance was adjusted.

Two bounded web searches (`SPARC "UGC07524" correction RAR` and
`SPARC "UGC 7524" updated rotation curve`) did not establish an author correction
explaining the mismatch. A separate original study exists at
https://arxiv.org/abs/1703.08096, but its existence is not evidence of a change to
this release. Third-party fits and copied tables were not adopted as authority.

## Next Decision

One bounded author-release/history check for UGC07524 is justified by the local
concentration of unmatched entries. Do not keep searching arbitrary tolerances,
relabel anonymous RAR rows, or discard this galaxy as a physics outlier. If no
documented resolution is available, close exact historical sample reproduction
as unresolved and specify a separately labelled sample, nuisance model and
galaxy-held-out evaluation before fitting. Preserve all mismatch evidence.
No quantum-gravity claim, new fit or independent physical validation resulted.
