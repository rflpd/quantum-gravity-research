# Overtone convention gate

Date: 2026-09-26. Previous goal turn: progress (two-resolution comparison).
This batch resolves the apparent n=5 spectral oddity as a prior-art feature,
not a diagnosed package bug. No pole substitution or new waveform run.

## Evidence

Sago, Isoyama and Nakano, Universe 2021, 7, 357,
DOI https://doi.org/10.3390/universe7100357, Appendix C, Figure A5.
Primary PDF: https://inspirehep.net/files/19a62840be378fdc7685b6049494a0bf

Acquired 1,298,781 bytes in
`data/raw/direct-wave-overtone-gate-v1/sago2021.pdf`.
SHA256 ee6f3747d9e405ec2693814e146d5af87586a1752b2c6e34b2f98e01c912c1e8.
UTC, redirect and size receipt retained. The qnm documentation acquisition
returned HTTP403; retained in receipts, no bypass. Search-result snippets
are not being treated as a locally acquired documentation artifact.

Visually inspected PDF page22 (zero-index21), rendered with pdftoppm.
Figure A5 top-left shows the l=m=2 n=5 branch separated from nearby branches,
and explicitly flags its unusual behavior. Filled circles are spin0.95.
Axes are 2M*Re(omega) and -2M*Im(omega), not the remnant-mass-divided
frequencies printed in our reports. Our high-spin n=5 point corresponds
approximately to (1.037,1.456) in these plot units, consistent visually with
the brown marker. This is qualitative prior-art consistency, not a numerical
independent eigenvalue validation or a measurement digitized from the figure.

Pinned upstream `data/raw/direct-wave-filter-v1/gw_data.py`, NR filter around
lines147-156, directly calls qnm.modes_cache(s=-2,l=...,m=...,n=...)(a=chi).
It does not reorder overtone labels by current damping or real frequency.
The same code warns that p/r denotes primary/mirror, not prograde/retrograde.
Our negative-conjugate construction for the negative-m mirror pole matches
that algebraic convention. Exact analysis notebook mode lists and dependency
versions are not established merely by matching this generic implementation.

## Decision

Retain the selected n=0..6 spectrum. Non-monotonic n=5 behavior alone is not
evidence of a solver failure and is not a new finding. Do not remove it or
replace it with n=7 to improve a horizon comparison. A fully independent
eigenvalue calculation remains a separate, currently unjustified expense.

Next inspect the actual evolving source/transfer model and its applicability
to the fixed early NR interval. In particular, distinguish the model's true
late-time horizon limit from the finite-window instantaneous frequency.
Retrieve and inspect primary equations before writing a model fit. The
current diagnostic is a test of a simplified identification, not a test
against the entire published model. No new detector data required yet.

All jobs terminal; no discovery; ultimate goal remains active and incomplete.
