# SPARC Candidate Data Gate

Previous goal turn made progress by closing the bounded EPTA provenance audit.
This batch reread research_route_review_20260925.md, heavy_curvature_results,
allfield_physical_scale_results and bh_absorption_gate_results. Heavy-field
corrections were tested first as requested; they do not justify reopening a
large astronomical effect in the tested regime. No closed route is reset.

## Candidate Question, Not A Selected Theory

Can a single acceleration relation predict held-out galaxy rotation curves
after distance, inclination and stellar mass uncertainties are propagated?
This is a potential low-acceleration gravity stress test, not a direct quantum
gravity experiment. Neither a fit nor residuals alone discriminate dark matter
from modified gravity, much less identify a unified theory. Production is not
yet qualified: source conventions, sample selection, error covariance and an
independently reproducible reference remain required.

No existing SPARC/rotation-curve route was found in local docs by targeted rg.
The [author-maintained SPARC page](https://astroweb.case.edu/SPARC/) supplies
rotation curves, baryonic components, galaxy metadata and reference acceleration
summaries. PPTA/EPTA provenance gaps are not solved by this new candidate.

## Acquisition And Inventory

`scripts/sparc_source_gate.py` downloaded four author-hosted products, with
HTTP200 and local SHA256 receipts in `data/raw/sparc-source-gate-v1/`:
SPARC_Lelli2016c.mrt, Rotmod_LTG.zip, RAR.mrt and RARbins.mrt. Total208,334 bytes.
All175 ZIP members passed CRC checks. Source page cites Lelli et al.2016;
RAR file headers instead cite Lelli et al.2017 and its Figure2. These are not
automatically identical samples. No third-party repackaging was used.

`scripts/sparc_inventory.py` rehashed all four payloads. The named175 rotation
files match the175 catalogue galaxy names exactly;3391 rotation rows have eight
finite columns, positive radii and positive quoted speed errors. Per-galaxy
counts, including negative gas entries, are retained under
`data/derived/sparc-inventory-v1/inventory.json`. Negative component velocities
must not be silently clipped or squared without verifying the sign convention.

The reference RAR table has2693 rows and no galaxy identifiers. Its14-bin
summary contains counts summing to2630, not2693. This is an unresolved sample/
bin-domain distinction, NOT evidence of an error or anomalous physics.
Do not pool binned and unbinned summaries as independent measurements, assume
they contain every175-galaxy rotation point, or split anonymous rows into
training/testing sets for galaxy-level validation.

Astropy's CDS reader fails on the galaxy catalogue because stated fixed-byte
positions do not match its whitespace data. Used its structured whitespace
reader with explicit19-column schema and source-specific data_start98 instead;
cross-matched names to ZIP. RAR tables parse with CDS; a '--' dimensionless-unit
warning was retained. Numerical assertions are an inventory check, not a
validated likelihood or astrophysical result.

## Next Bounded Task

Read the master and RAR papers for signed velocity components, adopted stellar
mass-to-light ratios, quality/inclination cuts, and binning domain. Reproduce
the published sample membership or explain why it cannot be reconstructed
from these products before choosing fit tolerances. Do not reverse-engineer
selection cuts to make2630 or2693 appear without a documented rule.

Only after that, predeclare galaxy-level holdouts and a nuisance-aware baseline.
Correlated galaxy-level distance/inclination errors prohibit treating every
radius as independent. If adequate uncertainty/selection information is absent,
retain a descriptive baseline only rather than promoting a new-force search.
No fit, new physical model, altered gravity claim or discovery in this batch.
