# Cigar Scattering and Packet Information Protocol

Frozen before execution, September 30, 2026. The preceding goal batch made
progress by completing interaction checks and the reflection-factor map.
This batch asks a different question: what phase information survives loss,
thermal noise and calibration uncertainty in a specified finite-band probe?

## Physical Inputs and Scope

Use the bosonic cigar reflection amplitude and continuation from
Jafferis and Schneider, arXiv:2104.07233v3, equations 2.1, 2.15, 2.25,
3.36-3.37 and 4.25. Keep J=1/2+iP; the source also writes P=s/2.
Continue the positive Matsubara branch n -> iE, w=0. E is dimensionless,
conjugate to t; proper asymptotic time is sqrt(alpha'*k)*t. The inverse
temperature in these units is 2*pi.

Take h_internal=1-1/[4(k-2)], so the on-shell equation gives
P=(E/2)*sqrt((k-2)/k). At k=4,5,8, the complementary central charge
24-6/(k-2) equals 21,22,23, respectively. That sector can be supplied by
that many free noncompact spacelike bosons; a vertex with matching left
and right momenta realizes the stated positive weight. The mode is
massless in the asymptotic TWO-DIMENSIONAL dispersion relation, not a
claim of a massless four-dimensional astrophysical particle. This is a
bosonic tree-level background with its usual instability caveat, not a
stable realistic compactification. Small string coupling suppresses
probe interactions; an arbitrarily long stable experimental window is
not assumed.

In the nu=1 radial-reference convention, define

```text
R_pert = 4^(2iP) Gamma(-2iP)/Gamma(2iP)
         * [Gamma(1/2+i(P+E/2))/Gamma(1/2+i(E/2-P))]^2
z = 2P/(k-2) = E/sqrt(k*(k-2))
F = Gamma(1-i*z)/Gamma(1+i*z)
R_exact = R_pert*F
eta = |R_exact|^2 = [cosh(pi*(E/2-P))/cosh(pi*(E/2+P))]^2.
```

The incident and reflected asymptotic radial momenta have equal magnitude,
so their flux ratio is |R|^2. Verify this gamma expression against eta,
the on-shell condition, |F|=1 and 0<=eta<=1. Choosing the opposite
continuation without changing incoming/outgoing conventions would invert
the absorption; it is not another prediction.

## Explicit Channel Assumptions

The single-string amplitude is not, alone, a full quantum channel. Assume
linear, passive, frequency-diagonal scattering of a selected bosonic mode,
with an independent complementary horizon input and no extra inelastic,
anomalous or non-Gaussian noise at the retained probe order:

```text
b_out(E) = R(E)*a_in(E) + sqrt(1-eta(E))*h_in(E).
```

The complementary phase can be absorbed into h for an isotropic thermal
environment. This map preserves the commutator and admits a two-port
unitary completion. It is a conditional free-probe embedding of the exact
amplitude, not a derivation of interacting string field dynamics.

For a displaced equilibrium probe take BOTH incoming covariances thermal
with n(E)=1/[exp(2*pi*E)-1], and displace a_in by sqrt(N)*f(E), with
integral |f|^2 dE=1. Then n_out=eta*n+(1-eta)*n=n, and the mean is
R*sqrt(N)*f. N counts incident excess quanta, not selected reflected events.
These specify exterior equilibrium port data consistent with a free HH
description; they do not independently reconstruct the full global string
HH state. A vacuum-environment choice is a separate negative control.

## Information and Measurement

Let theta(E)=arg F on its continuous branch. Use the diagnostic local
family theta -> lambda*theta+phi+tau*E, at fixed k and eta. Lambda is a
statistical interpolation, not a claimed family of consistent CFTs.
The displacement-only quantum Fisher matrix is

```text
H_ij/N = 4 integral dE |f(E)|^2 eta(E)/(2*n(E)+1) * g_i(E)*g_j(E)
g=(theta,1,E).
I_eff/N = 4 min_(a,b) integral W(E) [theta(E)-a-b*E]^2 dE,
W=|f|^2*eta/(2*n+1).
```

Derive the thermal displacement formula with a separate finite-Fock SLD
calculation. Locally, phase-tangent homodyne quadratures give the same
classical Fisher matrix: all phase parameters move the mean along the same
quadrature at each frequency. A matched linear readout can realize the
projected statistic under ideal calibrated asymptotic receiver assumptions.
This is a local information bound, not a finite-hypothesis discovery
significance, an optimality claim over all probes, or an apparatus design.
Reference oscillator energy, capture losses, observation duration and
backreaction are not included in N. Their omission must be stated.

## Frozen Settings and Falsifiers

Packets have probability density proportional to exp[-1/(1-x^2)] on
-1<x<1, zero outside, with x mapping E from [L,U] to [-1,1]. Use bands
[0.1,0.5], [0.3,1.0], [0.8,1.8] at k=4,5,8; Gauss-Legendre orders
128/256. Require information refinement <1e-6 relative and flux/on-shell
checks <1e-11. Remove the known linear gamma phase analytically for numerical
stability, then independently verify invariance under adding 0.3-0.7E.

Fock control: n=0,0.1,1,2 at cutoffs 48/96, comparing the spectral SLD
sum to 4/(2n+1); fine relative error <1e-11. Include a fully frequency-
dephased input, for which phase-only changes leave the output unchanged.
A two-frequency fixture must have zero information after two affine
nuisances; a three-frequency fixture must retain nonzero curvature.
Ignoring absorption or thermal noise must never LOWER the forecast.

For a fixed band, theta after affine subtraction begins as
-2*zeta(3)*E^3/[3*(k*(k-2))^(3/2)]. Thus formally at large k,

```text
I_eff/N ~ [16*zeta(3)^2/9]/k^6 *
          min_(a,b) integral |f|^2 sech(pi*E)^2 tanh(pi*E)
                                  * [E^3-a-b*E]^2 dE.
```

Challenge this expansion on the middle band at k=80,160,320, requiring
<5% relative discrepancy in the scaled coefficient at 320. This is a
formal level continuation of the cigar factor; no explicit internal CFT
completion at these non-integer complementary central charges is claimed.
Do not interpret k^-6 as a measured GR correction.

## Prior Art and Exit Criteria

Archive arXiv:2608.18162v1 (read sections 4,5,6 and appendix F selectively)
as recent related work on calibrated Gaussian black-hole scattering ports.
Its Schwarzschild control-order protocol is not our string-phase test;
do not transplant its detector implementation or noise assumptions. Exact
cigar phases and time-domain effects already have prior art, including
arXiv:1506.07323. No novelty claim follows from this small search.

One new PDF <=5 MiB, existing scientific packages, no large scan. Retain
reports, source hashes, assumptions and failed controls. The output must
include actual per-incident information and lost-flux/noise comparisons,
and must distinguish a conditional channel constraint from string-theory
discovery. Missing validation of the Gaussian embedding remains a physical
gap, regardless of numerical agreement. Do not refine old bootstrap digits.
