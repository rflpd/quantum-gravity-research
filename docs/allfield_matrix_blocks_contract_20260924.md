# Integrated matrix block diagnostics contract

Inspect the completed grouped matrix only. This supplements, not replaces,
its frozen gates. Classify quotient slots h0,h1,G as metric and p0,p1 as
electromagnetic. For metric/metric, metric/electromagnetic and
electromagnetic/electromagnetic blocks, report the fine Frobenius norm,
coarse/fine difference norm, relative difference and largest absolute entry
difference. Use the full symmetric matrix, so mixed orientations both count.
Require each resolved block's relative Frobenius difference<1e-6.

For each of the175 structurally allowed unique upper entries, compare
coarse/fine values. Declare an entry resolved only when |fine| is greater
than1e-12 times its own block norm. Report maximum relative difference of
resolved entries and require<1e-6. Store ALL absolute differences and
resolution decisions, including unresolved entries; no small entry is
discarded or declared accurate by a relative test. A zero block passes
only if both orders are exactly zero, explicitly labelled as such.

These are finite-order diagnostics in normalized Euclidean local-jet
coordinates at r2. They are NOT a rigorous quadrature/tail error bound,
matrix-wide u refinement, physical canonical operator, stability spectrum,
observable or discovery. Save failed diagnostics. Pin source/receipt hashes.
Tests include a small erroneous block hidden by a large total norm, resolved
and unresolved entry handling, exact-zero blocks and saved decision replay.
