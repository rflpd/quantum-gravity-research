# Next operator test: transport the finite collar under interval modular flow

2026-10-24. Unreviewed parent derivation; no numerical control has yet been
run. The successful free scalar spectral pilot is in Poincare time. It
does not make the fixed-collar operator a local conformal primary or prove
the Rindler modular continuation used in the selected diagram.

For the interval [-a,a], use unit-rapidity AdS Killing generator K=xi/(2pi),
where xi is the vacuum modular vector:

```
K^t=(a^2-t^2-x^2-z^2)/(2a),
K^x=-t x/a,                  K^z=-t z/a.
```

At t=0 define the original radial observable
O_w(x)=N integral w(z) partial_z psi(0,z,x) dz, phi=sqrt(z)psi.
An active scalar pullback by the bulk isometry gives
delta_K psi=z^-1/2 K(phi)=K(psi)+(K^z/(2z))psi. Thus at t=0,

```
delta_K O_w=N integral w(z) partial_z[f(z,x) partial_t psi] dz,
f(z,x)=(a^2-x^2-z^2)/(2a).
```

If one instead treated this fixed-width observable as a point-local
boundary primary at t=0, its generator would be
delta_naive O_w=f(0,x) partial_t O_w; the primary conformal weight term
vanishes on this slice. Their proposed exact difference is

```
delta_K O_w-delta_naive O_w
 =-N/(2a) integral w(z) partial_z[z^2 partial_t psi] dz
 = N/(2a) integral w'(z) z^2 partial_t psi dz.
```

The integration-by-parts endpoints vanish for the Dirichlet field, the
compact upper cutoff and the z^2 lower factor. This need not vanish at a
fixed positive radial width. It is an operator transport term, not a new
gravitational interaction or a failure of geometric modular flow.

An independent finite-flow check can use an individual free half-space
mode psi=e_nu(z)exp(-iEt+ikx), E=sqrt(k^2+nu^2), and the exact flow from
t=0. With r2=x^2+z^2,

```
D_s=(a^2+r2)+(a^2-r2) cosh(s),
t_s=a(a^2-r2)sinh(s)/D_s,
x_s=2a^2 x/D_s,              z_s=2a^2 z/D_s,
O_w(s)=-N integral w'(z) sqrt(z_s/z) psi(t_s,z_s,x_s) dz.
```

First challenge the vector, finite flow, active/passive convention and
operator factors. Then compare a small central flow derivative with the
full infinitesimal expression and the deliberately naive boundary formula.
The check should retain the original w and the actual interval radius,
and should not be confused with a source-integrated modular diagram.

After that test, the heat/cap smear and reflected source must also be
transported. A fresh constant-width heat kernel in Rindler coordinates
would be a different regulator. The metric-dependent geodesic normal
operator's variations, gravity constraints and contour/contact completion
remain separate. The eventual comparison must use the same transported
preparation in both legs and retain the full source measure, modular weight,
and volume/surface ledger.
