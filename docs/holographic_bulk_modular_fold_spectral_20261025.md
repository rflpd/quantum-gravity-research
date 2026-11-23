# Oriented modular fold: exact finite-cutoff frequency kernel

2026-10-25. Parent continuation of the same-source angular assignment.
This is an analytic identity for the original oriented fold at finite
spectral cutoff. It does not supply a physical metric inverse or justify
separate continuum limits of the selected diagrams.

For the actual endpoint midpoint theta in(0,2pi), retain

```
W_theta(s)=1/[4 sinh^2((s+i theta)/2)],
F_theta(omega)=integral_R ds W_theta(s) exp(i omega s)
             =-2pi omega exp(theta omega)/expm1(2pi omega),
F_theta(0)=-1.
```

This transform is the accepted original modular source dictionary. At a
finite common spectral cutoff, define the modular frequency conventions
explicitly by

```
D_W(X,Y_lambda)=integral dnu/(2pi) exp(i nu lambda) d_XY(nu),
K_C,12(Y_lambda;s)=integral domega/(2pi)
                            exp[i omega(s-lambda)] k_12,Y(omega).
```

All tensor slots, branch order and remaining spatial measures stay in
d and k. Time covariance here is with respect to the SAME unit-rapidity
generator; it is not a Poincare-frequency substitution. The second line
is a regulated definition for the relative-angle two-field insertion.
Its unregulated existence is a separate domain question.

The oriented integral0<lambda<s, including its sign for s<0, gives

```
L_theta(nu,omega)
 =integral_R ds W_theta(s) integral_0^s dlambda
                         exp[i omega s+i(nu-omega)lambda]
 =[F_theta(nu)-F_theta(omega)]/[i(nu-omega)]              (1)
```

for nu!=omega. On the diagonal,

```
L_theta(omega,omega)=F'_theta(omega)/i,
L_theta(0,0)=i(theta-pi),
L_theta(nu,omega)=(1/i) integral_0^1 dt
                  F'_theta(omega+t(nu-omega)).            (2)
```

Equations(1)-(2) follow by the elementary lambda integral and the stated
Fourier transform; they do not replace negative s by a positive fold.
For fixed real frequencies, |W| decays exponentially at large |s| and
the inner integral is bounded by |s|, so this scalar exchange is justified.
At finite spectral cutoff the finite sums/integrals are correspondingly
legitimate. The diagonal form avoids a false frequency pole.

The bare selected cap/fold amplitude D_0 has canonical factor-1/4;
integrating its W-weight therefore replaces its two time integrals by
L_theta, retaining that factor. The outer entropy sign in the accepted
action-source convention then contributes another minus, giving+1/4
for this bare selected interaction. Neither sign includes an additional
source normalization or symmetrization factor. Both same-source endpoint
densities and their internal angle difference remain integrated.

## Why the full regulated expression must remain assembled

F_theta decays exponentially at both frequency ends for0<theta<2pi.
Its divided difference does not do so separately in both arguments:
for fixed finite nu and |omega| tending to infinity,

```
L_theta(nu,omega)=F_theta(nu)/[i(nu-omega)]
                  + exponentially small numerator/[nu-omega].
```

Thus this bare fold kernel has only inverse-frequency suppression in
that limit. Exponential damping of the standalone modular-logarithm
multiplier cannot simply be reused as a bound on an individual cap/fold
diagram. No divergence of the actual integrated original-source term is
claimed from this kernel asymptotic alone; its other factors, thermal
weights, endpoint integrations and required source/contact terms matter.

The correct next use is to assemble the same-cutoff contour/source
variation, initial and terminal contacts, constraints and RT/volume
pieces before proving a continuum limit or exchanging integrations.
The fixed-frequency identity is a concrete replacement for one time
integration, not a proof of the selected physical sewing identity.
