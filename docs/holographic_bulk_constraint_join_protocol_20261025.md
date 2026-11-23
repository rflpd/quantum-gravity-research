# Constraint/join diagnostic protocol

2026-10-25, before reading the saved source jets for the new diagnostic.
Scope: the parent CJ1--8 derivation and its separately assigned reviews.
No source generation, production integral or complete-entropy claim.

1. Check CJ3's explicit kernel against its Legendre ODE, diagonal limit,
   the derivative formula and a tiny independent GNG integral if useful.
   Check the exact modular-window width CJ5 and positive-part weight CJ7.
2. Reuse the three saved `holographic-bulk-scalar-spectral-v1/jets-*.npz`
   arrays only after matching their frozen report hashes. Preserve all128
   ket centers and their original weights. Complete the reflected bra
   exactly at y=0: even stress components double, odd current cancels.
3. Compare pointwise scalar kernel densities for source points0 and1,
   and0 and2. Point0 is inside the original disk; points1,2 are outside.
   Include the ordered positive-part modular-speed weight. Use the saved
   low/high/reference jet methods. Their relative density differences
   must be below1e-5 to classify these finite samples as stable. Retain
   any failure without changing that threshold. No continuum source
   error or integrated sign is inferred from this check.
4. An adverse local-kernel control must give zero window overlap when
   v_p=v_q. A swapped ordered placement must reverse the positive-part
   support. Dropping the nonlocal inverse must not be called a zero of
   the original constraint coefficient.

The saved-data computation uses one process and produces only a small
JSON receipt. The two independent internal reviews must be read before
adopting the physical scope or the claimed global limit. The new
Euclidean derivative is not the primary's continued T2 limit.
