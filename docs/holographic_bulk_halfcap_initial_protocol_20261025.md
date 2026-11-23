# Frozen original-source initial-face diagnostic

2026-10-25. This protocol precedes computation. It is one supporting
diagnostic within the adopted physical-prescription cycle, not its selected
modular E/L residual or a replacement completion criterion.

Use equations (5)-(7) of
[the source argument](holographic_bulk_halfcap_source_argument_20261025.md),
the canonically normalized boundary-mode candidate, kappa=1 (restore an
overall sqrt(kappa)), and the original fixed scalar and preparation.
The sources are ket index47 and reflected-bra index83 of source_grid(8,16).
Their center measure weights are recorded, not multiplied into each
individual b,b attachment. No source renormalization or fit is permitted.

Evaluate E=1,3 and both decaying bank signs beta=+1,-1, with Fourier
q=+E. Spatial translation is the exact phase exp(i E bx); the opposite
chirality is its complex conjugate. Reflection reverses the scalar y
derivative. Report separately the yz, yx and yy stress contributions.
The entire x line is integrated by Fourier convolution, with internal
p'= -E-p and l=p+E/2. There is no periodic or spatial box.

The radial integral is 0<z<32/E. Split at .04,.1,.2,.4,1,2,4,8,16
when within that interval. Internal l is in [-48,48], with symmetric
panels at 0,.05,.2,.5,1,2,4,8,16,32,48 and E/2. The radial spectral
variable nu is in [0,512], with boundaries 0,.125,.5,1 and every integer
thereafter. Two fixed Gauss rules are used:

| Rule | l per panel | nu per panel | z per panel | cap transition |
| --- | ---: | ---: | ---: | ---: |
| coarse | 16 | 24 | 16 | 64 |
| fine | 24 | 32 | 24 | 96 |

Reuse the accepted analytic cosine transform of the actual radial
profile and stable masked-cap Laplace transform. Neither the cap nor
the Gaussian is evaluated at imaginary time. Save input hashes, exact
script and protocol snapshots, quadrature nodes, Fourier stress and
radial component integrands. Artifacts are new and never overwritten.

The prospective gates are:

1. All values finite and all eight source/E/rule tasks complete.
2. For each individual component and each summed bank coefficient,
   abs(fine-coarse) <= 2e-8+2e-5 max(abs(fine),abs(coarse)).
   Report the largest ratio to this fixed allowance, including cases
   with cancellation. This is a refinement diagnostic, not a rigorous
   quadrature error certificate.
3. The analytic omitted radial-tail bound in (9) is below 1e-10 in
   every case. Its independent review is required for describing it as
   a proved bound. Other cutoffs and floating-point errors remain
   explicitly uncertified.
4. The deliberately wrong omission of the entire initial face must
   be distinguishable: for the ket upper bank and reflected-bra lower
   bank, where the boundary preparation term is exactly zero, require
   abs(J) > 10*(2e-8+2e-5*abs(J)+abs(fine-coarse)). This only tests the
   significance of retaining that face, not the selected modular sum.
5. Input hashes remain unchanged during computation; output is <1GB;
   computation wall time, including failures, is <=600 seconds.

One eight-task campaign, maximum eight concurrent workers with one BLAS
thread each. A parent deadline terminates unfinished workers, retaining
their completed artifacts and a failure report. No automatic retries,
post-hoc gate relaxation, wider parameter scan or extra campaign.
Compilation/import and static review precede the campaign; numerical
tasks start only after script and protocol are frozen by the manifest.

For a ket, the upper complete Poincare-bank half-vertex equals J_+;
for the reflected bra the analogous lower half-vertex equals J_-.
On the occupied source bank the additional boundary functional B is
required and remains uncomputed here. These Poincare banks are not the
paper's regular/excess regions. The modular compensator, RT charge,
constraint/contact placement and complete matter contribution remain
open. Passing this diagnostic is partial progress only.
