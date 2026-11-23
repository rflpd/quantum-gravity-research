# Interior Causal Time Derivatives

## Result

The previous batch supplied scalar radial propagator values. This batch
checks their first and second time derivatives, needed by the state-
difference stress contraction. All six constant/black-hole case groups
pass joint time-step/grid tests; three focused unit tests pass.
120 Green-function evaluations ran on eight worker processes with one
BLAS/OpenMP thread each. No failed case in this batch; the earlier
propagator failure remains retained in its original directory.

Maximum finest-grid error against the exact constant-potential derivative
is 7.502e-7. Maximum black-hole grid change is 1.177e-6, and maximum
time-step change across all groups is 6.766e-10. These are absolute
dimensionless derivative differences, not precision of a gravitational
observable or certified bounds. No new-physics claim is made.

## Definitions And Exact Control

For the interior constant-potential solution G=J0(mu*s)/2,
s=sqrt(t^2-dx^2), direct differentiation gives

```
G_t  = mu*t*J0'(mu*s)/(2*s)
G_tt = [mu^2*t^2*J0''(mu*s)/s^2
        -mu*dx^2*J0'(mu*s)/s^3]/2.
```

SciPy Bessel derivatives supply these analytic reference values. Numerical
derivatives use the fourth-order centered formulas

```
G_t  = (G_-2 - 8*G_-1 + 8*G_+1 - G_+2)/(12*h)
G_tt = (-G_-2 + 16*G_-1 - 30*G_0 + 16*G_+1 - G_+2)/(12*h^2).
```

All comparisons use t=3, r=4, r'=3, so dx=rstar(4)-rstar(3).
Grid sizes are 256 and 512, time steps .02 and .01. All stencil points
are strictly timelike in the radial problem. Constant controls have
mu=0,.4,1; Schwarzschild controls have mass=.4 and ell=1,2,3.

Pre-run thresholds: finest analytic error <1e-5, grid change <1e-5,
time-step change <1e-6. Neither tolerance was adjusted after execution.
The report retains all five underlying G values per stencil, not merely
the accepted derivatives. Tests verify polynomial differentiation, the
zero-potential derivative and rejection of stencils touching the cone.

## Signs And Scope

These are derivatives of Gret. With the existing convention
[psi(t,x),psi(0,y)]=i*E(t,x;y), E=-Gret at positive time. For a stationary
kernel, differentiating with respect to both endpoint times gives
partial_t partial_tprime E=-E_tt. Mixed angular/time derivatives likewise
must retain the sign from differentiating the second endpoint time.

The full radial distribution is theta(u)theta(v)H. Its derivatives have
light-cone delta terms, which this interior stencil neither evaluates nor
approximates. A value at t=3 inside the cone is usable for the declared
separated contraction, not for a convolution crossing the characteristic,
coincident Ward identity or renormalized metric response.

## Next Bounded Calculation

Use the pinned radial occupation samples to build deltaS, restricted to
the stated ell1/2 occupation change and frequency band. Reconstruct E and
its derivative entries with partner ell1/2/3 from the new causal data,
including the 1/(r*r') factors and angular harmonics. Form the exact
linear-in-deltaS Wick difference and integrate both spheres.

Propagate both derivative grids/time steps, both occupation quadratures,
and angular quadrature refinement. Compare to the old double-filtered
state difference as a distinct observable, not a number required to match.
Retain the ell3 contribution separately. A finite occupation change is not
the full Unruh state; make no full-state or gravitational-pole inference.
If convergence fails after the cancellations, improve the deficient input
rather than expanding the physical scope or reporting the difference as
new physics.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/massive_causal_derivative_control.py
python3 -m unittest discover -s tests -p test_massive_causal_derivative_control.py -v
```

Report: `data/derived/massive-causal-derivative-v1/report.json`.
The script and propagator implementation hashes, thresholds and all
derivative settings are retained. No new source downloads, installations,
observations, QNM solves or full-suite claim.
