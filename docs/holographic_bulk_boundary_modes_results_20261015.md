# Matched Trace and Force Modes

## Conditional nonzero tensor data

Computed trace and Ward-force modes together for Q=2pi/10, at (Q,0),
(0,Q),(Q,Q), with ell=.16, epsilon=.005, actual source/caps and common
identity subtraction. Fourier convention exp(-i q.x), metric convention
delta W=int B_ij delta g_ij (no1/2). Trace is real and force purely
imaginary by reflected-source symmetry. Reconstruction solves
tr B=t, i q_i B_ij=f_j at NONZERO real Euclidean q.

Baseline source16, y-grid1537, length10, time16, transverse96:

| q | Trace | Im Fx | Im Fy |
| --- | --- | --- | --- |
| (Q,0) | 4.279737843539608 | 1.3437702095927855 | 0 |
| (0,Q) | 1.7450648021139488 | 0 | .5466731730161263 |
| (Q,Q) | 1.5982632770157768 | .5017651702714919 | .5000293309630494 |

The corresponding identity-reference matrices are

    (Q,0): [[2.138676712363241, 0], [0, 2.141061131176367]]
    (0,Q): [[.8750074247014744, 0], [0, .8700573774124744]]
    (Q,Q): [[.8005129755396474, -.001928904339102866],
            [-.001928904339102866, .7977503014761289]].

The candidate curvature reference shifts traces to4.28043787071405,
1.745350331277914,1.5987843756400233 respectively. Force is unchanged;
the difference is a transverse curvature improvement. Neither reference
alternative has been selected as the physical scheme. No fitting to a
replica target, gravitational entropy coefficient or desired tensor occurs.

These are THREE conditional boundary modes, not a boundary field, a bulk
metric, or a completed boundary-value problem. Trace/divergence residuals
at roundoff merely check the reconstruction algebra, not the physics.

## Refinement evidence

Four1e-3 gates pass against baseline. Max relative trace/force norm change:

| Variation | Max change |
| --- | --- |
| source16->24 | 6.63332e-4 |
| grid1537 versus769 | 2.88122e-6 |
| length10 versus20, grid3075 | 2.07383e-5 |
| time16/transverse96 versus24/144 | 4.67101e-15 |

Reference-term changes are at most6.63032e-4,2.998e-8,3.196e-12,0 in
the same order. Tensor Frobenius relative changes are at most6.63317e-4,
2.86852e-6,3.22715e-5,4.230e-15. These are refinement observations,
not certified error bounds, particularly for small off-diagonal differences.

Primary report: `data/derived/holographic-bulk-boundary-modes-v1/report.json`.
Fifteen individual cases are checkpointed; nine inputs are hashed.
Inputs frozen; no full replay claimed. Two shifted-kernel tests pass:
the +Qx*k*J covariance contribution and the time-dependent mixed heat
weight are checked against direct discrete transverse contractions.

## Independent computational cross-check

The oblique mode also uses source12 to compare with independent existing
2D data and a separately evaluated metric-kernel pullback:

- Direct periodic-2D metric variation yields Im force
  (.5024552262519701,.5007193119539871).
- Mixed continuous-kx calculation at matching source12/y1537 gives
  (.5024875619335643,.5007520302704240).
- Relative force norm difference6.48450e-5.
- Stored full2D trace-field projection at source12/grid257 gives
  1.6006144881322644, versus mixed1.6005650764687598,
  relative3.08714e-5.
- Omitting covariance from the direct metric test gives47.2765% relative
  force error. This percentage belongs to this test, not an entropy claim.

Crosscheck report:
`data/derived/holographic-bulk-boundary-mode-crosscheck-v1/report.json`.
All three gates pass. The domains differ in x, so equality is not expected
at machine precision. Source12 cross-checks normalization/implementation,
not the final source-amplitude convergence. No independent agent review
of these new modes was available after the reviewer quota failure.

## Status and next physical gate

All owned sessions9502,34955 terminal. Two focused kernel tests passed;
no new production failures. Earlier scientific failures, including the
small-box crossdomain mask test, remain unchanged. Do not call the whole
test suite green or promote the previous coarse full fields.

The next missing datum is the constant/infrared sector, not more Ward
probe examples. At q=0, force conservation cannot fix constant anisotropic
stress. Derive uniform independent x/y metric variations with the SAME
radial/reference prescription, rather than inserting a zero or isotropic
tensor. Compare with directional q->0 limits before assuming an admissible
global reconstruction. Then identify the regular bulk boundary domain and
apply the qualified trace+TT inverse without adding the physical trace twice.

Three Fourier samples cannot supply a global gravity solution. Physical
counterterms/embedding, actual state dictionary, selected modular surface,
missing matter and full order-G entropy sum remain requirements of the
unchanged goal. Previous/current turns progress; goal ACTIVE.
