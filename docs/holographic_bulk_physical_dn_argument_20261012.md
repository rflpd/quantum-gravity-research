# Physical graph variation of the scalar boundary operator

Keep the bulk metric exactly AdS, ds^2=z^-2(dz^2+dx^2+dy^2), and change
its boundary to Z(x)=zeta+epsilon*h(x). For a smooth bounded graph with
Z>0 this is an actual domain in the same Einstein geometry, not an
arbitrary curved product-metric extension. Let q=sqrt(1+|grad Z|^2).
The outward flat normal is (grad Z,-1)/q, and n_AdS=Z*n_flat.

## Action, field and measure

For the minimal scalar m^2=-3/4 and phi=sqrt(z)*psi,

```
Sren = 1/2 integral_{z>=Z} |grad psi|^2 dX
       +1/4 integral (q-1)*psi_b^2/Z dx
pi_ren = Z^(3/2)*partial_nflat psi
         +sqrt(Z)/2*(1-1/q)*psi_b.
```

The second action term follows from combining the radial total derivative
with +1/4 integral sqrt(gamma)*phi^2. It begins at epsilon^2. On homogeneous
Dirichlet fluctuations, the extra momentum term vanishes identically.
No curvature coupling has replaced the original minimal scalar.

Fix O_zeta=-sqrt(2*pi)*zeta^(-3/2)*pi_ren with the REFERENCE zeta held
constant. Defining it instead with local Z would define a different
transported operator. The induced reference geometry is

```
g0=zeta^2*gamma=(zeta/Z)^2*(I+grad Z grad Z)
delta g0=-2*h/zeta*I.
```

Thus h=-zeta*omega generates any first-order scalar Weyl profile omega.
This changes the cutoff surface and the geometry dictionary; it is not a
claim that a fixed-wall observable is invariant under an arbitrary gauge
transformation.

## DN kernel and physical weighting

Let G_Z be the upper-domain outward Euclidean Dirichlet-to-Neumann map,
whose kernel uses surface measure q dx. The Dirichlet Green functions are
related by K_phi(X,X')=sqrt(z*z')K_psi(X,X'). Dirichlet endpoint values
eliminate terms where the two normal derivatives hit these prefactors.
The normal covariance finite part therefore transports as

```
a=sqrt(Z/zeta)
C_O(x,y)=-2*pi*a(x)^3*a(y)^3*G_Z(x,y)
U0=(det g0)^(1/4)=(zeta/Z)*sqrt(q)
G_Z,half=sqrt(q)*G_Z/sqrt(q)
Cbar_O,fp=-2*pi*a*G_Z,half*a.
```

The two covariance endpoints receive U0, not operator conjugation. This
accounts for both scalar normalization and surface measure. It fixes the
DN finite part, not an unrestricted coincident normal covariance. Radial
smearing/contact transport can supply local terms and remains explicit in
the full variation ledger. The action does not require an additional
first-order scalar-counterterm contribution in this particular graph family.

## Derivation at first order

For a prescribed graph boundary value f and s=z-zeta, write u=u0+epsilon*u1.
Then u0=exp(-sD)f, D=|partial|, and u1(0)=h*D*f. Differentiating the
outward normal derivative on the graph gives

```
deltaG*f=-partial_s u1-h*partial_s^2 u0+grad h.grad f
         =D*h*D*f+div(h*grad f).
```

Since delta q=0, its half-density transport adds no linear term. The
physical operator D_eff=a*G_Z,half*a has derivative

```
deltaD_eff=D*h*D+div(h*grad)+{h,D}/(2*zeta)
          =-zeta*[D*omega*D+div(omega*grad)]-.5*{omega,D}.
```

The local differential term div(h*grad) is compulsory in this identity;
do not discard it as an adjustable contact. The corresponding Fourier
matrix coefficient is

```
[-zeta*(|k|*|l|-k.l)-(|k|+|l|)/2]*omega_hat(k-l).
```

For constant omega the shape term cancels exactly, leaving -omega*D, in
agreement with the previous uniform calculation. For fixed smooth modes,
zeta->0 leaves -.5*{omega,D}, the conformal order-one half-density response.
The intrinsic product-metric square root instead gives

```
delta(sqrt(-Delta))_kl=-(|k|^2+|l|^2)/(|k|+|l|)*omega_hat(k-l).
```

Their limiting difference is (|k|-|l|)^2/[2*(|k|+|l|)] times omega_hat.
It is generally nonlocal, so it cannot be corrected by a finite local
contact counterterm. This distinguishes bulk extensions, not new physics.

The unweighted DN shape formula is established mathematics. For comparison
see [Alazard, Burq and Zuily, Proposition2.11](https://talazard.perso.math.cnrs.fr/ABZ1.pdf).
Their lower-domain orientation must be reflected to ours; at a flat graph
the unit-normal and density conventions agree at first order. Our scalar
normalization, AdS weights and signs were derived above and independently
reviewed. No novelty claim for the underlying shape derivative.

## Zero mode and next quantum trace

For the periodic control, G_Z annihilates constants. The weighted operator
therefore has exact null vector a^(-1)*sqrt(q), with first variation
omega/2. Accordingly (deltaD_eff)_k0=-|k|*omega_k/2. Removing the coordinate
constant mode by hand changes the problem. Bounded harmonic zero-mode
extension here is an infrared algebra convention, not a construction of
the noncompact physical quantum vacuum.

For the actual source the next required finite-part quantum trace is

```
delta partial_lambda logZ_fp
 =sqrt(2)*pi*[Tr(deltaS*D)+Tr(S*deltaD_eff)]+delta r/sqrt(2).
```

At fixed scalar J and cap chi, deltaS includes both heat legs. Its generator
uses the induced g0, not the extrinsic DN: for delta g0=2*omega*I,
delta Lbar=-{omega,Delta}. Use the noncommuting Duhamel derivative.
The DN contribution per source profile f_b can also be written

```
<f_b,deltaD_eff f_b>
 =-integral omega*f_b*D*f_b
  -zeta*integral omega*[(D*f_b)^2-|grad f_b|^2].
```

This expression allows an independent real-space check. Sum quadratic
responses with the actual source weights, not coherent source legs.
The normal contact subtraction and its shape transport, local geometric
UV terms and reference normalization must be carried alongside this trace.
The uniform identity counterterm alone has not been proved sufficient for
a nonuniform moving surface. No entropy or full stress tensor follows yet.
