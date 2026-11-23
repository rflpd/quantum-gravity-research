# A regular free boundary-graviton representative with the fixed normalization

2026-10-24. Parent construction for independent challenge. This follows
the radial-contact candidate and the direct canonical-action current
calculation. It supplies a candidate FREE Poincare boundary sector. It
does not supply the constrained interacting metric, the original full
Euclidean inverse on the SK contour, or a selected entropy result.

## Why a new representative is necessary

The source-saturated radial form isolates a boundary pole with coefficient
kappa=8piG. Raw FG chiral modes have zero same-chirality Einstein current.
The [exact first check](../data/derived/holographic-bulk-radial-contact-algebra-v1/report.json)
therefore rejects their direct use as normalized modes in the cut. This
does not reject the Euclidean form or Brown-Henneaux modes.

The [canonical action calculation](../data/derived/holographic-bulk-boundary-mode-current-v1/report.json)
derives the current by varying the full EH potential. Its first processing
failed and remains preserved. The [separate correction](holographic_bulk_boundary_mode_current_correction_20261024.md)
and [postprocess](../data/derived/holographic-bulk-boundary-mode-current-postprocess-v1/report.json)
retain the extra endpoint derivatives and align the current orientation.
All eight postprocess checks pass. The direct action current is one half
the preceding literal P-tensor expression; its zero result is unchanged.

## Full Lie derivative, with normal components retained

Let u=t+x and f=f(u). The boundary conformal vector has the standard local
AdS extension, in coordinates (t,z,x),

```
zeta_f=(f/2+z^2 f''/4, z f'/2, f/2-z^2 f''/4).
```

Its uncut Lie derivative has h_tt=h_tx=h_xx=-f'''/2 and h_za=0.
For a real radial profile chi, use h=Lie_(chi zeta_f)g, not chi times h.
The full metric is

```
h_tt=h_tx=h_xx=-chi f'''/2,
h_zz=chi' f'/z,
h_tz=-chi'[f/(2z^2)+f''/4],
h_xz= chi'[f/(2z^2)-f''/4].                                (1)
```

It solves the homogeneous linearized Einstein equations as a full Lie
derivative of the vacuum metric. It has a nontrivial asymptotic charge;
the vector does not vanish at the conformal boundary. Normal components
in the transition region cannot be discarded.

For f1=exp(ik u), f2=exp(-ik u), the canonical vector-density current,
with orientation delta_2 Theta[h1]-delta_1 Theta[h2], is exactly

```
J^t=(ik/(4kappa)) partial_z F,
F=(1-k^2 z^2/2)(chi')^2+2k^2 chi^2.
```

For profiles with chi(0)=1, vanishing endpoint derivative, and sufficient
upper decay, the full-slice norm density is

```
integral_0^infinity J^t dz=-ik^3/(2kappa).                  (2)
```

The renormalized Brown-York tensor is h_(2),ij/kappa with outward normal
-z partial_z and the AdS counterterm. Its charge gives the same (2),
after the declared current orientation is applied. The boundary variable
sigma=-f'/(2sqrt(kappa)), with canonical scalar potential
Theta_sigma^t=dot(sigma) delta sigma, has exactly (2). No pole amplitude
or central coefficient has been fitted.

These Fourier identities are densities. Wave packets and the endpoint
domain, not an unintegrated plane wave, define finite-norm metric data.

## A momentum-dependent profile avoids a new infrared gauge problem

A common fixed chi(z) is sufficient for individual finite-band packets,
but its metric normal components contain f, with an inverse boundary
derivative relative to sigma. A point covariance could then be infrared
divergent. Do not claim that the fixed-profile construction automatically
defines a full metric field.

For a mode with spatial momentum k, choose instead

```
E=|k|, eta=sign(k), s=Ez,
chi_k(z)=exp(-s)(1+s+s^2/2),
partial_z chi_k=-E^3 z^2 exp(-s)/2.                        (3)
```

This has the required endpoints for (2). The x integral in the full
slice inner product enforces equal momenta, so the same-profile norm
calculation applies to each diagonal momentum. Opposite chiralities
have vanishing full-slice charge pairing. Zero momentum is excluded as
an independent oscillator; the small-momentum limit of the metric modes
below is integrable.

For a positive-frequency scalar mode exp(-iEt+ikx)/sqrt(2E), use
u=t-eta x and f=-2i sqrt(kappa) sigma/E. In the component order
(tt,tz,tx,zz,zx,xx), its covariant metric mode is

```
h_ab(k;z,t,x)=sqrt(kappa) E^2 m_ab(s,eta)
                         exp(-iEt+ikx)/sqrt(2E),

m=exp(-s) * (
 -(1+s+s^2/2),
 -i(1-s^2/2)/2,
 eta(1+s+s^2/2),
 s,
 -eta i(1+s^2/2)/2,
 -(1+s+s^2/2)).                                            (4)
```

All metric components scale as E^(3/2) times a polynomial in Ez and an
exponential, with the canonical scalar mode factor included. Thus the
candidate free metric kernel at fixed positive radial coordinates is

```
W_ab,cd(X,Y)=(kappa/2) integral dk/(2pi) E^3
   m_ab(Ez,eta) conjugate(m_cd(Ez',eta))
   exp[-iE(t-t')+ik(x-x')].                                (5)
```

It has an integrable infrared endpoint and ultraviolet exponential damping
for z,z'>0. The boundary limit remains distributional. For each chirality,
the polynomial moments can be evaluated exactly with

```
integral_0^infinity dE E^(3+n) exp(-E A)=(3+n)!/A^(4+n),
A=z+z'+i(t-t')-i eta(x-x'),   Re A>0.                       (6)
```

The commutator candidate is i(W-W_op). Positivity of this free mode
construction is distinct from positivity of the full Euclidean conformal
form. This spatially nonlocal gauge need not give local metric-component
commutators. Physical source/operator comparisons must keep the declared
geodesic dressing and compensating gauge terms; one cannot import the
paper's TT locality claim for this representative.

Equation (3) depends on spatial |k|, not on sqrt(k^2+omega_E^2) in the
earlier Euclidean domain-restoring vector. Their analytic continuation
and gauge conversion are NOT identified here. The source-saturated
Euclidean pole alone did not prove (5); the canonical current computation
is an additional necessary normalization check. Global AdS extension,
mode completeness for the paper's cut, and the interacting initial
constraints remain separate requirements.

## The actual wedge retains a surface term even for these free modes

For the same conjugate plane pair on the interval wedge, let
r_*(x)=sqrt(a^2-x^2), -a<x<a. Direct integration of J^t, before taking
any mode or horizon limit, gives

```
Omega_R = -ik^3 a/kappa
          +(ik/(4kappa)) integral_-a^a dx F(r_*(x)).         (7)
```

The first term is the canonical boundary-scalar pairing on that interval;
the second is the retained inner-face contribution for this metric
representative. For chi=1 they cancel, recovering the raw FG zero.
For a regular profile neither term may be dropped to assert a cut
identity. Equation (7) is an explicit free-mode surface-current control,
NOT the published actual-source QES charge or its matter cancellation.
It also shows why full-slice normalization cannot substitute for the
subregion volume-and-surface calculation.

The new free-sector construction must next be challenged, used with the
original source projection and its contour transport, and reconciled with
the full inverse's radial and ordering contacts. Those contacts and the
source-variation vertex remain counted once. The complete selected
mean-source remainder, its sourced stress-volume term and the full entropy
ledger are still open.

## Frozen exact mode check

Before using (4)-(6), evaluate the full Lie derivative independently for
both eta signs, including derivatives of (3), and require exact agreement
with all six components in (4). Verify the small-E limits of h/E^2 are
finite for the coefficient before the scalar 1/sqrt(2E) factor. Derive the
tt/tt rational covariance by polynomial integration and check its boundary
limit. These symbolic checks are a bounded implementation check of this
free-sector construction, not another scalar-pilot or source-integration
campaign. Preserve the exact script, input hashes and report exclusively
in data/derived/holographic-bulk-boundary-mode-kernel-v1.
