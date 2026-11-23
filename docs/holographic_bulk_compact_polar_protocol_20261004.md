# Initial-Face Source-Centered Coordinates

October 4, 2026. The direct rectangular initial-face rule failed independent
face refinement, despite converged internal source quadrature. This is a
coordinate change at the SAME finite cutoff, not a change of observable.
The previous failed report remains unchanged.

Interchange finite compact integrals at fixed cap width and finite radius.
For each external source position b at initial Poincare time0, put
`z=s*sin(theta), x=b+s*cos(theta)`, so the exact advanced root is s.
The scalar jet now evaluates the smooth bump and its derivatives at s
directly. The domain is b in(1.7,2.3), s in(.7,1.3), and

```text
theta0=asin(1/R), alpha=asin(b/(s*R)),
theta in [theta0+alpha, pi+theta0-alpha].
```

Here R>2.3/.7 is the original outer Rindler cutoff. These endpoints solve
`sqrt(x^2+z^2)/z=R`. The original horizon/transverse/time exclusions contain
the entire advanced support, as shown in the compact collapse protocol.

The exact Jacobians give `r dr dY = x/z^3 dx dz` on initial time0 and
`dx dz=s ds dtheta`. Retain the lower-time minus sign, hence directed
measure `-x*s/z^3 db ds dtheta`, and the unchanged raised Rindler kernel
contracted with the transformed per-source gradient. Spatial source bump
is included once. There is no source-dependent fit or normalization.

Compare separate source and angular refinements against relative1e-4,
then compare finite-radius tails separately. Check the coordinate map,
cutoff endpoints, Jacobian and per-source gradient independently. This
test addresses initial-face quadrature only, not full cap integration,
the radial-face error, eta removal or the full graviton contribution.
