# Continuous-source supplement to the failed pair grid

The cap-log-v1 source grid failed by28.7% and6.89%; retain it unchanged.
Replace only the unfiltered pair integral with a continuous planar density
convolution. Preserve source_grid's dphi/(2*pi) normalization: J=Omega*j/(2*pi),
not Omega*j/2. Use Gauss-Hermite standard-normal offsets with configurations
(outer source,inner Hermite)=(48,32),(64,48),(80,64),(64,64).
Require all coefficient differences relative to(64,48)<1e-3.

Subtract the cap-filter correction independently from original report
source32, and record its source16/24 and transition-order changes. Require
their sum relative to the corrected coefficient<1e-6. This is a hybrid
empirical estimate; no certified tail or total effective-action claim.
Test planar density against the exact source quadrature measure before
using it. Keep the failed original estimate separate and unfixed.
