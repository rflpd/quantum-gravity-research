# Finite-Wall Scalar Source and Boundary Variation

October9,2026. A specified perturbative scalar boundary prescription,
not a full gravitational boundary functional or an interacting composite
renormalization. Throughout g=2*sqrt(2)*pi*lambda, not2sqrt(2pi)lambda.

## Action and Momentum

On z>=zeta, g_ab=delta_ab/z^2 and fixed minimal m^2=-3/4, set
phi=sqrt(z)psi. Direct differentiation gives

```text
L_bulk=(1/2)|d psi|^2+partial_z[psi^2/(4z)],
S_ct=+(1/4)int_wall sqrt(gamma)phi^2,
pi_ren=n.dphi+phi/2=-zeta^(3/2)psi', n=-zeta partial_z,
O_zeta=-sqrt(2pi)zeta^(-3/2)pi_ren=sqrt(2pi)psi'.
```

With vanishing upper-end term, S_ct cancels the lower total derivative,
so S_ren is the flat kinetic action on this background. At fixed wall
metric its variation is int sqrt(gamma)pi_ren delta phi. O_zeta is a
momentum operator, not the vanishing Dirichlet wall field. Each cutoff
uses its own free Dirichlet-wall reference vacuum; equivalence of all
regulated references/entropies is not implied.

This flattening holds on the fixed background only. Replacing the
minimal mass by a curvature coupling because R=-6 changes metric
variations and the stress tensor. Keep the original canonical stress.

## Wall Green Function

```text
G_zeta(X,X')=sqrt(zz')/(4pi) [1/sqrt((z-z')^2+rho^2)
                            -1/sqrt((z+z'-2zeta)^2+rho^2)],
k_zeta(X,b)=sqrt(z)(z-zeta) /
           [sqrt(2pi)((z-zeta)^2+|x-b|^2)^(3/2)].
```

The second expression follows by applying O_zeta to the source leg of
the first. It solves the scalar equation for z>zeta and approaches the
frozen kernel with all finite derivatives on compact interior sets.
This wall problem is not a bulk point insertion in untruncated AdS;
their finite-cutoff corrections differ. The canonical stress built from
k_zeta is conserved in the open region but generally not TT at finite
zeta, even after the boundary point split has been taken to zero.

## Source Variation

The radial canonical boundary functional is

```text
S_mixed=S_ren-int sqrt(gamma)phi*pi_ren+W,
W=lambda*sqrt(2)*pi/zeta int sqrt(gamma)J*pi_ren^2
 =lambda int d^2b J O_zeta^2/sqrt(2).
```

The equality uses sqrt(gamma)=zeta^-2: with flat measure the pi_ren^2
coefficient is lambda*sqrt(2)*pi*zeta^-3. Reference subtraction and
finite composite counterterms are separate, not fixed by this formula.
Scalar variation at fixed metric gives

```text
phi=2lambda*sqrt(2)*pi*zeta^-1 J*pi_ren,
psi+g J psi'=0, g=2sqrt(2)pi lambda.
```

This replaces Dirichlet data at nonzero coupling; imposing both would
overconstrain the problem. For the angular midpoint split, replace J by
the symmetric operator

```text
(A_epsilon[J]v)(y)=average_e J(y-epsilon e/2)v(y-epsilon e),
psi+g A_epsilon[J]psi'=0.
```

Its kernel is J((y+y')/2) times the normalized radius-epsilon ring
measure. Varying both source legs is essential. Symmetry is not positivity.
Using the flat Poisson kernel P at depth s=z-zeta, Green representation
then gives

```text
Delta G_psi=-(g/2)int d^2b J(b)average_e[
 P_X(b+)P_X'(b-)+P_X(b-)P_X'(b+)]+O(g^2).
```

This matches the connected Wick insertion for action +lambda int JQ,
including sign and factor two. At epsilon0 the physical bulk covariance
tangent is -sqrt(2)int J k_zeta(X,b)k_zeta(X',b). The actual compact source
and both reflected supports are used in the saved numerical test.

## Fourier Check and Its Limit

For constant J, A_epsilon has multiplier J J0(epsilon k). The reflected
Green term is R exp[-k(s+s')]/(2k), where

```text
R=-(1+g J k J0(epsilon k))/(1-g J k J0(epsilon k)),
Delta G_psi=-g J J0(epsilon k)exp[-k(s+s')]+O(g^2).
```

Only its derivative at zero coupling is used. The local constant-source
denominator has a positive-momentum pole for gJ>0. Finite splitting does
not give a universal cure: kJ0(epsilon k) has oscillatory growing amplitude.
Neither the wall nor ring split is a complete tangential UV regulator or
a stable finite-coupling completion. These constant-source diagnostics
do not determine the spectrum of the actual nonuniform compact source.

## Metric Variation Still Needed

At fixed wall embedding, delta n^a=-h^a_b n^b+n^a h_nn/2. The coefficient
of the full delta pi_ren in the Legendre-plus-W variation is
-phi+(1/sqrt(gamma))delta W/delta pi_ren. It vanishes on the mixed
condition, canceling that particular normal-metric contribution.

The complete boundary metric variation does NOT vanish. Induced measures,
J/kernel dependence, regulator geometry, reference subtraction, explicit
counterterm variation and the gravitational action remain. For example,
at fixed phi, delta S_ct=int sqrt(gamma)phi^2 gamma^ij delta gamma_ij/8.
This scalar calculation does not place the actual metric difference in
the previously proved uniqueness domain.

## Sources and Next Gate

Mixed boundary conditions and their canonical interpretation are known
methods: [Witten, The AdS/CFT Case](https://arxiv.org/html/hep-th/0112258).
[Papadimitriou, sections3-4](https://arxiv.org/html/hep-th/0703152)
discusses renormalized momenta and finite versus conformal-boundary data.
These primary pages were read October9,2026; Witten HTML identifies v3.
They motivate the framework; our signs follow the explicit action and
Wick check rather than being imported across conventions. This is a
narrow background check, not a current novelty audit.

Next derive the remaining metric terms with the physical Einstein,
Gibbons-Hawking and counterterm action, plus the scalar reference/source
scheme. Establish a well-posed gravitational boundary/gauge problem and
control its metric limit. Then apply difference uniqueness and pursue the
original modular/QES calculation with the full same-order ledger.
