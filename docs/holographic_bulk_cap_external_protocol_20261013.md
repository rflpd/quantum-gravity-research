# Fixed-wall external inversion and truncation protocol

Prove external Fourier L1 bounds for C2,C0,R(z) and q(z) using
Q>=max(p,2rho), the full tensor norm and the exact absolute source mass.
Keep w>0 fixed. Distinguish a convergent Euclidean inverse from a
physical causal/state-selected inverse or uniform zero-wall limit.

Replace the earlier approximate mass in the error bound by an interval
enclosure. Integrate the angular Omega^3 factor analytically; use
monotonic endpoint envelopes for each s interval. Evaluate the envelopes
with mpmath interval arithmetic, then round exported float bounds outward.
Use 1024 and2048 subdivisions and require both enclose the direct
source64x128 and96x192 estimates, with the finer interval narrower.

At w=.08, z=.2,.6, derive the external metric h=q/z^2 tail bound and
find integer momentum cutoffs whose interval-evaluated bound is below
1e-6 absolute Frobenius norm. Compare closed exponential-moment integrals
with independent scipy quadrature to relative1e-10 at cutoffs64 and256.
This validates a conservative budget, not an actual position-space
metric value. Freeze the report, code and tests; replay unchanged inputs.
