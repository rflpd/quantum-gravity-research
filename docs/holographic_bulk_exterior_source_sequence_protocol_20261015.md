# Exterior source sequence on matched geometry

Purpose: measure source convergence independently of the known unresolved
spatial quadrature. Keep the original distance3 baseline nodes/volumes and
both observers. Reuse matched Fourier32 source8 and source12 totals only after
receipt/hash verification and equality of their source-independent geometry.
Compute source16 and24 at Fourier24 and32, cutoff128, radial36, transition64.
Keep original leg weights and fixed Q36. No renormalization or fitting.

Freeze before launch: source16->24 integrated relative threshold1e-3; same
threshold for Fourier24->32 integrated, ring stress and square changes. Report
all8->12->16->24 changes with absolute values, not only the last comparison.
Preserve original failed legacy-image gate and spatial/source pilot evidence.
Even a passing final pair is only a refinement test, not a continuum proof.

Use32 processes, each numerical library one thread. Save every ring payload,
input hashes, job identity and digests. Enforce complete unique spatial
coverage, explicit Q36 and independently reconstructed source masses.
No automatic restart; exclusive output, terminal report even on gate failure.

This does not clear the unresolved angular/radial/domain integration, extend
the ideal-source tail bound to finite quadratures, validate the Fourier cutoff
at all locations, or complete the metric, modular volume/surface, matter,
state mapping, shape, counterterm or entropy ledger. If source refinement
still fails, retain its evidence and identify the next required source order
without changing the state to force agreement.
