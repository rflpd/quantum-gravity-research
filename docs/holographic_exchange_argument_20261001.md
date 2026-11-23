# Covariant exchange and the pinched Mellin limit

Date: 2026-10-01. This extends, rather than replaces, the
[radial argument](holographic_radial_binding_argument_20261001.md).
The model is the same real minimally coupled scalar in unit-radius AdS3,
standard reflecting boundary conditions, h>1/2, Delta=2h, and no added
finite scalar quartic. All binding coefficients below multiply G.
This is a tree four-ground-mode calculation, not a full entropy result.

## Independent metric-stress contraction

Write F=1+r^2, omega=2h, f=F^(-h)/sqrt(2pi), and
mu^2=4h(h-1). Separate the number source (coefficient a-dagger a) from
the pair source (coefficient a^2 exp(-2i omega t)). Their time-derivative,
radial-derivative and field products are respectively
(2 omega^2 f^2, 2 f'^2, 2 f^2) and (-omega^2 f^2, f'^2, f^2).
Construct the minimally coupled stress tensor directly from these products.
The covariant metric responses delta g=G H are

```text
Hn_tt = 16h
Hn_rr = 16h [1-F^(1-2h)]/F^2
Hp_tt = -8h(2h-1)/(2h+1) F^(-2h)
Hp_rr = -8h r^2 F^(-2h-2)
H_angle,angle = 0
```

The pair response carries exp(-4iht). Its tr stress component must be
retained when checking Einstein's equations and gauge transformations,
even though the displayed diagonal response has no tr component.
Substituting into the on-shell exchange action (one quarter of metric
times source), converting to the first-order interaction Hamiltonian,
normal ordering the whole quartic and taking E2-2E1+E0 gives

```text
K_number = -pi integral_0^infinity r Hn_ab Tn^ab dr
         = -32h^2(2h-1)/(4h-1)
K_pair   = -2pi integral_0^infinity r Hp_ab Tp*^ab dr
         = -8h^2(4h-3)/(16h^2-1)
K_total  = -8h^2(32h^2-4h-7)/(16h^2-1).
```

These integrals do not use the old binding coefficient as input. The
old report is read only after evaluation for channel-by-channel comparison.
The supplied responses do share the original boundary conditions and
ground-mode ansatz: this is not construction of an arbitrary propagator.

The [implementation](../scripts/holographic_covariant_exchange.py) checks
all linearized Einstein components, not only the radial constraint.
An existing four-dimensional curvature helper is used on AdS3 times an
inert flat spectator, extracting the physical three-dimensional equations.
This is a computational embedding, not a four-dimensional physical model.
Its mixed-index convention is checked explicitly. Two complex derivative
steps and separate real finite differences provide numerical checks.
An independent agent additionally evaluated the three-dimensional
symbolic Einstein residuals and stress divergences without this helper.

A radial pure gauge generator xi^r=r/F^2, with the appropriate pair
frequency, gives an integrated total derivative with vanishing endpoints.
The numerical gauge integrals vanish. Omitting the oscillating tr term
deliberately fails: at h=3/4 the residual integral is approximately
-0.0682092613. Halving the sourced metric also fails the field equations.
These negative controls check sensitivity, not mathematical completeness.

## Published Mellin expression

The bounded [prior-art search](holographic_binding_prior_art_20261001.md)
located the full single-exchange amplitude in
[Spinning AdS Propagators](https://arxiv.org/abs/1404.5625v1), equations
(164)-(166), with the spin-zero projection (172). The PDF was subsequently
archived and these equations checked in extracted text. Its H=d/2 is
not our scalar h. The following limit is our algebraic specialization,
not a formula asserted to be printed in that paper.

Set D=Delta=2h>1 and H=d/2>1. At n=ell=0 the projection is

```text
gamma/G = - integral_(Re t=c) dt/(2pi i) [M(0,t)/G] W_D(t)
W_D(t) = Gamma(t/2)^2 Gamma(D-t/2)^2
M(0,t)/G = sum_(m>=0) r_m/(t-tau_m) + R
tau_m = 2H-2+2m
P(0,t) = t(H-1)(t+2)/[2(2H-1)]
r_m = -2 pi^(1-H) D^2 P(0,tau_m)
      /[Gamma(H+1) m! (H+1)_m Gamma(D+1-H-m)^2]
R = -2 pi^(1-H) D^2 Gamma(2D-H)
    /[Gamma(D)^2 Gamma(D+1-H)^2].
```

Here gamma/G denotes the projected energy-shift coefficient, not the
coefficient called gamma in the separate 1/c entropy convention.
Initially choose 0<c<tau_0. Sending H to 1 before integration is invalid:
the leading exchange pole pinches the Gamma pole at t=0. Move the contour
to a fixed c* with tau_0<c*<min(2,2D), keeping its crossed residue:

```text
projection = -I_fixed + Res_(t=tau_0)[(M/G) W_D]
crossed residue = -4 pi^(1-H) D^2 Gamma(H)/(2H-1)
                -> -4D^2.
```

On the fixed contour the remaining exchange poles vanish as H approaches
1. For fixed D>1 their large-m summands have order
(H-1) m^(H-2D-1), summable uniformly for H in a sufficiently small
right neighborhood of 1. More explicitly, take 0<eta<min(D-1,c*/2)
and 1<H<1+eta. The summand bound is uniform in Im(t), since
|c*+iy-tau_m| >= tau_m-c* for m>=1. The Gamma weight is bounded by
a constant times (1+|y|)^(2D-2) exp(-pi|y|), which is integrable.
Dominated convergence therefore applies to the sum and contour integral;
the leading pole's fixed-contour contribution is O((H-1)^2).
This limiting argument is separate from the finite-pole numerical checks;
the code does not certify the infinite-sum truncation error.
The regular term survives. Barnes' integral yields

```text
integral dt/(2pi i) W_D(t) = 2 Gamma(D)^4/Gamma(2D)
regular projection = +4D^2/(2D-1)
total limit = -4D^2 + 4D^2/(2D-1)
            = -8D^2(D-1)/(2D-1) = K_number.
```

At D=1.5 the two contributions are -9 and +4.5, giving -4.5. The
regular part belongs to the specified gravitational exchange, not an
optional fitted phi^4 coupling. This supplies a known mechanism for the
failure of the vacuum-block-only coefficient in this number channel.
It is not evidence of a new interaction.

The [Mellin implementation](../scripts/holographic_mellin_number.py) compares
left and right contours with explicit residue accounting, 128 and 256
poles, three external dimensions and three distances from H=1. For
D=1.5, 256 poles, H=1.05, 1.01, 1.002, it gives approximately
-3.411399, -4.259132, -4.450809, approaching the analytic -4.5 limit.
These finite-H diagnostics are not physical AdS3 data or a fitted proof.

## Channel and entropy boundaries

The Mellin computation above establishes the crossed number-channel
comparison. It has NOT assembled the complete identical-real-scalar
boundary correlator and independently projected its annihilation channel.
The bulk pair integral vanishes at h=3/4 but not at generic h. Its
vanishing must not be substituted for the missing boundary calculation.
Possible degeneracies require a mixing calculation, as previously recorded.
Equal external dimensions do not by themselves identify the source's two
scalar species. Their cross terms reproduce the identical-field number
contraction after its factorial is accounted for, not its pair channel.
An independent agent checked the Mack polynomial, contour orientation,
weighted residue, uniform summability, Barnes factor of two and this
channel restriction. This is an internal challenge, not external review.

For the next matched diagnostic, define the physical one-particle
dimension Delta_phi=1.5 to remain fixed as G varies. This is an explicit
renormalization condition M1=0, NOT a calculation showing the bare-mass
one-loop shift vanishes. The earlier semiclassical fixed-bare-mass
M1=-9/4 branch remains intact and is not combined with this condition.
Holding the physical mass fixed does not alter the leading connected
tree binding: an order-G mass counterterm's one-body term cancels in
E2-2E1+E0, and its correction to tree exchange first enters at G^2.

Using c=3/(2G), the supported bulk tree value corresponds to
gamma_c=-27/4. Subject to the prior operator-gap, normalization and
replica-continuation assumptions, the boundary entropy target becomes

```text
S = S0 + G S1 + ...
S1 = -epsilon^2 theta^4/40
     +(9/140) epsilon^2 theta^6 log(theta)
     + unknown nonlogarithmic terms at theta^6 + ...
```

This follows from q=gamma_c+3M1 and logarithmic coefficient -q/105;
with the earlier semiclassical M1=-9/4 input the conditional coefficient
instead remains 9/70. Neither expression is an independently computed
combined bulk entropy. A finite-G error bound, the nonlogarithmic term,
and all interacting-state, metric, shape and counterterm contributions
are still missing. The main goal and time-extension gate remain unchanged.
