# NS5 Spacelike Resolvent Numerical Contract

September30,2026. Frozen before implementing or running the elliptic
calculation. The [method derivation](ns5_spacelike_resolvent_next_20260930.md)
and fixed five-gap [probe contract](ns5_spacelike_harvest_protocol_20260930.md)
define the same observable/state as the failed sharp-square calculation.
This is not a change of vacuum, detector settings, or success criterion.

## Construction and Fixed Refinements

Use Riccati r'=V+zeta^2-r^2 and log-amplitude'=r, DOP853 with
rtol1e-11,atol1e-13,max_step.05,dense output. Start left r=zeta at-B,
right r=-sqrt(zeta^2+1) at+B. Normalize both log amplitudes at x0=.22
between the spatial supports. Boundaries B12/16 and tolerance control
rtol2e-12,atol2e-14 at B16. Use32 processes and one BLAS/OMP thread each.

zeta panels:0,.25,.5,1,2,4,8,16,32,64,128,192,256.
Orders16/24 per panel. Spatial normalized bump orders64/96 and temporal
triangle orders64/96; both original compact widths. Full cutoffs128,192,256
are panel boundaries. Primary result B16/order24/space96/time96/K256.
One-factor controls: B12; order16; space64; time64; tighter ODE tolerance.
No tuning of gaps/supports based on outputs.

Store radial r and normalized amplitudes for both receivers, zeta nodes,
weights and exact source hashes. Preserve failures and original output.
Exact replay is tested separately from numerical agreement; if last-bit
variation occurs, retain the mismatch rather than relaxing exactness.

## Independent Benchmarks and Gates

- Constant potential m=.7,1.3; zeta=0,.3,3,30 elliptic kernels at
  x=-.08,y=.52 agree with exp(-sqrt(zeta^2+m^2)d)/(2sqrt(zeta^2+m^2))
  to1e-9 relative. Delta-source derivative jump residual<1e-12.
- Constant-mass spacelike W and four derivatives at t=0,.1,.23 and d=.6
  agree with analytic K0(m sqrt(d^2-t^2))/(2pi) derivatives within1e-8
  absolute, using the same zeta quadrature. Include mixed-derivative signs.
- NS5 zeta0 scaled kernel equals log(1+exp(-2y))/2 to1e-9 absolute;
  its x derivative is zero, y derivative=-(1-f(y)), mixed derivative=0.
  Check six pairs drawn from x=-.20,-.08,.04 and y=.40,.64.
- Positivity, Riccati invariant intervals and free-resolvent comparison
  hold at computed samples within1e-9 numerical slack; jump<1e-12.
  These sampled checks supplement, not replace, the analytic comparison.
- Each independent zeta, boundary, ODE, spatial and time refinement
  changes complex M by<1e-7 absolute. No normalization by large local noise.
- K192 to256 changes M by no more than the analytic K192 propagated
  envelope plus1e-7 numerical slack. K256 propagated analytic bound<1e-9.
- Comparison to retained symmetric spectral M at cutoff320: differences
  are reported per setting; provisional compatibility threshold1e-3
  absolute. This is NOT a certificate of the spectral remainder, and
  is not a fit or a replacement for resolvent convergence tests.

## Claim and Tail Accounting

For positive V, the heat-kernel comparison gives
0<G_zeta<=exp(-zeta d)/(2zeta), and resolvent monotonicity gives G_zeta<=G_0.
The Riccati invariant intervals in the method note bound derivative factors.
Thus that note's d_K, B and propagated M envelope apply to the exact
full-line resolvent: evaluate prefactors and test dominance at samples.
This controls ONLY the omitted zeta integral, not ODE/quadrature/string errors.

The finite spectral P_A,P_B are positive partial integrals and therefore
mathematical lower bounds before numerical evaluation errors. Compare
|M| with sqrt(P_A P_B), retaining numerical-refinement uncertainty; do not
label this a rigorous all-error exclusion unless numerical errors themselves
are certified. No positive entanglement claim without all missing local-noise,
perturbative and finite-k controls. No discovery claim from passed benchmarks.

The off-diagonal cosh integral is valid only for strict spacelike separation:
the free resolvent bound yields locally uniform analytic convergence in
|Im(tau)|<d; the spectral Euclidean identity fixes the continuation from
real positive tau. The low-zeta NS5 limit is finite on these compact supports.
Do not use this representation at coincident or timelike points.
