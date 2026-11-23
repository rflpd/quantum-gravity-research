# Independent low spin gravity benchmark

October 1, 2026. This protocol freezes a literature-derived number-channel
comparison before numerical evaluation. It does not change the baseline
action, fit a coupling, or establish novelty. The approved goal remains
[controlled quantum corrections](holographic_quantum_extension_goal_20260930.md).

## Source and scope

Fardelli, Fitzpatrick and Li,
[Holography and Regge phases with U(1) charge](https://doi.org/10.1007/JHEP08(2024)202),
provide a complex-scalar action (2.2), canonical rescaling (2.9), effective
interaction (2.13), a spin-zero gravitational energy (4.20), and radial
fields (F.1)-(F.3). The paper studies boundary d>2. Its source normalization
is kappa^2=8piG in our convention. The gravity-only d=2 specialization below
is our derivation, not a claim made by the authors. The electromagnetic
formula is singular there and is not continued.

Archive the journal PDF and extraction with SHA256 receipts using
`scripts/holographic_lowspin_sources.py`. The journal PDF is 4,895,723 bytes;
the larger arXiv source is unnecessary. The earlier abstract-only exclusion
in the binding prior-art audit is superseded for this specific benchmark.

## Prediction and rejection criteria

Set boundary dimension d=2, physical scalar dimension D>1, AdS radius one,
regular center, standard scalar falloff, fixed leading boundary metric,
no independent quartic. Isolate two equal-charge particles, no photon
exchange. Do not identify this sector with the entire neutral real-scalar
calculation for general D.

The published coefficient, with kappa^2 factored out, is

```text
g(d,D) = -pi^(-d/2)(D-d/2) Gamma(D+1)^2 Gamma(2D-d/2)
         /[(d-1) Gamma(2D) Gamma(D-d/2+1)^2].
8pi g(2,D) = -8D^2(D-1)/(2D-1).
```

This must match the existing real-scalar NUMBER channel, without changing
Newton's constant, mode normalization, or multiplying by an extra two.
Reject the benchmark if the equations, boundary conditions, contractions
or limit fail. Numerical agreement alone is insufficient.

## Direct d2 field equation check

Write y=cos(rho)=(1+r^2)^(-1/2). A unit Klein-Gordon ground mode is
f=y^D/sqrt(2pi). In the source radial gauge the gravity-only continuation is

```text
h_tt = D/pi,
h_rhorho = (D/pi)(1-y^(2D-2)).
```

These are source fields with kappa^2 suppressed in the physical metric.
They solve the d=2 gravity equations directly:

```text
(1/2)y^3 h_rhorho' = (D/pi)(1-D)y^(2D),
(1/2)y (y^2 h_tt)' - y^2 h_rhorho = (D/pi)y^(2D).
```

Both equations will be checked symbolically, not inferred from a fit.
Regularity gives h_rhorho(1)=0. At the boundary h_tt does NOT vanish
absolutely: it tends to D/pi. Its relative perturbation y^2 h_tt vanishes,
as does y^2 h_rhorho. This is the fixed-leading-metric AdS3 condition.
One must not transfer the source's literal d>2 vanishing-components
statement to d=2. The center condition removes a point-mass integration
constant; the leading boundary metric fixes the lapse integration constant.

An independent local-coordinate comparison uses the existing one-particle
mass m=D(1-y^(2D-2)) and lapse delta=4GD y^(2D). Then

```text
delta g_tt = 8Gm + 2(1+r^2)delta = 8GD,
delta g_rhorho = 8Gm,
```

which are precisely kappa^2 times the source fields. No divergent photon
solution, extrapolated large-spin trajectory or adjustable contact enters.

## Contraction and finite energy

In these coordinates the stress components needed for the contraction are

```text
T^tt = D(D-1)y^(2D+2)/pi,
T^rhorho = D y^(2D+2)/pi,
spatial measure from sqrt(-g) = 2pi y^(-3)dy.
```

The integrated source contraction is therefore

```text
J = (2D^2/pi) integral_0^1 [D y^(2D-1)-y^(4D-3)]dy
  = (2D^2/pi)(1/2-1/(4D-2)).
```

Eliminating gravity gives -kappa^2 J/4 times the normal-ordered
b_dagger^2 b^2. Its expectation in the normalized two-particle state is
two. Hence K=-4pi J=-8D^2(D-1)/(2D-1), without counting the exchange-action
factor twice. The connected E2-2E1+E0 removes one-body terms. All endpoint
integrals converge for D>1. Same-charge states have no two-particle neutral
annihilation channel. This is a statement about the tree matrix element,
not a proof of an ultraviolet-complete physical CFT.

## Frozen numerical controls and limitations

Use D=1.2,1.5,2,2.5. Compare the unreduced published Gamma formula, direct
source-stress quadrature, simplified expression and existing radial number
channel. Use 50/80-digit mpmath quadrature as diagnostics, not interval
certification. Require agreement at relative 2e-11 or better with the old
floating radial routine. Test the Gamma reduction and field equations
symbolically. Reject D<=1 or nonfinite parameters.

Keep a negative control at D=2: the real-scalar annihilation contribution
is -8/15, so the charged answer is NOT the full neutral answer. At D=3/2
that extra contribution vanishes: the new benchmark then supports K=-9/2
in the local minimal model. This special coincidence does not independently
verify the finite OPE coefficient, its entropy projection, the VMFT model
identification, or all orders in G. The annihilation cancellation still
relies on our earlier calculation. No physical contact is fitted.
