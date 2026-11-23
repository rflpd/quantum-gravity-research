# Original prepared-source overlap with the free boundary modes

2026-10-25. Parent derivation for independent challenge. This uses the
same fixed scalar, normal operator and preparation. It does not replace
the selected modular contour by a Poincare-time contour.

## Euclidean banks and the normalized vector

Use g=z^-2(dz^2+dx^2+dy^2), kappa=8piG, E>0, eta=+/-1. The bank label
beta=+/-1 denotes the half-space beta*y>0. Put

```
A_E=sqrt(kappa)/(E sqrt(2E)),
F_beta,eta(y,x)=exp(-beta E y+i eta E x),
chi_E(z)=exp(-Ez)(1+Ez+(Ez)^2/2),

xi^z=-A_E E z chi_E F,
xi^x= i eta A_E (1+(Ez)^2/2) chi_E F,
xi^y= beta A_E (1-(Ez)^2/2) chi_E F.                       (1)
```

The full mode is h=Lie_xi g. The conformal-boundary data are
sigma=-A_E E F, epsilon_x=i eta A_E F, epsilon_y=beta A_E F.
They obey div epsilon=2sigma and the flat conformal Killing equation.
The vector and tensor Wick maps are y=it, xi_E^y=i xi_L^t,
h_E,yi=-i h_L,ti and h_E,yy=-h_L,tt. The two banks are related by
Euclidean time reflection including the vector/tensor index signs;
their Fourier labels must also be matched when forming a Wightman kernel.
Equation (1) includes the mode normalization previously fixed by the
canonical EH current. It is not multiplied by another half vertex.

## Half-space Ward decomposition for the actual full source

For one original source label b use

```
Kfull_b=-T_bb=Kbulk_b-Pprep_bb,
Kbulk_b=sqrt(2) S(L_b,L_b),  div Kfull_b=0.
```

At fixed positive radial, heat and cap regulators, define the bank vertex

```
V_beta,b=(1/2) integral_(beta*y>0) dvol Kfull_b:h_beta.
```

First keep all finite faces. The full Lie derivative and conservation
give the oriented surface integral. After justified spatial/radial/time
exhaustion it is

```
V_beta,b=J_beta,b+B_beta,b,

J_beta,b=-beta integral_0^infinity dz integral_R dx
                      z^-1 Kfull_b,ya(z,x,0) xi^a(z,x,0),  (2)

B_beta,b=-integral_(beta*y>0) dx dy
                 [k0_b sigma+u_b,i epsilon_i],
k0_b=lim_z0 Kfull_b,zz,  u_b,i=lim_z0 Kfull_b,zi/z.         (3)
```

The half-space's outward normal at y=0 is -beta*z*partial_y. The lower
radial normal is -z*partial_z. These fix the two signs. The canonical
1/2 in V cancels the two terms of Lie_xi g; it is not an extra identical-
scalar contraction. At y=0 the gapped preparation vertex vanishes, so
the time-face stress in (2) is Kbulk, while the boundary limits in (3)
come from the negative preparation tensor. Keeping only Kbulk in the
volume would invalidate the conservation step.

For the original ket b, f_b=chi_- H_ell has y<=-GAP/2. Therefore B_+,b=0.
B_-,b need not vanish. Reflection exchanges the banks for the bra. The
bulk stress and J do not vanish merely because the preparation has a gap.

The source-specific boundary functional can be written with the old
radial moments U,V,W (acting on f_b) as

```
B_beta,b=-sqrt(2) N integral_(beta*y>0) dx dy f_b
   [sigma U f_b -(1/2) grad sigma . grad(W f_b)
                         +epsilon . grad(V f_b)],
N=sqrt(2pi).                                               (4)
```

Here the boundary integration by parts has no y=0 source face because
of the gap; finite auxiliary cutoffs keep their own faces. Formula (4)
does not vary the fixed reference a second time. It is the same source
variation already incorporated in Kfull.

Equations (2)-(4) require exhaustion for the normalized mode or an
appropriate wave packet. The exponential bank factor decays at its
remote time end and chi_E at large z. The initial face is integrable
near z=0 because Kbulk=O(z), xi_tangent=O(1), xi_z=O(z).
The mode's boundary vector need not be a point operator; E is fixed
away from zero in these identities. A later mode integral needs its own
infrared/domain argument.

## Explicit initial face for an original prepared scalar

At y=0 let K_ya=sqrt(2) S_ya(L_b,L_b). Then (2) becomes

```
J_beta,eta,b=A_E integral dx exp(i eta E x) integral dz chi_E(z)
 [ beta E K_yz
  -i beta eta (1+(Ez)^2/2) K_yx/z
  -(1-(Ez)^2/2) K_yy/z ].                                 (5)
```

This is a specified source-dependent contribution with an independently
fixed coefficient. It is not the selected entropy remainder. The two
Poincare banks and their common face are not the original modular
regular/excess regions; mapping (5) into those regions still requires the
transported source and all gauge/window faces.

For actual ket center b=(bx,by), define the plane Fourier leg without
its translation phase:

```
L_b(z,x,0)=integral dp/(2pi) exp(ip(x-bx)) F_p(z),
E_pnu=sqrt(p^2+nu^2),
F_p=sqrt(z) exp(-ell^2 p^2/2)
       integral_0^infinity dnu [nu wc(nu)/E_pnu]
                                   A_by(E_pnu) sin(nu z),
Y_p=partial_y F_p=-sqrt(z) exp(-ell^2 p^2/2)
       integral_0^infinity dnu nu wc(nu) A_by(E_pnu) sin(nu z),
Z_p=partial_z F_p.                                        (6)
```

The definitions of wc and the original capped Laplace factor A_by are
those of the accepted scalar spectral construction; no mask is evaluated
at imaginary time. In (6), N sqrt(2/pi)/2=1 fixes the coefficient.

For q=eta E, set p'=-q-p. The Fourier stress coefficients at -q are

```
I_yz=sqrt(2) integral dp/(2pi) Y_p Z_p',
I_yx=i sqrt(2) integral dp/(2pi) p' Y_p F_p',
I_yy=(sqrt(2)/2) integral dp/(2pi)
      [Y_p Y_p'-Z_p Z_p'+p p' F_p F_p'+(3/4)F_p F_p'/z^2]. (7)
```

Products can be symmetrized under p<->p' before quadrature. Substitution
of (7) in (5) leaves the exact phase exp(i q bx). This analytically
integrates the whole x line; it does not put the source on a periodic
box. A reflected bra has F,Z unchanged and Y reversed. Accordingly its
J_beta equals the unreflected ket's J_-beta at the same spatial phase.

## A conservative radial-tail envelope for (5)

The positive radial measure tau=-w' satisfies integral r tau(r)dr=1.
The cap mass m_b<=1 and the spatial Gaussian has unit mass. From the
Dirichlet image kernel, Young's inequality on the x line gives, for z>R,

```
||L||_2^2 <= 3 m_b^2 z(z+R)^2/[16(z-R)^5],
||L_z||_2^2 <= 3 m_b^2(5z+R)^2/[64 z(z-R)^5],
||L_x||_2^2, ||L_y||_2^2
             <=45 m_b^2 z(z+R)^2/[32(z-R)^7].              (8)
```

These are deliberately coarse bounds, not sampled asymptotic fits.
For z>=Z>R, write r=R/Z and set m_b=1 for an upper bound:

```
C0=3(1+r)^2/[16(1-r)^5],
Cz=3(5+r)^2/[64(1-r)^5],
Ct=45(1+r)^2/[32(1-r)^7],
A1=sqrt(2 Ct Cz),
B=sqrt(2) Ct+(sqrt(2)/2)(2Ct+Cz+3C0/4),
P(s)=1+s+s^2/2.
```

The absolute omitted radial tail obeys

```
|J_(z>Z)| <= A_E exp(-EZ)/E * P(EZ)
                [E A1/Z^4+B(1+(EZ)^2/2)/Z^5].             (9)
```

To see the final bound, expand P(Ez) times the bracket: every remaining
power of z is negative, so it decreases for z>=Z. Integrate exp(-Ez)
exactly. This tail argument needs independent review before being used
as a certified part of a numerical claim. It does not cover momentum
truncation, quadrature, roundoff, or the physical contour assignment.

No bank vertex or source-integrated current has yet been numerically
evaluated in this note. The complete selected E/L residual and the full
goal remain open.
