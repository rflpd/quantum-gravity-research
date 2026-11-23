# Finite-response quadrature precision amendment

The frozen primary run completed but FAILED its high-precision integral
check. Retain it unchanged:
`data/derived/nled-finite-v1/finite_20260918T220035462090Z.json`,
SHA256 a6f60ef3eedb3d9f5598e02860739ebb12717a149194ef06d1d232568cc49f31.
Original script SHA256 dd36724dd0f3cac77f861259c3751c6626f0c0b1fb58494da26ed4e9162313fd
is archived as `data/derived/nled-finite-v1/failed_precision_dd36724d.py`.
All15 cases,60 radial integrations completed in10.257559s using15 workers.

All exact identities, moving-horizon checks and radial comparisons passed.
Twelve nonzero-coupling integrals failed1e-22: errors ranged from2.620e-21
to4.249e-15. The maximum radial discrepancy was3.110e-9, within1e-8.
These are retained numerical failures, NOT a falsification of the candidate
formula and NOT a completed batch.

Diagnosis to test: full-potential differentiation subtracts a background
of order r^-2 to extract a correction as small as r^-8. The infinite-range
quadrature visits very large r; a fixed decimal precision loses those
terms before multiplication by growing RN fields. The previous finite
interval log check did not encounter this dynamic range.

Amend only precision handling: inside the full-potential integrand, add
20+ceil(8log10(r)) decimal digits for r>=1, above the existing60 digits.
This compensates for the far-zone hierarchy. Keep the same infinite-range
integral, independent differentiated potential, couplings, tolerances,
solvers, offsets and budgets. Do NOT switch to integrating the already
known coefficient table or relax acceptance. Preserve rational inputs
directly for the exact forcing comparison instead of converting them
through a decimal string; this is a representation cleanup only.

One amended primary and one independent replay are authorized under the
standing bounded research instruction, each with the original600s/10MB
ceilings. Freeze this amendment hash into the new code and ledger. The
failure is resolved only if the amended high-precision check actually
passes. No new source acquisition or other scope change.
