# Nonzero induced-curvature DN variation

Extend the fixed-wall trace family to a(s)=exp(-beta s), a(0)=1:
ds^2=z^-2[dz^2+exp(2epsilon a(s)cos(x))(dx^2+dy^2)]. Keep minimal
m^2=-3/4, wall fixed, phi=sqrt(z)psi and the same scalar counterterm.
On a y-Fourier mode qy, the exact PDE is
psi_zz=-2sigma_z psi_z-exp(-2sigma)(psi_xx-qy^2 psi)-sigma_z psi/z.
Boundary half-density data f impose psi0=exp(-sigma0)f; returned DN is
-exp(sigma0)psi_z0. Compare its centered finite-amplitude derivative to

```
deltaD_kl=omega_(k-l)*[2rt/(r+t+beta)
 +beta exp((r+t+beta)wall) E1((r+t+beta)wall)-(r+t)].
```

The last term is mandatory endpoint normalization. Omitting it must
change the tested action by normalized magnitude >.1. The beta=0 limit
must algebraically reproduce -(r^2+t^2)/(r+t), not the primary conformal
kernel. This is an off-shell extension, not a pure-AdS graph family.

Use wall=.08,beta2,qy=.7, f=.2+cos(x)+.3cos(2x). Solve by periodic
spectral x discretization N9 and13, radial BVP with distant decaying
Robin boundary at length18, tolerance1e-9. Centered steps .001,.0005;
project comparisons to |kx|<=3. Require normalized derivative error<5e-6,
grid9/13 difference<5e-6. Double length to24 at N9 finest step, require
change<5e-6. Every BVP must succeed. Check Born kernel independently by
radial quadrature for three unequal momenta, error<1e-10.

This isolates a previously missing DN direction. No full heat trace,
reference variation, gravitational endpoint or finite-conversion claim.
Save solver node counts, reports, input hashes and full replay. Preserve
failures without threshold changes. Independent analytic challenge required.
