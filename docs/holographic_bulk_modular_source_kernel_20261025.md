# Same-source angular kernel for the finite regulated preparation

2026-10-25. Parent construction for independent challenge. This is a
fixed-background scalar transfer-kernel representation of the existing
source, not a new physical bilocal deformation or a completed interacting
gravitational reduced state. Keep the state families separate.

## Euclidean chart and the original source density

Let a be the original interval radius (the existing source dictionary
uses a=tan(pi/8)). Introduce rho>=1, u in R and0<=theta<2pi, with
A=sqrt(rho^2-1), D=rho cosh(u)+A cos(theta):

```
z=a/D,
x=a rho sinh(u)/D,
y=a A sin(theta)/D,
ds^2=(rho^2-1)dtheta^2+drho^2/(rho^2-1)+rho^2 du^2,
dvol=rho drho du dtheta.
```

The RT locus is rho=1. At theta=0 the chart intersects the interior
Poincare initial disk x^2+z^2<a^2; theta=pi intersects its complement.
Away from RT, the original modular angle is

```
theta=arg[a^2-x^2-y^2-z^2+2iay] mod2pi.
```

The normal-smear operator at the background is exactly

```
O_b=N integral dz dx dy tau(z) f_b(x,y) phi(z,x,y)/sqrt(z)
   =integral dvol s_b(X) phi(X),
s_b=N z^(5/2) tau(z) f_b(x,y), tau=-w', N=sqrt(2pi).
```

The Dirichlet lower endpoint and original compact upper support justify
this integration by parts; its covariance retains the normal contact.
Push s_b forward using the chart above. The same physical Q_b is

```
Q_b=(integral dvol1 dvol2 s_b(X1)s_b(X2) phi(X1)phi(X2)
                                       -C0_bb)/sqrt(2).
```

Both factors use the SAME label b, before the original center measure
J(b) is integrated. The kernel factorization is an expansion of Q_b,
not freedom to replace it by independent source labels or a new state.
The fixed reference is unchanged. The full radial, heat and cap factors
are carried by s_b; no fresh constant-width kernel is introduced in
the new chart.

Even if two scalar points originally have the same Poincare x,y, their
different radial positions usually give different theta. Heat smearing
adds further angle differences. The center theta(b) cannot replace
these angles at finite regulators. Conversely, encountering theta=pi
in the Euclidean chart is not, by itself, a proof that an insertion
cannot be represented by angular transfer operators.

## Two-angle transfer insertion

For a finite regulated scalar Hilbert-space realization let
H=K_R,0/(2pi) up to an identity constant and
rho_R,0=exp(-2pi H)/Z. Let Phi(Y) be the scalar on the theta=0 slice,
Y=(rho,u). For theta_> > theta_< define

```
T_R(X1,X2)=Z^-1 exp[-(2pi-theta_>)H] Phi(Y_>)
                exp[-(theta_>-theta_<)H] Phi(Y_<)
                exp[-theta_< H].
```

Use angular ordering for the two labels, not source-center ordering.
Coincident-angle limits retain the ordinary scalar distributional
prescription. Define the insertion matrix

```
A_b=(integral dvol1 dvol2 s_b(X1)s_b(X2) T_R(X1,X2)
                                      -C0_bb rho_R,0)/sqrt(2).
```

The full original ket-plus-reflected-bra source measure gives A_J=
integral db J(b) A_b. The action convention S_E+lambda integral JQ
then yields

```
delta rho_R=-(A_J-rho_R,0 Tr A_J).                         (1)
```

At the original free background Tr A_b=0 because C0_bb is precisely
that covariance. Keep the explicit centering in (1) when including
the next metric order; a fixed C0 must not be silently changed to C_g.
Do not add another ket/bra factor to a measure already containing both.

This is the fixed-background scalar transfer representation. Its use
inside the gravitational calculation still requires the declared source
metric variation, constraints, edge/charge terms, common regulators and
the complete entropy ledger. It does not identify a scalar reduced
density matrix with the full boundary density matrix at order G.

## Modular derivative without replacing two angles by one

For faithful finite rho, define the Frechet derivative

```
L_rho[X]=integral_0^infinity dv (rho+v)^-1 X (rho+v)^-1.
delta K=-L_rho[delta rho],
S''(rho+lambda delta rho || rho)|0=Tr delta rho L_rho[delta rho].
```

Set a_J=rho^-1/2(A_J-rho Tr A_J)rho^-1/2. An equivalent finite-matrix
identity is

```
delta K=integral_R ds [4 cosh^2(s/2)]^-1
             exp(i s H) a_J exp(-i s H).                 (2)
```

In the rho eigenbasis the Fourier integral multiplies (a_J)_ij by
(log p_i-log p_j)/[2 sinh((log p_i-log p_j)/2)], with limit1 at equality.
This checks the sign of (2) against the action-source minus sign in (1).
The paper's S^(2) is the second derivative; its lambda^2 coefficient
would be half of the displayed quadratic form.

For each two-angle term, conjugation by rho^-1/2 replaces T_R by the
ordered product Phi(theta_>-pi,Y_>) Phi(theta_<-pi,Y_<).
The real modular flow in (2) moves BOTH factors together, retaining
their relative imaginary-time separation. Only in an independently
justified local coincident-source limit can one replace this with the
paper's single-angle double-trace insertion and its simple sinh kernel.

Equations (1)-(2) specify a same-source route to the modular variation;
their continuum operator domains, original mean graviton contraction,
metric/source variations and angular contact assignment remain to be
established. In particular, the sampled complete Poincare-bank overlaps
do not by themselves evaluate this two-angle kernel. No selected E/L
residual, missing matter term or full entropy coefficient is claimed.
