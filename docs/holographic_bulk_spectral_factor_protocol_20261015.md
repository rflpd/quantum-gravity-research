# Spectral factor feasibility and residual enclosure

This is a separate evaluator feasibility experiment. The active crossed
spatial production remains unchanged and uses full dense matrices.

At Fourier orders24/32 and four fixed depths(.4106592704278897,.8,2,
7.351557289164234), construct the frozen exterior P and Pz matrices with
radial36,Q36,cutoff128,transition64. P is source independent; source2 only
avoids needless source-array setup. Keep the original positive source legs
unchanged. Compute rank64 factors from SVD, store all factors AND the original
matrices, and certify residuals against those exact finite binary64 arrays.

For each product A_ik B_kj, compute the nearest binary64 product and expand
one nextafter step outward on each side. Accumulate lower/upper endpoints
with an outward step after EVERY addition. Subtract these product intervals
from the exact stored P with outward rounding. Thus the real residual lies
entrywise in [L,U], conditional on standard IEEE754 round-to-nearest kernels,
correct nextafter adjacency and gradual underflow. Check Linux fegetround
and a subnormal sanity probe; these are runtime checks, not hardware proofs.
Reject any nonfinite interval endpoint. Do not use a BLAS dot product for
interval accumulation or assume SVD singular tails certify reconstruction.

Let E_ij=max(abs(L_ij),abs(U_ij)). Its outward-accumulated Frobenius norm bounds
the residual. A separately downward-accumulated norm of P gives a denominator
for a relative upper bound. The norm accumulations expand each square, sum
and square root outward. Fraction-based tests compare with exact rational
products/sums at ordinary, extreme and subnormal scales.

The certificate is for finite matrix approximation ONLY. It does not bound
the analytic Fourier integrand or any cutoff/quadrature. It does not yet
bound the extra arithmetic of C@(A@B) versus (C@A)@B, field/gradient errors,
quadratic stress or contracted metric response. Four sampled depths do not
establish a uniform continuum result. P and Pz require separate controls.
Underflow/overflow and tiny denominators must remain explicit.

Before adoption: propagate residual and arithmetic bounds through both
derivative jets, original positive source weights, quadratic stress and the
actual Green-function contractions; compare saved physical checkpoints and
new crossed geometry; measure whole-ring timing including factorization and
caching; independently review scope and error accounting. A numerical speed
gain is not permission to change the state, fit the replica target, overwrite
frozen evidence or silently change a production backend.
