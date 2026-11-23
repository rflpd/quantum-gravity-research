# Next candidate: combine replica geometry and period by source transport

2026-10-28. UNREVIEWED continuation candidate, not an accepted extension
of the endpoint theorem. It addresses a different derivative: the full
smooth reference SCALAR kernel on the RS5 transported global domain.
The physical metric/cut kernel and original source variation remain open.

RS5 maps the smooth replica background by
F_n(rho,theta,u)=(n rho,theta/n,u/n), rho=coth(v). Its generator in the
reference optical chart is

```text
V=-sinh(v)cosh(v) partial_v-theta partial_theta-u partial_u.
```

The physical scalar and optical scalar obey phi=N^(-1/2)U, N=csch(v).
For dmu3=dtheta cosh(v)dvdu, direct differentiation gives

```text
div_mu3 V=-3 cosh(v)^2,       V(log N)=cosh(v)^2.
```

Write the original scalar row as O=int s phi dmu3=int Q U dmu3,
Q=N^(-1/2)s. If this PHYSICAL coordinate density s is temporarily
held fixed, the pulled-back scalar kernel G_n=F_n^*G_1 induces the
optical endpoint differential operator

```text
L_V U=V(U)-(1/2)cosh(v)^2 U.
```

Its formal adjoint on the source, with boundary flux retained until
justified, is

```text
A Q=-V(Q)+(5/2)cosh(v)^2 Q.                         (ST1)
```

Thus the candidate fixed-s contribution to the covariance derivative
is B(AQ,Q)+B(Q,AQ), with B the ORIGINAL n=1 scalar covariance form.
For the actual metric-dependent source s_n an additional term
dot Q_source=N^(-1/2)dot s must be included on both endpoints, including
its geodesic rows, densities, source-center measure and fixed C0.
ST1 alone does not mean the actual source is independent of geometry.

The source regularity is promising. In the original Euclidean chart
let F=tau(z)f_c(x,y), P=(a^2-x^2-y^2-z^2)^2+4a^2 y^2 and
Q=sqrt(2pi)(2a)^(-5/2)P^(5/4)F. The angular Killing field is

```text
K=(xy/a)partial_x+(a^2+y^2-x^2-z^2)/(2a)partial_y
                                      +(zy/a)partial_z,
K(P)=2yP/a.
```

The exact analogue of CS1 for the angular derivative is therefore

```text
int dtheta dmu_opt |partial_theta Q|^2
 =pi/(2a^2) int dxdydz P |K(F)+(5y/(2a))F|^2.        (ST2)
```

Polynomial Gaussian moments and the original C2 weight make this finite.
Together with CS2's spatial gradient estimate, Q belongs to H1 on
its finite optical/angle support, without an imposed zero trace at v=0.
The coefficients of A are bounded on that support, so AQ is L2.

The original covariance form is bounded on this angular L2 class:
its high-frequency multiplier is uniformly bounded for every angular
separation, including coincidence; its low-frequency p^-2 factor is
controlled on the closed spatial rectangle by the existing O(p^2)
spectral kernel. Angular Cauchy--Schwarz gives a finite form bound.
This suggests proving strong L2 differentiability of the exactly
transported source, then differentiating the bounded covariance form.
Only a first derivative is requested; the original C2 radial weight
does not automatically give a quadratic remainder for transported Q.

Required challenge before acceptance: derive the exact finite-n source
pushforward, including its optical field factor and measure; prove its
strong L2 derivative is ST1; check both banks and source joins; and
justify the v=0/outer/cut fluxes in the original regulated order.
Here V^v=O(v), source angles have a gap, and Dirichlet optical test
fields vanish at v=0, but those observations must be composed with the
actual source/domain limits. The seam jump of V still matters in the
FULL replica problem even if the source-paired scalar variation admits
this local integration by parts.

Do not add the fixed-background period term S2 to this transported
smooth-kernel derivative: the latter already varies period and geometry
together. Compare the two decompositions only with every operator,
source and domain term matched. This may be a more direct next step
toward the actual replica calculation than evaluating isolated bulk
thermal derivatives before the geometry has been assigned.
