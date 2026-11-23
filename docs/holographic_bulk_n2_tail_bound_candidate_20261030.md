# Explicit distant-label bound for the actual n=2 coefficient

2026-10-30. Candidate for independent challenge. Exact decimal continuum
regulators epsilon=1/25, R=2/5, ell=4/25 and the original normalized radial
weight. This bounds only a removed integration TAIL, not a changed source.
The compact resolved and near-diagonal contributions remain unbounded here.

## TB1. Actual center mass and same-center Gaussian envelope

Let u=e^(-2s-1), j(s)=exp(-s-1/s-1/(2-s)), 0<s<2. The original bra
center measure has mass

 M=integral_0^2 8 e^(-3s-3/2)(1+4u+u^2)/(1-u)^5 j(s) ds.

Indeed its angular measure is dphi/(2pi) and omega=2e^(-s-1/2)/
|1+e^(-s-1/2+i phi)|^2. The angular denominator-cube average is
(1+4u+u^2)/(1-u)^5, obtained by differentiating the denominator-power-one
integral twice with respect to its constant term. No second reflected
bank factor belongs in this bra mass.

Completing the square in the TWO heat kernels, retaining their same
center, gives with X0 the fixed witness

 H_J(X0,X') <= cap_+(y0) M/(2pi ell^2)^2
                         exp(-|X'-X0|^2/(4ell^2)).

Here cap_+(y')<=1, but no cap is removed in the actual integral. Because
|X0|=a=sqrt(2)-1, the integral of this envelope over |X'|>=L is at most

 cap_+(y0) M/(pi ell^2) exp(-(L-a)^2/(4ell^2)).

## TB2. Radial bounds and the exact normalization

The normalized weight is w=e^(-r/epsilon)c(2r/R-1)/(epsilon Z), where
c=1 below R/2 and c(t)=(1-t)^3(1+3t+6t^2) on the transition. Elementary
polynomial/exponential integration at R/(2epsilon)=5 gives exactly

 Z=1-(84/625)e^-5+(804/625)e^-10.

For tau=-w'>=0, c<=1 and -dc/dr<=15/(4R) on the upper transition,

 T=integral_0^R tau(r)/sqrt(r) dr
  <= [sqrt(pi)epsilon^(-3/2)
            +15 e^(-R/(2epsilon))/(4R sqrt(R/2))]/Z.

At the fixed r0=4*.13/sqrt(3), the exact boundary-label Jacobi field has
|J(r)|_g=kappa_V sinh(log(r/r0)), kappa_V=sqrt(3)a. Monotonicity and
integral_(r0)^R tau=w(r0) imply

 T_out=integral_(r0)^R tau(r) sinh(log(r/r0))/sqrt(r) dr
       <=sinh(log(R/r0)) w(r0)/sqrt(r0).

The production CollarWeight normalization is a floating Gauss estimate
of Z; this proof uses the exact continuum normalization. Its very small
discrepancy and other floating-roundoff errors still belong in a complete
coefficient certificate. They are not silently identified with exact data.

## TB3. Uniform geometric separation on the distant label tail

Write h=(zeta+sqrt(zeta^2-a^2))/2, p=h', b=h''/h', H=1+r^2|b|^2/4.
The forward map is U=r|p|/H, W=h-r^2 p conjugate(b)/(2H).
For |zeta|>=L>a put d=sqrt(1-a^2/L^2). On the original root branch,
Re sqrt(1-a^2/zeta^2)>=d. Hence

 |h-zeta|<=a^2/[2L(1+d)],  1/2<=|p|<=(1+1/d)/2=:P_L,
 |b|<=a^2/(L^3 d^3)=:B_L,
 |W|>=L-a^2/[2L(1+d)]-R^2 P_L B_L/2=:W_L,
 U<=R P_L.

For the observation geodesic at |zeta0|=a, y0=.13, let S=sqrt(2ay0).
Reverse/ordinary triangle inequalities give
P0_lower=(a/S-1)/2>0, P0_upper=(1+a/S)/2,
B0_upper=a^2/(2 S^3 P0_lower),
W0_upper=(a+S)/2+R^2 P0_upper B0_upper/2, U0_upper=R P0_upper.
These conservative bounds hold for EVERY r0<=r<=R, without target sampling.

For L=3 or4, Delta=W_L-W0_upper>0, so horizontal target separation is
at least Delta. The hyperbolic distance D obeys

 cosh D >=1+Delta^2/(2 U0_upper R P_L)=:C_L>1.

The exact proper scalar Green function is G(D)=e^(-D/2)/(4pi sinh D).
Its invariant gradient has magnitude G(D)(1/2+coth D), decreasing in D.
Let Gamma_L be this expression at cosh D=C_L. It bounds the endpoint
gradient uniformly over the entire far-label tail and both radial ranges.

## TB4. Combine the original factors and evaluate by intervals

Use |J|_g=kappa_V sinh(log(r/r0)) in FM3 and cancel ONLY its explicit
kappa_V denominator. TB1--3 give the absolute distant-label contribution

 |B_N[|X'|>=L]| <= 2sqrt(2) cap_+(y0) M T T_out Gamma_L
                         exp(-(L-a)^2/(4ell^2))/ell^2.

The coefficient2sqrt(2) includes both sqrt(2pi) radial densities and
the normalized FM3 factor. There is no extra reflected bank or U factor.
This is a bound on the unchanged source integral's tail, not a new cutoff.

The companion script uses outward interval operations from installed
mpmath.iv1.2.1. It sums the positive mass integrand over dyadic intervals,
including endpoint intervals through exp(-infinity)=0; each cell's
interval range encloses its integral after multiplication by its width.
No quadrature-convergence assumption enters this mass enclosure.
All remaining bounds use interval expressions at exact rational inputs.

4096 panels at60 digits enclose M in[.03167410345,.03189201753] (display
rounded OUTWARD). They yield upper bounds4.661e-37 for L=3 and4.744e-64
for L=4. An independent2048-panel/40-digit run gives wider consistent
enclosures. The stored long decimal intervals are authoritative.

Upper endpoints of the envelope expressions bound the magnitude. Their
positive LOWER endpoints are NOT lower bounds on the physical tail.
Neither these bounds nor the interval mass proves the sign of the full
coefficient. Near-diagonal, resolved-domain and production-roundoff
certificates remain. Script/outputs are frozen before independent review.
