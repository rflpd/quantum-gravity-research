# Refined rectangular mean-response diagnostic

2026-10-24. This is a distinct implementation and output series after the
preserved failed v1 preflight. The physical target, source quadrature,
all-mode representation, radial profile, window and integration obligations
remain those of [the original protocol](holographic_bulk_mean_window_protocol_20261024.md).
No old script, report or pack is overwritten.

The [resolution diagnosis](../data/derived/holographic-bulk-mean-resolution-v1/report.json)
isolates two errors. Halving the y mesh from1/16 to1/32 reduces the
inside-collar discrepancy from about4.56e-3 to1.15e-4. The exterior residual
remains3.04e-4 at period32 and9.08e-5 at period48 when y resolution is
further increased. This is evidence of a separate finite-box effect, not
a total error estimate. Discrete Hermitian projection changes the global
Fourier pack by2.23e-16 relative and restores imaginary leakage below
1.10e-16; its sampled real stress is unchanged within the diagnosis gate.

Freeze x mesh hx=1/16, y mesh hy=1/32, periods32 and48, all128 source8
modes and tag rect-v2. Thus grid sizes are512x1024 and768x1536. No source
mode is discarded. Retain the explicitly removed Nyquist lines, then
project F to (F+conjugate(F_-k,-q))/2 before saving. Record both global
and per-mode projection changes; nearly null individual modes can have
large relative corrections without a comparable total source change.

Use the rectangular inverse-transform normalization Nx Ny/L^2. Physical
coordinates, crop widths and negative-momentum maps are separate for the
two axes. Plane integration uses hx hy, boundary Fourier transforms use
hx hy, and boundary momentum quadrature remains1/L_boundary^2. Reflection
reverses only y and changes the xy tensor component's sign. A scalar
complex mode convention is not replaced by a real-cosine factor1/2.

Re-run the same two-point preflight against the same independent
continuous-Fourier reference. Also retain the added adverse transition
point (.015,0,-.1875), whose nonperiodic reference uses y quadrature order24
and cutoff512. Its separately recorded direct-sum discrepancies at hy1/32
are8.39e-4 and8.38e-4, so the selected mesh is unchanged. Keep the original5e-3 gate and additionally
require every discrepancy below1e-3. Conjugacy and imaginary leakage retain
their1e-12 and1e-10 limits. Require unchanged hashes and global Hermitian
projection correction below1e-12. Passing qualifies only the sampled
implementation for the finite-window diagnostic.

Only after this new preflight passes, evaluate all four combinations of
scalar period32/48 and radial order8/12. Keep the original radial panels
through z=4, smooth spatial window1 on r<=4 and0 on r>=6, and independently
zero-padded boundary periods32/48/64. Preserve every radial and boundary
piece, their sums, dense radial replay, reflection checks, all arrays and
hashes. At most32 one-thread radial workers; build with16 BLAS threads
in separate commands. Any failed check remains preserved.

This change does not evaluate or eliminate omitted spatial/radial tails,
center-quadrature error, all frequency/image errors, contacts, or the
physical modular surface. A numerical result is explicitly a finite-window
diagnostic of the raw Euclidean mean target, not a certified full response,
entropy coefficient, regulator limit, novelty or discovery.
