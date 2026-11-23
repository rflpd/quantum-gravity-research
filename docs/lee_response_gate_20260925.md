# Lee Response Reproduction Gate

## Decision

The thesis-only full experimental replay is **not qualified**. Measurements
are available, but the matching run-level apparatus state is incomplete.
Do not replace missing positions with perfect centering, fit an arbitrary
separation shift, or label the resulting residuals new physics.

Previous batch was progress: it recovered 95 science runs. This batch advances
the input audit with an explicit run join and source-level unit check.

## Available Versus Missing

| Required input | Evidence in pinned thesis | Status |
| --- | --- | --- |
| Signed torques and errors | Appendix A.1, printed pp146-150 | All 95 runs extracted |
| Per-run horizontal positions | Appendix A.2, pp150-152 | 46 centering rows, only 8 overlap science runs; 87 science positions absent from this table |
| Radial correction coefficients | Table 2.1, p15 | Seven coefficients for each of three harmonics extracted; not absent as previously possible |
| Wedge dimensions/mass loss | Tables 4.1-4.5, pp24-31 | Numerical source available; mass-unit inconsistency below must be resolved |
| Glue/surface properties | Tables 4.6-4.8, pp35-38 | Numerical source available |
| Alignment history | Sections 5.7-5.9, pp59-63 | Drifting z zero and changed center/tilt described; full run-by-run history not identified |
| Fourier-Bessel response | Chapters 2 and 11 | Formula and interpolation procedure available, original numerical response grids not acquired |
| Tilt and radial correction formulas | Appendix B, pp155-157 | Available; does not supply missing per-run state |
| Nuisance measurements and fitted values | pp132-133 | Available; cannot substitute fitted values for input measurements |
| Separation uncertainty | A.1 and Eq11.1 | Table errors available; exact mapping to the equation's pendulum-position uncertainty still requires verification |

Chapter 11 explicitly uses (x_j,y_j) and apparatus vertical for each run.
Section 5.9 says its summary gives only the first center/tilt configuration.
Section 5.8 describes a center shift after pump work. Thus one global nominal
center cannot be silently assigned to all 95 runs. Missing from the located
tables does not mean these records never existed or are unavailable anywhere.

## Reproducible Join

`scripts/lee_response_inventory.py` extracts Appendix A.2 and Table 2.1 from
the hash-checked thesis text. Outputs in
`data/derived/lee-response-inventory-v1/` include both CSVs, source lines,
PDF pages, output hashes and explicit overlapping/missing run identifiers.

Overlap: run6276, run6802, run6804, run6807, run6810, run6813, run6816,
run6819. These repeated identifiers are the same runs, not independent data.
Their centering torques are not substituted for corrected A.1 measurements.
No values are imputed and no covariance is invented. Coefficient dimensions
must be established before evaluation; the nearby formula defines variables
but does not explicitly state a complete numerical unit convention.

Run `.venv/bin/python -m scripts.lee_response_inventory` (refuses existing
output directory). Tests: `tests.test_lee_response_inventory` and
`tests.test_lee_torque_table`.

## Verified Unit Inconsistency

Rendered PDF pages 39 and 144 (printed 27 and 132) were visually inspected.
Table 4.2 labels mass removed in grams, e.g. foil 4 m120 = 1.19856(13).
The parameter-fit table repeats mA120 = 1.19856 +/- 0.00013 but labels it mg.
The same pattern occurs for the other three mass parameters. This is present
in the PDF, not merely a text-extraction error. Treat it as a source-unit
inconsistency, likely a table-label problem, NOT evidence of an incorrect
experimental fit. No author confirmation or executed fit code establishes
which units the original software used. Density/geometry and original methods
must settle the convention before implementing mass scaling.

## Next Bounded Action

Check the public university item attachment inventory and original author/group
links for a run-level parameter table or response/code deposit, specifically
the 87 missing science positions, tilt history and separation convention.
Use no private share and do not repeat denied publisher requests. If no matching
public inputs are located, close the thesis-only constraint route pending those
inputs. A standalone kernel calculation may be mathematically useful, but is
not a replacement for this experimental validation and must not prolong the
route through synthetic parameter scans.

No fit or discovery. All processes finished. Keep sources and negative audit
results; the overarching quantum-gravity objective remains unresolved.
