# Occupied-bank preparation functional: radial covariance reduction

2026-10-25. Parent analytic reduction, awaiting independent challenge.
This specifies the next missing B term after the initial-face diagnostic.
It is not another numerical campaign or a completed modular residual.

Use the unchanged original radial weight w, tau=-w', N=sqrt(2pi), and
Euclidean boundary Fourier variable p=(k,omega), P=|p|. For the flat
Dirichlet scalar at the background,

```
g_P(r,s)=[exp(-P|r-s|)-exp(-P(r+s))]/(2P),
g_0(r,s)=min(r,s),
psi_b(r,p)=N integral_0^R ds g_P(r,s) tau(s) fhat_b(p).
```

The Dirichlet condition justifies replacing the radially smeared normal
derivative by tau without a boundary operator. Define two scalar symbols

```
C(P)=N^2 integral dr ds tau(r) g_P(r,s) tau(s),
D(P)=N^2 integral dr ds r^2 tau(r) g_P(r,s) tau(s).
```

C is the already fixed smeared-operator covariance, equivalently
`2pi integral_0^infinity dnu nu^2 wc(nu)^2/(P^2+nu^2)`.
D is a distinct radial cross moment; it must not be replaced by a fitted
multiple of C. Both keep the original finite collar.

The three boundary radial moments in the half-cap Ward identity reduce to

```
V_b(0,p)=-C(P) fhat_b(p)/N,
W_b(0,p)=-D(P) fhat_b(p)/N,
U_b(0,p)=-[C(P)+(P/2) C'(P)] fhat_b(p)/N.                 (1)
```

The first two follow directly from w'=-tau. For the last, symmetry in
r,s replaces r partial_r g by half of their summed dilation. The exact
kernel scaling identity is

```
(r partial_r+s partial_s)g_P=g_P+P partial_P g_P.
```

Adding the explicit psi/2 in U gives C+(P/2)C'. No radial rescaling of
w, change of operator, or variation of the reference is being made.

Let C, D and C_U=C+(P/2)C' also denote their Fourier multiplier
operators on the boundary plane. With the original boundary mode data
rho,epsilon, the parent's B=-C_review convention gives

```
B_beta,b=sqrt(2) integral_(beta*y>0) dxdy f_b
 [rho C_U f_b -(1/2) grad rho . grad(D f_b)
                                  +epsilon . grad(C f_b)]. (2)
```

This is the same preparation functional already in Kfull, not a new
metric vertex. On the bank containing the entire original cap support,
the integration in (2) can be extended to the whole plane. For a ket
this is beta=-1; for its reflected bra it is beta=+1. On the opposite
bank B=0 exactly and the following full-plane formula is not substituted.

For q=eta E, A_E=sqrt(kappa)/(E sqrt(2E)), insert

```
rho=-A_E E exp(-beta E y+iqx),
epsilon=A_E exp(-beta E y+iqx) (i eta,beta).
```

Equation (2) becomes the two-dimensional Fourier integral

```
B_beta,b=sqrt(2) A_E integral dk domega/(2pi)^2
 fhat_b(-k-q,-omega-i beta E) fhat_b(k,omega) H_beta,eta,

H_beta,eta=
 -E [C(P)+(P/2)C'(P)]
 +(E/2)(-q k-i beta E omega) D(P)
 +(-eta k+i beta omega) C(P).                             (3)
```

The convention is fhat(p)=integral dX exp(-ip.X) f(X).
The shifted transform denotes the convergent real-y integral with the
extra decaying bank exponential. It never evaluates the cap mask at a
complex argument. Equivalently, with s=-beta E,

```
exp(s y) H_ell(y-by)
 =exp(s by+s^2 ell^2/2) H_ell(y-by-s ell^2).
```

The cap remains on the real y line with its original endpoints. Spatial
translation contributes the same exact phase exp(i q bx) as in J.
These formulas give a potential efficient route to the occupied-bank
coefficient V=J+B using the actual regulated source. The numerical
implementation, independent challenge, endpoint/error qualification and
common-contour assignment remain outstanding. No B value is claimed.

## Absolute convergence of the boundary integral (parent argument)

For fixed E>0 the original f and the weighted source
`exp(-beta E y+iqx) f` on its occupied bank are Schwartz functions of
the two real boundary coordinates. The original smooth cap is unchanged.
Their Fourier transforms therefore decrease faster than any fixed power
on the real (k,omega) plane, including the shifted transform in (3).

The positive spectral representation of C implies

```
0 <= C_U(P)=2pi integral_0^infinity dnu
              nu^4 wc(nu)^2/(P^2+nu^2)^2 <= C(P) <= C(0).
```

The positive Dirichlet kernel and 0<=r<=R also give
`0<=D(P)<=R^2 C(P)`. All these zero-momentum limits are finite for the
original radial profile. Consequently the exact symbol in (3) obeys

```
|H_beta,eta| <= C(0) [E+(1+E^2 R^2/2)(|k|+|omega|)].
```

This polynomial bound and the two Schwartz transforms establish absolute
convergence of (3) at each fixed nonzero E, without a momentum cutoff.
They do not provide a quantified finite-cutoff or numerical-error bound,
a uniform E->0 limit, or the full modular-generator domain. This section
was added during the independent challenge; its acceptance must be
recorded separately from the already reviewed initial-face calculation.
