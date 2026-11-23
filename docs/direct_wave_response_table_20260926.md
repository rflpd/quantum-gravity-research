# Fixed-spin rational response reconstruction

Date: 2026-09-26. Previous turn: progress (response reproducibility gate).
Implemented spin0.7 Table1/Eq6 reconstruction, not a new physical hypothesis.

`scripts/direct_wave_response_table.py` parses MathML alttext from HTML table
S1.T1.2, preserving separate retrograde labels. PDFpage16 visually inspected:
24 rows,14prograde and10retrograde, frequencies6decimals,residues7decimals.
Initial parser omitted the separate retrograde MathML element; paired-count
assertion failed before output creation. Corrected structured parsing, then
reran successfully. Assert24modes,12paired,allpoles in lower half-plane.

ReconstructQ from four origin zeros and horizon zerosj3..10, with paired
prograden3..10/retrograden1..4. Unpaired physical residues determine Eq6;
paired residues derived analytically from residues ofQ. Use exact Kerr
horizon constants at declared spin0.7, not rounded heading values.
No arbitrary correction coefficients or source substitution introduced.

Outputs and all parsed rows:
`data/derived/direct-wave-response-table-v1/report.json`.
Executed with OPENBLAS_NUM_THREADS=1,OMP_NUM_THREADS=1:

    .venv/bin/python -m scripts.direct_wave_response_table

On2001real-frequency points[-2,2], relativeL2 difference between factorized
Eq6 and reconstructed partial fractions is1.2041e-14. Using directly printed
g/c amplitude/phase ratios instead gives2.1897e-4 (~0.0219%). Largest
relative difference in an individual reconstructed versus printed residue
is0.00465. This is a consistency comparison at printed precision, not an
independent validation against the exact Teukolsky response.

At the prescribed complex zeros, directly printed residue sums leave
absolute residuals up to2.356e-4; reconstructed sums leave about2.13e-15.
Zeros are imposed by the construction: their recovery is algebraic, not
physical evidence for horizons. The origin appears four times in reported
arrays; repeated evaluation at0 does not independently test zero multiplicity.

64fixed-seed half-last-digit perturbations of real/imaginary pole and
physical-residue entries yield response relativeL2 variations1.40e-6..1.68e-5
on the same real grid. These draws are a sensitivity sample, not a rigorous
worst-case bound or confidence distribution. Ratio-phase rounding is not
included in this perturbation experiment; no claim that all residue
differences are quantitatively explained by rounding alone.

## Decision

The table supports a numerically consistent approximate reduced response at
this fixed spin when reconstructed through Eq6. Directly summing rounded
reported residues should not be used to diagnose tiny zero violations.
This opens a response-control route, not a full source-to-strain prediction.

Next inspect the effective source integral and public numerical implementation
availability. Require explicit normalization,angular/radial solutions and
source-history prescription before any physical waveform comparison. Do not
replace that source by our approximateh_DW or assert test-particle results
apply unchanged to comparable-mass0305. No new detector/NRfit justified yet.
All jobs terminal; no discovery; ultimate goal incomplete.
