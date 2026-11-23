# Nonperiodic preparation stress and total conservation

## Implementation

The previous turn implemented the nonperiodic scalar component. This turn
adds ContinuumPreparation in holographic_bulk_continuum_preparation.py.
It inherits the same continuous Dirichlet scalar legs and uses the existing
radial U,V,W moments, with exact external Gaussian-times-cap f and grad f.
It does not replace those external factors by their finite Fourier inverse.

With kappa=-sqrt(2)*N and source weights understood:

    Tprep_zz = kappa sum [f U f + div_X(f grad_X W f)/2],
    Tprep_zi = kappa z sum f partial_i V f,
    Tprep_ij = 0,
    C/2 = kappa z^3 w'(z) sum f P f / 2,
    F = C/2 + z^2 Tprep_zz.

All tensors returned are covariant matrices, including the explicit z in
mixed entries. The API requires 0<z<=R; global assembly must supply exactly
zero preparation stress above R. It must not discard the exterior scalar
stress. Moments are cached only for three (z,order) pairs per instance.

## Retained failures and refinement

Initial runner: four points (.03,.3,.4),(.16,.3,.4),(.28,.3,.4),(.16,.3,.18),
source8, ky cutoff256. Refinements source16, cutoff384 and moment24->32
are at the last point only. Report exits1, intentionally retained:

- source8->16 FAIL: tensor4.13249%, C/2 5.00539%, threshold.1%.
- exact-source Fourier inversion FAIL: maximum1.72000e-4, threshold1e-4.
  Error is maximum absolute leg error divided by the heat peak.
- cutoff256->384 passes tensor3.21049e-6 and C/2 4.73579e-8.
- moment24->32 passes tensor3.29876e-17; C/2 unchanged.
- directly differentiated preparation divergence passes2.51766e-8.

Separate refinement report at (.16,.3,.18), cutoff384 unless noted:

| Refinement | Relative tensor | Relative C/2 |
|---|---:|---:|
| source16->24 | 8.14588e-5 | 6.66905e-5 |
| source24->32 | 1.98995e-6 | 2.57920e-6 |
| cutoff384->512, source24 | 3.28335e-7 | 2.56291e-9 |

All pass1e-3. Inversion errors for source16/24/32 at384 are
2.02213e-5/2.06629e-5/9.93875e-5; source24 at512 gives6.65530e-6.
These pass1e-4, but the source32 maximum is close to threshold and is not
monotone in source order. Adding source nodes changes where this maximum
is taken. This is not uniform inversion control or a bound on weighted
observables. More momentum-order/transition/inner-radial checks will be
needed where the response integral is sensitive; scalar checks alone do
not establish accuracy of every preparation derivative.

## Actual combined conservation and trace

The preparation runner measures centered derivatives of its tensor, with
steps1e-5 and5e-6, and compares to sqrt(2)z^2 sum j grad L. An independent
agent correctly notes that this identity can pass even when finite Fourier
inversion f_Q differs from exact f. Therefore a second runner independently
differentiates the scalar tensor and ADDS the measured preparation
divergence, rather than constructing either divergence from the other.

    nabla_a T^{ab} = z^4 partial_a T_ab - z^3 T_zb
                    + z^3 delta_bz sum_a T_aa.

The combined residual is normalized by the preparation forcing norm.
Across the four source8 points and the cutoff384 cap point, maximum
relative residual5.46877e-4 passes1e-3. At the cap point256->384 improves
5.46877e-4 to6.47438e-5. Halving finite-difference step does not remove
this residual, consistent with finite inversion error rather than just
differentiation error. It is not an exact numerical Ward cancellation.

The same runner independently finite-differences S to test

    tr_g Tbulk = -(Box-3)S/4 + C/2,
    Box S = z^2(Szz+Sxx+Syy)-z Sz.

Maximum relative trace error9.57080e-5 passes1e-4. At the cap point384 the
maximum is1.14098e-5. This is a scalar trace test; adding z^2 Tprep_zz gives
the full F algebraically. No trace Green convolution or metric is computed
by these new runners. The conservation tests are source8, not the refined
source24/32 configurations, and should not be presented as joint finest
source/cutoff/derivative validation.

## Independent review, tests and provenance

Hilbert the 2nd (01a13e58-ef56-7921-ab56-ec7467ea4a14) independently checked
signs, powers, reflection, U/V/W identities and C/2. Review:
holographic_bulk_continuum_preparation_review_20261015.md.
No numerical production was independently rerun; the combined conservation
supplement was parent work after that static review. Reviewer CLOSED.
Nine focused tests pass across preparation, collar, exterior and overlap.
No entire historical test-suite pass is asserted.

Reports and SHA256:

    holographic-bulk-continuum-preparation-v1/report.json
    121434787534b793af9ce42b96333d7c8bb6dd580a4ab5f0077a969c6eb158e2
    holographic-bulk-continuum-preparation-refine-v1/report.json
    cfff561958041a535eeae428cad227ae098e34a9d3fea4c33c4eb65f4d247ac2
    holographic-bulk-continuum-conservation-v1/report.json
    2ae5f481aced5624f4ce124ee7b9ab9099372b009697921b03f71c8978a99444

These live under data/derived. Input hashes11/4 verified against current
files, not a full replay. The conservation report is alongside them in
holographic-bulk-continuum-conservation-v1, with its own three verified
input hashes. Independent review SHA256:
c9b671468947ec2daf2c6d7731c5db7fd758fc4dd6938d6614dca44826396141.

Reproduce in a separate workspace with output directories absent:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_preparation_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_preparation_refine.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_conservation.py

First command should exit1 after recording its failed coarse gates; later
commands still run independently. All owned processes have terminated.

## Next gravitational-response milestone

Implement full-space source assembly with continuous collar fields,
zero preparation extension above R, and the same nonperiodic exterior
scalar. Reuse the reviewed Hilbert-domain shortcut, not periodic-source
projection. For covariant source tensors, the full lower-index G2 kernel
contracts with raised source s^4 T_cd and measure s^-3 ds dX:

    hTT_ab/G = 16*pi integral ds dX s G2_ab;cd Ttotal_cd,
    h_ab = 2(-pi G S + psi_extra)g_ab + hTT_ab,
    (Box-3)psi_extra = 4*pi*G*F.

Batch observation-plane contractions and cache radial moments before a
large integral; current single-point contractions are a validation path,
not yet an efficient whole-space solver. Retain complete kernel structures,
handle its integrable coincidence singularity explicitly, refine boundary
and spatial tails, and do not promote a truncated-domain integral to the
full metric. The next result should be an actual response component with
convergence evidence, rather than more isolated preparation identities.
Selected modular surface, matter, counterterms and unfitted entropy sum
remain required. Prior and current turns progress; full goal ACTIVE.
