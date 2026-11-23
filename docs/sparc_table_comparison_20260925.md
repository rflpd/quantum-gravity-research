# SPARC Table 2 Comparison

## Result

Original author Table 2 and the previously acquired rotation-model ZIP contain
exactly the same numerical data: 175 galaxy identifiers, 3391 rows, all eight
rotation/surface-brightness columns, and every per-galaxy distance. Comparison
used original within-galaxy row order, with no rounding or tolerance.

This excludes a difference between these two currently served products as the
explanation for the selection mismatch. It does not establish that either is
identical to the authors' historical analysis input. Published-cut reconstruction
still gives 3168 rows before the velocity cut and 2696 afterward, versus the
paper's 3149 and 2693. No points were removed to force agreement; no fit ran.

## Provenance And Replay

- Source: https://astroweb.case.edu/SPARC/MassModels_Lelli2016c.mrt
- HTTP 200, acquired 2026-09-25T12:33:22.841353+00:00; 269518 bytes.
- SHA256: `9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c`.
- Raw table and receipt: `data/raw/sparc-table-comparison-v1/`.
- Per-galaxy comparisons: `data/derived/sparc-table-comparison-v1/comparison.json`.
- Procedure: `scripts/sparc_table_comparison.py`; refuses existing output folders.
- Parser: Astropy explicit ten-column whitespace schema, first data line 26,
  following the inspected original header. All eight numerical columns finite.
- All four earlier acquisition hashes verified before comparison.
- Tests: `.venv/bin/python -m unittest tests.test_sparc_table_comparison
  tests.test_sparc_selection_gate` passed three tests, covering exact/changed
  values, shape differences, nonfinite values and velocity-cut boundaries.

## Next Bounded Check

Reconstruct log accelerations with the published fixed disk/bulge mass-to-light
ratios 0.5/0.7 (Table 1 and Section IV.1 of
https://arxiv.org/html/1610.08981v2). Preserve signed component forces from the
master paper and SI conversions. Compare the anonymous released RAR rows with
the reconstruction at their published precision, reporting unmatched and
ambiguous rows rather than forcing an identity assignment. Numerical proximity
alone is not galaxy provenance and must not define independent holdouts.

Do not scan cuts, adjust distances or change stellar normalizations to reproduce
counts. If a documented explanation is unavailable, explicitly distinguish a
new reproducible sample from reproduction of the published sample. Full error
and nuisance treatment remains unqualified. This result is data qualification,
not a new physical effect or progress toward a demonstrated unification theory.
