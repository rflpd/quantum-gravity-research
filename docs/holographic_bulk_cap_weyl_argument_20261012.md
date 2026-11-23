# Quantum source variation along a declared metric family

## Restricted minimal-scalar reduction

For ds^2=z^-2[dz^2+g0_ij(x)dx^i dx^j], with g0 independent of z and
minimal mass=-3/4, phi=sqrt(z)*psi gives

```
Sbulk = 1/2 integral dz sqrt(g0) [(psi')^2+|grad psi|^2_g0]
        + integral dz sqrt(g0) partial_z[psi^2/(4*z)].
```

The scalar counterterm +1/4 integralwall sqrt(gamma)*phi^2 cancels the lower
endpoint. Assume the upper endpoint vanishes. No curvature coupling is
introduced. This extends the earlier fixed-background flattening to this
specific product family, not arbitrary metric variations. The product
cylinder is not generally flat. Its regular scalar extension is exp(-s*D)
with s=z-zeta and D=sqrt(-Delta_g0). Outward DN is +D.

An arbitrary curved g0 in this family is not a physical Einstein extension:
Rbulk=-6+z^2*R[g0], potentially singular in the interior. The production
calculation uses only constant g0=e^(2*sigma)*delta, which remains pure AdS.
Even then the metric variation extends through the bulk. Its action
derivative includes bulk and explicit boundary terms; it is not an isolated
wall conjugate tensor. A physical nonconstant extension must be selected
separately before inferring a boundary stress tensor.

## Quantum determinant and radial contact

For O=sqrt(2*pi)*partial_s psi, the exact separated product-cylinder kernel
and its radial distributional completion give

```
<O(s)O(t)> = 2*pi*delta(s-t)*I
             -pi*D*[exp(-|s-t|*D)+exp(-(s+t)*D)].
```

Distinct radial points followed by wall limits define C_fp=-2*pi*D.
Tangential heat does not define delta(0) or an unrestricted wall pullback.
For the cap operator S=sum chi H J H chi, H=exp(ell^2*Delta/2), the formal
finite-part Wick determinant at first source order is

```
log Zrel_fp = -.5 Tr log(I-2*sqrt(2)*pi*lambda*S*D)
              +lambda*r[g]/sqrt(2)
partial_lambda log Zrel_fp|0 = sqrt(2)*pi*Tr(S*D)+r[g]/sqrt(2).
```

Here r is the c-number contraction subtracted from the quadratic source;
its base value -2*pi*Tr(S0*D0) cancels the first-order vacuum expectation.
The determinant is perturbative, with suitable trace/infrared assumptions,
not a stable finite-coupling partition function. Robin negative-mode
questions and the gravity path integral are not solved by this expression.

For a normalized radial smear w_e(s) supported inside s>0, the delta term
contributes 2*pi*c_e*I, c_e=integral w_e^2. Writing T_g=Tr S_g,

```
partial_lambda log Z_contact|0 = -sqrt(2)*pi*c_e*T_g
                                 +r_contact/sqrt(2).
```

This contact and its metric variation must be retained, or explicitly
subtracted under a declared prescription. None of the finite-part numbers
alone includes it. A candidate completion for this fixed-wall uniform
direction subtracts 2*pi*c_e*I covariantly before e->0 at fixed ell,
equivalently r_contact=2*pi*c_e*Tr S_g. Unlike subtracting D_g, this removes
only the explicit radial delta. Its validity and limit scope are recorded
in the accompanying review/results; normal displacement and replicas
require additional transport choices.

## Transported variation

Use U_g=(det g0)^(1/4) to act on a fixed half-density Hilbert space.
For fixed external scalar J and chi,

```
delta Sbar=sum chi [delta Hbar*J*Hbar+Hbar*J*delta Hbar] chi
delta Hbar=integral_0^a exp((a-u)*Lbar) delta Lbar exp(u*Lbar) du
Dbar*delta Dbar+delta Dbar*Dbar=-delta Lbar, a=ell^2/2.
```

Do not commute delta Lbar through Dbar. Zero modes require a fixed kernel
prescription. Vary the composite reference and scalar normal momentum as
specified by the geometry/embedding; they are not fixed by the heat formula.
At first source order,

```
delta partial_lambda log Zrel_fp
 =sqrt(2)*pi*Tr(delta Sbar*Dbar+Sbar*delta Dbar)+delta r/sqrt(2).
```

## Uniform Weyl direction and actual-source derivative

Hold ell, zeta, scalar J, scalar chi and boundary coordinates fixed while
g0=e^(2*sigma)*delta. Dbar=e^-sigma D0, Hbar=H_(ell*e^-sigma).
Let F(ell)=Tr(S_ell*D0), the actual-source A1, and V=-ell*dF/dell.

```
bare response = sqrt(2)*pi*(V-F).
```

The analytic profile derivative uses q=chi(u-distance)h_ell(u),
qdot=(1-u^2/ell^2)*q, and -ell*dStransverse/dell=2*Stransverse-Y.
Thus it includes both heat legs and changing momentum scale; it is not
merely the canonical normal stress or its zero-mode constraint.

Three reference continuations, all agreeing in value at the base geometry,
produce different finite-part responses:

| Extension | Response |
| --- | --- |
| Total r held constant | sqrt(2)*pi*(V-F) |
| Fixed scalar bilocal reference kernel | -3*sqrt(2)*pi*F |
| Reference follows the full covariance | 0 |

A scalar bilocal reference transports as U_g*Cref0*U_g, not by conjugation.
Hence its r_sigma=-2*pi*e^(2*sigma)*F(ell*e^-sigma), explaining the second
row. The third cancels by subtraction and retains the nonlocal-gravity
objection established in the reference-support audit. It is not adopted.
These are finite-part responses; contact reference transport can add terms.
Agreement of fixed-geometry normalized matter states does not select a
common gravitational action across geometry configurations.

## Local UV alternative for this direction

The unrestricted heat profile has the exact plane divergence

```
Fdiv=Jtotal/(8*sqrt(pi)*ell^3).
r_local[g0]=-sqrt(pi)/(4*ell^3)*integral sqrt(g0)*J.
```

This is a local identity subtraction with a coefficient fixed by the
short-distance kernel, not a fitted entropy or metric counterterm. Under
constant Weyl rescaling, r_local scales as e^(2*sigma). Its finite-part
response is therefore sqrt(2)*pi*(V-F-2*Fdiv). An additional frozen constant
can normalize the base expectation without changing this derivative.

The cap filter equals one with all derivatives zero throughout the closed
source support, including its smooth plateau edge. Gaussian localization
and Taylor flatness make the cap modification smaller than every fixed
power of ell as ell->0, uniformly on this compact support. Fixed finite
derivatives add only polynomial inverse powers, which can be absorbed by
choosing a higher Taylor order. Subject to the operator-norm estimates
spelled out in the review, F-Fdiv and V-3*Fdiv therefore vanish faster than
any fixed power. This is a continuum argument, not a rate inferred from
three numerical cutoffs or an entropy convergence theorem.

It supplies a candidate local subtraction and vanishing renormalized
response in this particular uniform direction, not a full curvature,
normal-displacement, replica or gravitational-entropy renormalization.

## Review-completed bounds and ordered limits

Write a_ell,b=(chi-1)h_ell(.-b). All fixed derivatives of chi-1 vanish
at every source center, including the plateau endpoint, and are globally
bounded. Taylor's theorem gives |partial^alpha(chi-1)(b+u)|<=C|u|^M
uniformly for each fixed alpha,M. Gaussian rescaling makes a and its
fixed spatial/heat-scale derivatives smaller than any prescribed power
in L2. The nonlocal D does not spoil this estimate:

```
|<a,Dh>| <= ||a||_2 ||grad h||_2
|<a,Da>| <= ||a||_2 ||grad a||_2.
```

The other Gaussian norms lose only finitely many powers of ell. Integrate
over the finite-total-variation compact source. Therefore each fixed
(ell*partial_ell)^j(F-Fdiv)=O(ell^N) for every N. This proves vanishing
of the source-linear integrated uniform response in the declared scheme;
it is not a pointwise trace identity or a Gaussian-exponential rate.

For radial subtraction take a normalized approximate identity w_e with
uniformly bounded L1 norm. Subtract the identity contact at finite e,ell;
take e->0 at fixed ell, including the uniform metric derivative; only then
study the ell limit with the local UV subtraction. Smooth cap profiles
and heat smoothing control the additional powers of D in the derivative.
The contact primitive is boundary-supported but not generally finite-jet
local after smearing at finite ell. It has zero variation for compact
interior probes that leave the wall collar fixed, preserving the canonical
bulk force. Simultaneous radial/heat limits are not established.

A finite cylinder is a different infrared geometry. The off-diagonal
plane kernel of D is -1/(2*pi*r^3); periodizing its y argument gives

```
F_L=Fdiv-Jtotal*zeta_Riemann(3)/(pi*L^3)+O(Jtotal*ell^2/L^5)
renormalized uniform response -> sqrt(2)*Jtotal*zeta_Riemann(3)/L^3
```

as ell->0 at fixed L, with the cap difference superalgebraic. Thus the
full-plane zero also requires L->infinity and enough spatial resolution.
The leading image term is analytically fixed, not fitted or incorporated
as a new counterterm. This fractional-Laplacian kernel is consistent with
the integral/Fourier conventions in [Di Nezza, Palatucci and Valdinoci,
section3](https://arxiv.org/html/1104.4345v3#S3); our periodic-image coefficient
is derived from that kernel, not attributed as a claim of their paper.

The determinant/mixed-boundary correspondence is established background;
see [Hartman and Rastelli](https://arxiv.org/abs/hep-th/0602106). Our
finite-part signs, cap regulator and restricted metric variation were
derived above and checked independently, not read off from that paper.
No novelty claim is made. Additional finite local terms can change the
response unless further renormalization conditions are imposed.
