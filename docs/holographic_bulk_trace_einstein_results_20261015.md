# Exterior Einstein Response of the Extra Physical Trace

Computed the actual-source convolution of the noncoincident Green Hessian
derived in holographic_bulk_trace_green_hessian_argument_20261015.md.
This gives E[2 psi_extra g]/G at three points outside the collar. It is
needed for the later trace subtraction, but is NOT the full gravitational
response: the -pi G S conformal term and remaining TT metric are absent.

Configuration source16/grid257/box10, radial8 per segment, same regulator.
Used the equivalent trace-only implementation. Integrated psi_extra/G
agrees with the frozen original baseline slices within1.305e-16 relative.
The resulting tensors have maximum relative trace7.211e-15, as expected
outside the compact trace-source support. Both1e-10 implementation gates
pass. Tensor-amplitude domain/refinement checks have NOT been done.

At observation(.6,.3,.4), the provisional covariant E/G matrix is

    [[ .0002243507742,  .0000742297953, -.0012847906758],
     [ .0000742297953, -.0008826442763,  .0005701243910],
     [-.0012847906758,  .0005701243910,  .0006582935021]].

Do not treat these box10 values as certified physical amplitudes. The
scalar trace amplitude's separate box refinement is still required, and
small scalar errors do not automatically bound Hessian errors. No contact
terms are needed at these exterior points; interior extension is unresolved.

Report data/derived/holographic-bulk-trace-einstein-v1/report.json,
SHA256 eacebc0183127a44e39223e9caf7340b6b159cf84ebddddde5ade22a5c12739a.
All16 radial slices checkpointed; report hashes the frozen baseline slices
and implementations. No full replay or independent amplitude review.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_trace_einstein_run.py

This advances the ingredients for the full metric equation. It does not
establish intrinsic curvature, the modular surface term or quantum entropy.
