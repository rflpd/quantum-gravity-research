# Frequency-Scaled Perturbation Transform

Compute A(d)=integral_-.6^.6 bump(y/.6)cos(dy)dy with Gauss order
max(192,ceil(.6*max|d|)+192), using scipy roots_legendre. Refine by
doubling order. Chunk flattened differences to bound temporary memory;
do not truncate A or diagonalize the q,q' kernel.

Check4097 uniformly spaced differences from0 to2048 at both orders,
requiring maximum absolute change<1e-11. Compare selected differences
0,1,48,96,256,512,1024,1536,2048 against adaptive cosine-weighted
integration at absolute tolerance1e-11. Preserve old Gauss192 error
at2048 as a negative control. These are numerical, not uniform interval
error certificates. Verify evenness and matrix symmetry.

Recompute the old Q48 pilot with the replacement prepare function at
base and doubled eta orders; require relative old-response agreement
and refinement<1e-6. No Q1024 response is computed by this audit.
