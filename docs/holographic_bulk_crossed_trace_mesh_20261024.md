# Frozen direct planar flux quadrature and scalar inverse control

This supplements step2 of the prospective crossed-trace protocol before
any numerical output. It does not alter its physical scope or thresholds.

Use b=(-.5,0),c=(.5,0), R=1, and epsilon=.2,.05. The original surface
integrand is -6 F^2[epsilon^-2-1/A-1/B], with
F^2=epsilon^6/(4*pi^2*A^3*B^3), A=epsilon^2+(x+.5)^2+y^2,
B=epsilon^2+(x-.5)^2+y^2. Integrate x=tan(theta), y=tan(eta),
theta in(-pi/2,pi/2), eta in(0,pi/2), doubling for y reflection.
Split theta at atan(x) for x=0 and -.5,.5 plus each center shifted by
plus/minus epsilon and plus/minus4epsilon. Split eta at atan(epsilon),
atan(4epsilon),atan(1). Sort/deduplicate panels; retain the full infinite
domain. Use tensor Gauss-Legendre orders64 and96 on every panel.
Require agreement with the parameter formula <1e-6 relative and the
64->96 comparison <1e-8. Save both results, not only the finer one.

Also check one direct scalar inverse with observation on the geodesic
between b,c, where their boundary directions are opposite. Exact angular
integration reduces (G3*tau_bc)/F to

```
(9/4) integral_0^infinity exp(-2rho)*sinh(rho)
       *(1+sinh(rho)^2/3)/cosh(rho)^4 drho.
```

Evaluate at50digits with radial panels0,1,3,6,infinity and compare with1/4
to relative1e-40. This is one nontrivial inverse control, not a uniform
numerical proof of the full Green-domain argument. No new tensor inverse,
actual source production or common regulator is supplied by this check.
