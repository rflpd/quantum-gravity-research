# Actual Two-Dimensional Probe and Cartesian Source

## Bounded results

Implemented full x,y Gaussian Weyl probe with actual source centers,
ell=.16, exponential radial comparator epsilon=.005, two reflected caps.
Identity-only and candidate curvature-reference alternatives remain distinct;
neither has been selected as the physical renormalization prescription.

| Source order | Grid | Probe | Heat | Covariance | Identity W1 |
| --- | --- | --- | --- | --- | --- |
| 12 | 193 | x,y | -.447244832519791 | .148392948744733 | .211320193587717 |
| 12 | 257 | x,y | -.447069906350242 | .148414025698577 | .211181598450032 |
| 12 | 257 | y only | -.733491333937841 | .245406550558863 | .345128060121242 |

All boxes length10 and time order16. Spatial W1 change about6.56e-4
relative, below the preliminary1e-3 threshold. This is not a total-error
estimate. The 257 x,y curvature-reference alternative is .210740976411493,
with reference derivative -.0006231336627825163.

Independent mixed continuous-x/discrete-y implementation at matched source12,
y-grid513, time16, transverse64 gives y-only heat=-.7335001879543943,
covariance=.24542805885279928, reference=-.0015958970170183511 and
identity W1=.3451191121958939. W1 discrepancy is about2.59e-5 relative.
This comparator has different spatial and box discretization; agreement
is a useful normalization check, not an exact oracle or domain bound.

Stored artifacts in `data/derived/holographic-bulk-two-dimensional-probe-v1/`:

- `baseline193-console.json`: transcribed initial terminal output. Initial
  program lacked output/provenance CLI; only those facilities were added
  afterward, not the calculation. No retroactive hash claim for this run.
- `spatial257.json`, SHA256
  `be6a19817e46185a1b8ab6ec596556088632d8af41e1d3cf17f42f36f1a32b0a`.
- `yonly257.json`, SHA256
  `d160d5bcff21f9ef73185801eeea21878649f66b26c88a7612d02c6aa7a525a2`.

Last two artifacts record five input hashes. They are production outputs,
not full replay reports. No full replay or all-gates-pass claim is made.
Code and protocol in those hashes are frozen; add supplements for changes.

## Cartesian source for the Ward calculation

`scripts/holographic_bulk_source_density.py` supplies the source itself and
analytic gradients, avoiding numerical differentiation of scattered weights.
For w=x+iy, z=(w+i)/(i-w), define

    rplus=x^2+(y+1)^2, rminus=x^2+(y-1)^2
    s=.5 log(rminus/rplus)-.5
    omega=.5 sqrt(rplus*rminus)
    j(s)=exp[-s-1/s-1/(2-s)] on 0<s<2, zero otherwise
    J(x,y)=omega*j(s)/(2*pi).

The original measure omega^3 j ds dphi/(2pi) is divided by
dx dy=omega^2 ds dphi. Hence grad J=J[grad log omega+
(-1+s^-2-(2-s)^-2)grad s]. Smooth zero extension introduces no support
boundary delta term. Poles lie outside support. Reflected cap gradients
reverse their y component, not x; combined density must NOT be doubled again.

Independent Cartesian product Gauss400 mass=.03178285422581922 versus
original source_grid(48,96) mass=.031782854184395394: relative1.30334e-9.
Gradient finite differences, reflection and coordinate-pole tests pass.
These are flat scalar-source data, not W_J or the full Ward force.

## Verification and review

Nine tests pass: two new heat tests, three source-density tests, four prior
boundary reconstruction tests. Heat tests cover uniform metric scaling
and nonuniform resolved plane-wave mixing, not production mask aliasing.
No test or run failed. Sessions52947,11064,13197 all exited zero.

Internal reviewer Laplace checked signs, cap factors, FFT measures,
covariance gradient kernel and reference response. They also checked the
source Jacobian, derivative signs, support rectangle and reflection.
No algebra defect identified. This is agent review, not external validation.

Review specifically flags unbounded periodic-image effects from nonanalytic
|p| multipliers and cap underresolution (2.36 intervals at193,3.15 at257).
Early-time products can alias. Localization alone does not eliminate these
errors. Compare heat/covariance separately to expose cancellation.

Reproduce with single-thread BLAS/OMP and python3:

    scripts/holographic_bulk_two_dimensional_probe.py
    scripts/holographic_bulk_two_dimensional_probe.py --size 257
    scripts/holographic_bulk_two_dimensional_probe.py --size 257 --y-only
    -m pytest -q tests/test_holographic_bulk_two_dimensional_probe.py tests/test_holographic_bulk_source_density.py tests/test_holographic_bulk_boundary_reconstruction.py

Optional --output writes exclusively; never overwrite stored evidence.

## Remaining work

Source16 refinement from protocol has not run. Time refinement and larger
box at matched spacing are mandatory before full numerical acceptance.
Use well-resolved mask grids or derive a mixed/spectral treatment; do not
relax thresholds. Then compute a 2D trace field/mode family, not just this
additional Gaussian pairing, and consistent W_J,W_chi, reference and
embedding partners. Only then reconstruct the boundary tensor and apply
the qualified regular bulk trace+TT inverse. Entropy, state mapping and
modular surface/matter requirements remain open under the unchanged goal.
Previous/current goal turns are progress. No owned process remains live.
