# Classical bulk action and restored constraints

Source: retained Nomura/Yoshida/Soda2004.07560v2 PDF, pages3-4,7,21-23.
Equations2.8-2.10,2.21-2.22,3.25-3.30 and AppendixB were reread.
Version metadata: https://arxiv.org/abs/2004.07560v2, checked2026-09-20.
No new source was retained. The following is a Maxwell specialization and
derived bulk-action reconstruction, not a novel extension of that paper.

## Conventions and gauge invariants

Let j=ell*(ell+1)=6, kappa^2=8*pi*G, gauge coupling=1, r_plus=1,
f=1-(1+eta)/r+eta/r^2. The background Einstein equation imposes
eta=kappa^2*chi^2/2. The covariant residual and contravariant current are

```
E_ab = R_ab-g_ab*R/2-kappa^2*(F_ac*F_b^c-g_ab*F^2/4),
J^b = nabla_a F^(ab).
```

Use the preceding mode-projection normalization for Y20. Define S=sin(theta)Y'
and T=-sin(theta)*(Y''-cot(theta)Y'). Restored fields are
delta g_tphi=h0*S, delta g_rphi=h1*S, delta g_theta,phi=G*T,
delta A_t=-p0*Y, delta A_r=-p1*Y, delta A_theta=s*Y'.

The source transformations give

```
delta(h0,h1,G)=(-xi_t,-xi_r+2*xi/r,xi),
delta(p0,p1,s)=(-Theta_t,-Theta_r,Theta+chi*xi/r^2),
k0=h0+G_t, k1=h1+G_r-2*G/r,
u0=p0+(s-chi*G/r^2)_t, u1=p1+(s-chi*G/r^2)_r.
```

All four k,u combinations are invariant. Other useful invariants are
w=h0_r-h1_t-2*h0/r=k0_r-k1_t-2*k0/r,
q=p0_r-p1_t=u0_r-u1_t,
v0=p0+s_t+chi*h0/r^2=u0+chi*k0/r^2,
v1=p1+s_r+chi*h1/r^2=u1+chi*k1/r^2.

## Reconstructed Lorentzian bulk action

With a=j/(4*kappa^2), the compact first-derivative quadratic density is

```
L2 = a*w^2 + a*(j-2)/r^2*(k0^2/f-f*k1^2)
   + r^2*q^2/2 + j*(v0^2/f-f*v1^2)/2.
```

This is an action for all six unreduced functions, with two gauge freedoms.
Gauge invariance is pointwise in this representative. The metric-only
quadratic terms from Maxwell alone are not this whole metric contribution;
gravity and the on-shell background relation matter.

To see the normalization, in G=s=0 variation with respect to h0 gives
-j/(2*kappa^2*f) times source Eq3.25 brought to its left hand side. The
cross term is j*chi*p0*h0/(r^2*f), fixing the relative gravitational and
Maxwell factor a. Variation with respect to h1 gives
-j*f/(2*kappa^2) times Eq3.26. The identity
f''+(j-2*f)/r^2=(j-2)/r^2+4*eta/r^4 reduces the remaining mass terms.
Using eta=kappa^2*chi^2/2 is essential.

## Source equations and tensor projection

In the gauge-fixed expressions below h,p may be replaced by invariant k,u
for the restored gauge. q=p0_r-p1_t. Replacing i*omega by -partial_t in
the source equations gives

```
A = f*(h0_rr-h1_tr-2*h1_t/r)-(f''+j/r^2)*h0-2*kappa^2*chi*p0/r^2,
B = (-h0_tr+2*h0_t/r+h1_tt)/f
    +(f''+(j-2*f)/r^2)*h1+2*kappa^2*chi*p1/r^2,
C = (f*h1)_r-h0_t/f,
D = q_r+2*q/r-j*p0/(r^2*f)-j*chi*h0/(r^4*f),
E = -q_t+j*f*p1/r^2+j*chi*f*h1/r^4,
H = (f*(p1+chi*h1/r^2))_r/f-(p0+chi*h0/r^2)_t/f^2.
```

The corresponding nonzero linearized four-dimensional components are

```
delta E_tphi=-S*A/2, delta E_rphi=S*B/2,
delta E_theta,phi=-T*C/2,
delta J^t=Y*D, delta J^r=Y*E, delta J^theta=f*Y'*H/r^2.
```

Other components vanish in this sector. The six Euler derivatives are

```
EL_h0=-j*A/(2*kappa^2*f), EL_h1=-j*f*B/(2*kappa^2),
EL_p0=-r^2*D, EL_p1=-r^2*E,
EL_G=j*(j-2)*C/(2*kappa^2*r^2), EL_s=j*f*H.
```

These projections follow from delta S/dg_ab=-sqrt(-g)*E^(ab)/(2*kappa^2)
and delta S/dA_a=sqrt(-g)*J^a, including both symmetric off-diagonal metric
components. Angular integrals are integral(Y^2)dOmega=1,
integral(Y'^2)dOmega=j and integral(T^2/sin(theta))dtheta*dphi=j*(j-2).

## Off-shell Noether identities of the quadratic bulk action

For arbitrary six profile functions on the stationary background,

```
EL_s + partial_t EL_p0 + partial_r EL_p1 = 0,
EL_G + partial_t EL_h0 + partial_r EL_h1 + 2*EL_h1/r
     + chi*EL_s/r^2 = 0.
```

Thus the restored angular equations are not to be discarded as independent
physics when choosing G=s=0; these identities specify their relation to the
remaining Euler equations. Pure gauge gives zero linearized E,J only on a
background satisfying the FULL classical Einstein-Maxwell equations. At a
wrong coupling the residual transforms as the Lie derivative of a nonzero
background tensor, and need not vanish. This is the intentional tadpole
negative control, not a breakdown of covariance.

## Boundary qualification

The code checks bulk Euler equations and gauge identities. Reconstructing
the action from them leaves a total-derivative ambiguity. No claim about
the Einstein-Hilbert boundary term, canonical scattering flux or equality
of raw action densities follows without the next boundary calculation.
Nor does this justify substituting leading-order constraints into a loop
action without a variational/order-reduction argument. The curvature
correction and induced background perturbation remain uncomputed here.
