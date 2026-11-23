# SPARC Acceleration Replay

## Result

Using the frozen 2696-row local selection, published disk/bulge mass-to-light
ratios 0.5/0.7, signed V*abs(V) components and Astropy SI conversion yields
positive baryonic and observed accelerations for all rows. Of the 2693 anonymous
published RAR rows, 2669 match reconstructed pairs at the table's two-decimal
log10 precision, with cell multiplicities preserved. This leaves 24 published
and 27 reconstructed unmatched entries. There are 293 shared rounded cells with
multiple entries on at least one side. These counts do not uniquely identify
observations or confer galaxy labels on the anonymous table.

This is substantial numerical agreement of the central-value construction,
not exact reproduction of the sample, its error columns or its likelihood.
No physical model was fitted, no cuts changed, and no new effect established.

## Equations And Sources

gobs = Vobs^2/R; gbar = [Vgas*abs(Vgas) + 0.5 Vdisk*abs(Vdisk)
+ 0.7 Vbul*abs(Vbul)]/R. Conversion from (km/s)^2/kpc to m/s^2 is
3.2407792894443656e-14. Gas already includes the helium contribution.

Conventions: https://arxiv.org/html/1606.09251v1 (mass model definition),
https://arxiv.org/html/1610.08981v2 (Section II.1, Table 1, Section IV.1).
Both primary papers are retained under data/raw/sparc-method-sources-v1/.
RAR.mrt explicitly declares two-decimal log accelerations in its header.

## Reproducibility

- Script: `scripts/sparc_acceleration_replay.py` (refuses existing output folder).
- Output: `data/derived/sparc-acceleration-replay-v1/comparison.json`.
- Output includes every reconstructed galaxy/zero-based row index, SI and log
  accelerations, every rounded comparison cell and both multiplicities.
- All four input hashes checked against acquisition receipts; those receipts
  are copied into the output, with the frozen selection file SHA256.
- Six tests pass across test_sparc_acceleration_replay,
  test_sparc_table_comparison and test_sparc_selection_gate. The SI test uses
  an explicit parsec conversion independent of the runtime Astropy expression;
  negative gas force and duplicate-count preservation are covered.

## Next Decision

Before interpreting the remaining mismatch, propagate half-last-digit input
intervals for the published radius and component velocities through these fixed
equations, then compare with the RAR rounding cells. Treat this as a conditional
round-to-nearest test, not observational uncertainty or an adjustable tolerance.
Use one-to-one matching capacity, retain ambiguity and unmatched rows, and do
not infer source identity from proximity. Never enlarge intervals to force a
match. It cannot repair the already known difference in sample size.

If exact historical selection remains undocumented, stop claiming historical
sample reproduction and specify a separate labelled sample prospectively.
Galaxy-level correlated nuisance parameters and held-out galaxy evaluation are
still required before scientific inference. This weak-field dataset alone does
not identify quantum gravity or distinguish all dark matter/gravity explanations.
