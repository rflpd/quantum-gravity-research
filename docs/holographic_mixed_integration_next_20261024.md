# Next interacting integration: source bounds and resource gate

2026-10-24. The six-configuration complex adapter has passed. A full
finite-T coefficient has NOT been integrated. The independent contour
review proves formal tree integrability, but its constants are not yet
an evaluated numerical error budget. The positive-real Mellin budget
does not apply unchanged. No new dense production is warranted.

## A sharper domain estimate to challenge

The following parent derivation was made AFTER the six-configuration
protocol and does not alter that frozen pilot or the review's bounds.
It has not received separate model review or an independent symbolic
implementation. It is a prospective improvement for the next budget.

For interval half-angle alpha, let R=tan(alpha/2), r=exp(-T). The actual
source lies in |zeta|<=r. Its Möbius coordinate can be written

```
eta=[(R+i)zeta+(R-i)]/[(R-i)zeta+(R+i)].
```

This disk maps to a disk with center and radius

```
C_eta=-cos(alpha)-i sin(alpha)coth(T),
rho_eta=sin(alpha)csch(T),
|C_eta|^2-rho_eta^2=1.
```

For a direct algebraic proof set a=R+i, b=R-i, k=|a|^2(1-r^2).
Solving zeta=(b-a eta)/(b eta-a) and completing the square gives

```
|eta-C_eta|^2-rho_eta^2
 = |a^2-b^2|^2 (|zeta|^2-r^2)/(k |b zeta+a|^2).
```

The denominator is positive for r<1. Thus the entire source support is
inside the displayed disk. Since its center-distance squared minus
radius squared is one, its extremal moduli are exp(+-asinh(rho_eta)).
Set gamma=atan2(sin(alpha)coth(T),cos(alpha)), beta=atan(rho_eta).
Tangents from the origin give

```
|u|<=asinh(rho_eta),
pi-gamma-beta <= theta <= pi-gamma+beta,
delta_exact=pi/2-gamma-beta,
epsilon_exact=gamma-beta.
```

For0<alpha<pi/2 the lower half-plane condition is automatic. The entire
disk is strictly to the left of the imaginary axis precisely when
sinh(T)>tan(alpha); then delta_exact>0. For alpha=pi/4,T=1, ordinary
floating evaluation of these formulas gives approximately

```
delta_exact=.1092189628,
epsilon_exact=.3782549535,
u_star_exact=.5702735032,
4delta_exact+2epsilon_exact=1.1933857581.
```

These are displayed constants, not outward-certified intervals. The
review's conservative phase margin was about .263. Replacing its support
bounds by these tighter bounds in the SAME sectorwise Gamma argument
would improve the guaranteed frequency decay. This needs independent
checking before it controls a production budget. No new F1 values were
chosen or fitted to derive the circle.

## Actual next tasks

1. Independently challenge the disk identity and transferred phase bound.
   Derive explicit complex-phase Gamma moment, frequency-tail and mesh
   estimates, retaining the asymmetric transformed channels and shifted
   contours. Evaluate them before choosing an integration grid. Tight
   sample-point agreement is not a full-support certificate.
2. Obtain an evaluated modular-tail constant from the reviewed large-s
   denominator expansion. Keep the four measures and the intrapair
   prefactors; retain Zbar from the exact fixed-D boundary module.
3. Choose a bounded source integration or compression with its own error
   criterion. Possible routes include a global-descendant expansion or
   validated low-rank integration. No such compression is established by
   these notes; do not label a stochastic estimate deterministic or reuse
   the free Wick reduction. Fix its budget and failure condition first.
4. Only then evaluate the finite-T formal tree Q1, compare independent
   source/modular refinements and the primary limit, and record any
   numerical obstruction. Do not adjust a missing bulk contribution to
   match it. This coefficient is still a boundary benchmark.

The physical finite-G derivative needs a dominated difference quotient
of the normalized interacting modular correlator; bounding its isolated
tree coefficient alone does not supply that. The original independent
bulk reconstruction additionally requires its common gravitational
algebra/operator, state/reference correction, complete ledger and actual
published pure-source volume AND surface contribution. These tasks remain
part of the full active goal and are not replaced by a source integral.
