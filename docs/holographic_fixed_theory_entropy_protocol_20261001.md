# Fixed-theory entropy expansion

Date: 2026-10-01. Extends the
[mixture consistency check](holographic_mixture_energy_constraint_20261001.md)
to the entropy observable. The static global primary remains a diagnostic
for the larger program, not a replacement for the original time-dependent
quench or a claim to have completed its order-G calculation.

## State and operator definition

For each fixed large-c theory, choose a normalized vacuum and a normalized,
spinless primary state of dimension M(G), with c=3/(2G). Use the same
Hamiltonian, same interval algebra, same boundary cylinder of circumference
2pi, and same regulator for the two states. Only then form their convex
mixture with weight epsilon. Reduction to the interval is linear:

```text
sigma_G = vacuum restricted to A,
delta_G = primary state restricted to A - sigma_G,
rho_epsilon,G = sigma_G + epsilon delta_G.
```

Density notation can be read at a common regulator; continuum relative
entropy requires its appropriate algebraic definition. No canonical
identification of density matrices across different c is assumed. In
particular, changing G can change the theory, not just its state. A
coefficient in a large-c expansion of a scalar observable is not silently
identified with an operator derivative on one common Hilbert space.

The primary dimension uses the endpoint benchmark's bare-mass convention:
M(G)=2h+G M1+..., h=3/4, M1=-9/4. Numerical values inherit that
semiclassical endpoint approximation. If additional contributions change
the full endpoint dimension, its M1 must be changed consistently everywhere.

## Exact fixed-theory identity

For the vacuum modular Hamiltonian K_G and a fixed interval,

```text
Delta S(epsilon,G) = epsilon K1(G) - D_G(epsilon),
K1(G) = Delta <K_G> in the fixed primary endpoint,
D_G(epsilon) = D(sigma_G+epsilon delta_G || sigma_G).
```

K1 is independent of epsilon. Entropy is not affine. If a quadratic
state expansion is justified at that fixed G, write
D_G(epsilon)=epsilon^2 Q(G)+remainder_G(epsilon). The G^0 norm proof
does not establish uniform relative-L4 control for interacting finite-G
states. Even a bound on a remainder's value does not justify differentiating
that remainder with respect to G. Thus neither Q'(0) nor a controlled
G derivative of the cubic remainder follows from our earlier certificate.

This separates two tasks: the known affine modular energy and the unknown
finite-G relative entropy. A mean-field replacement that changes the
endpoint with epsilon fails before either entropy calculation begins.

## Static modular energy from the boundary integral

Let theta be the angular interval width and u=theta/2. The vacuum modular
weight is (cos(phi)-cos(u))/sin(u) on -u<phi<u. Homogeneous excess energy
density is M/(2pi), so its integral gives

```text
K1(G) = M(G) integral_-u^u (cos(phi)-cos(u))/sin(u) dphi
      = 2 M(G) [1-u cot(u)].
```

Here the modular Hamiltonian is `2pi integral weight*T00 dphi` plus a
state-independent constant; its 2pi cancels the energy-density denominator.

At order G the known contribution is therefore
`2 epsilon M1 [1-u cot(u)]`. Its theta^2 and theta^4 coefficients are
epsilon M1/6 and epsilon M1/360. This uses the independently computed
ADM energy, not the scalar frequency and not its mean-field epsilon^2
extension. The two leading powers have already been fixed by normalization
and conformal symmetry; no coefficient is fitted.

## Relative entropy through theta^4

Use the standard short-interval stress contribution, with
`<T(z)T(0)>=c/(2 z^4)`,

```text
D_stress = theta^4/(30c) [delta<T>^2+delta<Tbar>^2] + higher powers.
```

The normalization was independently checked against exact thermal
interval data in the [earlier order audit](holographic_synthesis_order_addendum_20261001.md),
with primary source [1611.02959](https://arxiv.org/abs/1611.02959).
For the homogeneous scalar primary mixture each chiral shift is
epsilon h+O(G). Its leading order-G term is consequently
`G epsilon^2 (2h^2/45) theta^4`. The order-G correction to h inside
this expression contributes only at order G^2.

Assume the same minimally coupled scalar sector, its Z2 symmetry, and
no additional low-dimension operators with nonzero one-point functions
that could contribute before theta^6. The first scalar composite has
leading dimension 3 at h=3/4. Under these small-interval/OPE assumptions,
the coefficient S1 in DeltaS=DeltaS0+G S1+... must begin as

```text
S1(epsilon,theta) = -(3/8) epsilon theta^2
                   - [epsilon/160 + epsilon^2/40] theta^4
                   + terms starting at theta^6, possibly logarithmic.
```

This is a matching condition including quantum relative entropy and
gravitational energy at the same order. It is an application of known
ingredients, not a novel theory or a full finite-G entropy evaluation.
It concerns asymptotic coefficients; no uniform numerical bound on the
omitted terms is supplied. No finite numerical G is chosen for an
unspecified microscopic CFT. Do not use `sin(theta/2)^4` as an exact
stress-sector result at arbitrary theta or infer theta^6 terms from it.

## Remaining scalar terms and gate

At theta^6, anomalous composite dimensions can generate logarithms;
OPE normalizations and interactions enter as well. The scalar source's
displayed formulas have an unresolved issue recorded in the
[normalization audit](holographic_scalar_source_normalization_review_20261001.md).
Do not resolve that issue by fitting a coefficient or silently choosing
one displayed expression. Nor does a pure-endpoint entropy formula fix
the whole mixture without a state-expansion argument.

GO: verify the modular integral, the epsilon powers, exact rational
theta^2/theta^4 coefficients and known stress normalization. Compare
with the independently reproduced ADM shift.

NO-GO: claim the missing theta^6 scalar coefficient, a uniform finite-G
error bar, the full order-G bulk generalized entropy, or a time-dependent
extension until their domain, normalization and counterterm inputs are
actually supplied. The goal and its original novelty audit remain open.
