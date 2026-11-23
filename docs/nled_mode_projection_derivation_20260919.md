# Maxwell calibration for the physical magnetic-hole mode

This is a local derivation of a known classical sector, not new physics.
The mode conventions were reread from the retained PDF
`data/raw/physics-bridge-references/nled-static-v1/nomura_yoshida_soda_2004.07560v2.pdf`,
Eqs. 3.9, 3.12, 3.20-3.24. The version metadata was checked at
https://arxiv.org/abs/2004.07560v2 on 2026-09-19. No new PDF was retained.
The source supplies the ansatz, not a claim that the unreduced Maxwell-only
answer below equals its gravitational master action, Eq. 3.40.

## Angular identities

With C=sqrt(5/(16*pi)), Y=C*(3*cos(theta)^2-1) and S=sin(theta)*Y',

```
integral dOmega Y^2 = 1,
integral dOmega (Y')^2 = 6 = ell*(ell+1),
(sin(theta)*Y')'/sin(theta) = -6*Y.
```

The original equatorial pilot is not this mode: S is zero at the equator,
but S' is not, and the sphere integral includes other angles. A zero metric
component at one point does not mean its derivatives vanish there.

## Euclidean inverse-block derivation

Write the (tau,r) background block as G=diag(f,1/f), d=r^2*sin(theta)^2,
u_a=h_a*S. Completing the square in the metric gives

```
ds^2 = gamma_ab dx^a dx^b + r^2 dtheta^2
     + d*(dphi + v_a dx^a)^2,
gamma = G-u*u^T/d, v=u/d.
```

The magnetic field is F_theta,phi=chi*sin(theta). In this coframe its
perturbed angular component is

```
F_a,theta = (p_a+chi*h_a/r^2)*Y',
F_tau,r = q*Y, q=partial_r p0-partial_tau p1.
```

At second order inverse-gamma corrections multiply already quadratic
electric terms, and therefore first contribute at order four. The magnetic
piece has the nontrivial volume factor

```
sqrt(det(gamma)) = 1 - (h0^2/f+f*h1^2)*(Y')^2/(2*r^2) + O(h^4).
```

Thus the coordinate density's quadratic coefficient, before integrating
dtheta*dphi, is

```
sin(theta) * [r^2*q^2*Y^2/2
  + (Y')^2*((p0+chi*h0/r^2)^2/f + f*(p1+chi*h1/r^2)^2)/2
  - chi^2*(Y')^2*(h0^2/f+f*h1^2)/(4*r^4)].
```

Angular integration gives Q_E in the contract. Dropping the last volume
term would double the metric-squared coefficient, an explicit regression
target. H is twice a diagonal coefficient of Q; mixed entries equal the
coefficient of x_i*x_j. The independent reference matrix has

```
H00 = 3*chi^2/(r^4*f), H11 = 3*chi^2*f/r^4,
H02 = H20 = 6*chi/(r^2*f), H13 = H31 = 6*chi*f/r^2,
H22 = 6/f, H33 = 6*f, H44 = r^2;
all other entries = 0.
```

The coordinates are (h0,h1,p0,p1,q). q is represented by p0,r=q and
p1,tau=0 in the local calibration, without eliminating either profile
from the general primitive builder. Other derivatives remain independent
in the separate coordinate-jet tests.

## Lorentzian check

Directly use real g_tt=-f and L_L=-sqrt(-g)*F^2/4. No Cholesky continuation
of the curvature evaluator is performed. Completing the same metric block
or substituting t=-i*tau gives

```
Q_L = r^2*q^2/2 + 3*(p0^2/f-f*p1^2)
    + 6*chi*(p0*h0/f-f*p1*h1)/r^2
    + 3*chi^2*(h0^2/f-f*h1^2)/(2*r^4).
```

Here p0_E=-i*p0_L, h0_E=-i*h0_L, q_E=-i*q_L and Q_L=-Q_E|continued.
The radial block of the Hessian changes sign; the temporal block and q
coefficient do not. These are action-sign conventions, not evidence for
a physical ghost or instability. Constraints and the gravitational action
are not yet reduced.

## Gauge and background qualifications

For a scalar lambda(t,r)*Y, add its exact differential to the potential.
All derivative jets of this addition are symmetric, so F, covariant F
derivatives and both action densities must be unchanged. In the gauge-fixed
ansatz A_theta=0, changing p0,p1 alone is not the full gauge transformation;
the negative control therefore restores the angular potential as well.

The coupling convention is charge-absorbed F. Maxwell canonical units carry
1/g^2; h still requires the chosen gravitational normalization. The batch
treats eta and chi independently to test algebra, not to impose a physical
on-shell RN relation. Maxwell alone is not stationary with respect to metric
variations on the chosen geometry. Its metric Hessian is not by itself a
gauge-reduced gravitational wave operator. Background/tadpole corrections,
Einstein-Hilbert terms, NLED, curvature terms and physical flux remain open.
