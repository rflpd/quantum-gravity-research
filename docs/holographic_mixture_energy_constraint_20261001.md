# Fixed-mixture energy consistency at order G

Date: 2026-10-01. This is a necessary quantum-mechanical consistency
condition and a diagnosis of one tempting approximation. It is not a
new law, a computed missing gravitational diagram, or a full entropy result.

## Keep the original path fixed

For each fixed G and fixed renormalized theory, choose the two endpoint
states once. Let rho_v(G) be the vacuum and rho_1(G) the dressed one-particle
state in a common Hilbert space. Define the original affine mixture

```text
rho_eps(G) = (1-eps) rho_v(G) + eps rho_1(G),   0 <= eps <= 1.
```

Use the boundary Hamiltonian H(G), which is common to these states and
whose expectation gives the ADM boundary charge in the holographic
framework. Trace linearity gives, exactly at fixed G,

```text
Delta M(eps,G) = Tr[(rho_eps(G)-rho_v(G)) H(G)]
               = eps Delta M(1,G).
```

Thus the expansion inherited from the static endpoint benchmark is

```text
Delta M(eps,G) = 2h eps + G eps M1 + O(G^2),
M1 = -16 h^2(2h-1)/(4h-1)
```

within that benchmark's bare-mass convention. At h=3/4 and eps=1/2,
the order-G coefficient is -1.125. This algebraic constraint needs no
parameter fit. It is conditional on fixed endpoints and a common H;
changing the preparation with eps changes the question.
Linearity is exact; the numerical coefficient is only as complete as the
semiclassical endpoint benchmark, not an independently established full
quantum-gravity coefficient.

## Why a mean-field shortcut is insufficient

Consider instead a self-consistent scalar construction that multiplies
the leading stress by eps, so b1_eps=eps b1, and then normalizes a new
scalar mode separately on the eps-dependent geometry. Its total scalar
stress carries a second overall eps. Applying the
[radial cancellation](holographic_static_adm_argument_20261001.md) to this
prescription would give

```text
M1_meanfield(eps) = eps^2 M1.
```

At eps=1/2 this is -0.5625, not -1.125. The difference is order G,
precisely the order sought, even though both constructions coincide at
eps=0, eps=1 and at leading order in G. Agreement at the endpoints is
therefore not a sufficient test of the finite-G mixture calculation.

This diagnoses that prescription as incomplete for the specified affine
quantum mixture. It does not invalidate semiclassical gravity in its
proper domain. The construction may describe a different state family,
or need additional quantum/gravitational terms and a correct state
identification. The constraint alone cannot decide which individual
term supplies the difference. Do not label the difference a separately
derived fluctuation, edge-mode or interaction correction.

## Consequence for entropy work

Energy and fixed-reference modular-energy expectations are affine in
this mixture. Entropy and relative entropy are not. Mixing two endpoint
entropy values therefore does not solve the target entropy problem.

Before an order-G extension, fix the endpoint states in the common
boundary theory and keep the same parameter eps as in the G^0 proof.
Any geometric/matter approximation must pass the energy-affinity check
as well as normalization and the pure-state benchmark. A metric sourced
only by the mean stress is not, by itself, a justified complete
description of this mixture at the requested order.

This strengthens the [existing no-go gate for a full calculation](holographic_next_order_ledger_20261001.md).
The next task is to specify the common finite-G state and operator map,
and the terms required by the generalized-entropy prescription, before
running a time-dependent mixed-state extension. The pure-state static
benchmark remains useful and does not disappear because the mixture
requires more information.
