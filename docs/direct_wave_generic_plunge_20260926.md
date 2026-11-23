# Generic-energy plunge validation

Date: 2026-09-26. Previous radial batch was progress. This batch implements
the actual stated release constants, not the earlier exact-ISCO approximation.
It validates trajectories only; no emitted waveform or new physics.

## Coordinates and implementation

`scripts/direct_wave_generic_plunge.py` uses L=L_ISCO and
E=E_ISCO*(1+1e-5), with the outer radial turning point computed from these
constants. The discrepancy with the paper's printed radii remains unresolved;
we do not tune E or L to hide it. Units G=c=M=1.

Use y>=0 with gap=d*exp(-y^2), r=r_plus+gap and d=r_turn-r_plus.
This removes the square-root singularity at release and retains a positive
horizon gap even when addition rounds r to r_plus. Factor the radial potential
as R=r*(r_turn-r)*(-q(r)), where q is the quotient of R/r by r-r_turn.
The finite limit of sqrt(1-exp(-y^2))/y is evaluated explicitly at y=0.
Equations for t,phi,tau cancel the gap against Delta analytically. The
tortoise coordinate uses log(gap), not log(r-r_plus).

Initial t=phi=tau=0 at release. This is NOT the paper's peak-aligned time.
Endpoints solve rstar=-110. DOP853 and RK45 are compared on4001 y points.
An independent second-order radial proper-time equation starts from zero
radial velocity and stops at r=2.2; its t,phi,tau are compared at that point.
It uses the unfactored potential and its derivative, not the transformed RHS.

## Results

Immutable output: `data/derived/direct-wave-generic-plunge-v1/`.
Report includes script/array hashes, errors and endpoint states. Arrays retain
horizon_gap and rstar separately from the rounded radius.

Across spins .5,.6,.7,.8,.9:

- Maximum DOP853/RK45 coordinate-time difference:2.36e-9 M.
- Maximum independent proper-time crosscheck difference:1.91e-10
  (coordinate time); phase<3.3e-11 and proper time<9.2e-11.
- Metric-derived energy and angular momentum agree with constants within3.7e-14.
- Timelike norm error<2.7e-12, tested only where gap>.01 to avoid coordinate
  cancellation. This is not a direct norm test at the horizon.
- t,phi increase and rstar decreases on the sampled grid.
- Endpoint gaps range from5.61e-23 to2.94e-15 M.

Two additional unit tests pass: finite release limits and explicit-gap horizon
behavior, including dphi/dt approaching Omega_H and dt approaching -drstar.

```
.tools/pybhpt/bin/python scripts/direct_wave_generic_plunge.py
.tools/pybhpt/bin/python -m unittest discover -s tests -p test_direct_wave_generic_plunge.py
```

Single-threaded BLAS/OMP. All commands terminal. No background job.

## Integration constraint and next action

For spins .5 through .8 the final double-precision radius equals the horizon
even though the stored gap is positive. Do not feed those rounded radii to
pybhpt, and do not claim that preserving a trajectory gap validates the source
operator there. The current source coefficients also form Delta by subtracting
ordinary radii and need separate near-horizon care.

Next perform one-frequency trajectory-source integration over a representable
exterior interval, with the initial source ramp and varied late endpoints,
resolution and TEUK/GSN methods. Validate W along each actual radial grid.
Only if the omitted endpoint contribution demonstrably converges can it be
neglected; otherwise use an analytic near-horizon source treatment or higher
precision. No assumption that a source taper fixes loss of precision.

This is GR-control construction, not evidence about quantum gravity. The
broader research objective remains incomplete.
