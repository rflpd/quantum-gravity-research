# Continuous-momentum collar scalar

## Scope and construction

Implemented scripts/holographic_bulk_continuum_collar.py using the existing
Dirichlet cross_kernel at every positive z, including inside the radial
source support. This is the scalar part only, not the conserved total
source. It retains the inhomogeneous radial equation; it does not extend
the exterior image jet through its singular support or splice tensors.

The cap amplitude is the full Gaussian transform minus its analytic upper
tail, plus the compact smooth-cap transition. The erfcx representation
comes from holographic_bulk_radial_source_contraction.power, now retaining
complex amplitudes rather than squaring them. Bra amplitudes are ket
complex conjugates. Every momentum integral carries dk/(2*pi), with no
box normalization, discrete constant mode or periodic images.

Symmetric composite Gauss-Legendre momentum panels include extra breaks at
0,.25,1 to resolve the |k| dependence near the origin. Baseline uses order12,
kx cutoff48 with panel width4, ky cutoff128 with width8, transition64,
radial36, source16. Unique hypot(kx,ky) values reduce radial-kernel work.
Field and derivatives are contracted before forming the scalar stress.

## Evidence

Three new tests check complex cap transforms against independent position
quadrature (q=0,3,40,160,320); actual scalar legs/gradients against the
exterior representation; and all three interior observation derivatives
against finite differences. Seven tests pass when run together with the
existing exterior and overlap tests. This is not a full-suite result or
an independent-agent review.

Production samples (.03,.3,.4),(.16,.3,.4),(.28,.3,.4),(.8,.3,.4).
All thresholds were set to1e-3 before execution. Separate refinements:

| Change | Max relative tensor norm | Max relative S |
|---|---:|---:|
| source16 to24 | 3.13975e-5 | 3.29240e-5 |
| momentum order12 to16 | 2.12840e-7 | 5.91728e-9 |
| ky cutoff128 to256 | 4.09367e-5 | 1.55600e-5 |
| radial36 to52 | 2.14861e-14 | 2.13163e-14 |
| transition64 to96 | 1.63201e-16 | 0 |
| exterior overlap at z=.8 | 2.12679e-7 | 2.09311e-9 |

Six configurations ran with six processes and one BLAS thread each. All
jobs terminal, report exit0. These are pointwise refinement differences,
not rigorous error bounds, componentwise accuracy, whole-space convergence
or regulator removal. The x cutoff has not been independently varied.
The independent exterior formula is checked only at one production point.

## Reproduction and remaining work

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_continuum_collar.py tests/test_holographic_bulk_continuum_exterior.py tests/test_holographic_bulk_continuum_exterior_overlap.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_collar_run.py

The runner requires its output directory absent; use a separate workspace
for replay, preserving the current evidence. Report includes ten input
hashes and per-configuration checkpoints:
data/derived/holographic-bulk-continuum-collar-v1/report.json
SHA256 da7d4dcf2da70b543e8d0c423026f93f925c076330bc9f5b0a5b997faf4e4a2f.

NEXT implement preparation U,V,W contractions in this same continuous
representation, using exact Gaussian-times-cap f and its gradients for
the external source factors. Test Fourier inversion separately rather
than imposing a bandlimited f to manufacture a Ward cancellation. Include
C/2 in the trace and z^2 Tprep_zz, then test total conservation and overlap.
After that evaluate complete regular TT kernel plus physical trace once.
Full metric, modular surface, matter, counterterms, entropy comparison and
novelty remain unresolved. Goal ACTIVE. Prior status-only turn was no
progress; this turn implements and validates a needed scalar component.
