# Static ADM correction from the Einstein constraint

Date: 2026-10-01. Independent derivation of a known static coefficient,
within the same normal-ordered one-particle semiclassical model as the
[frequency benchmark](holographic_static_frequency_argument_20261001.md).
This does not solve every order-G entropy or quantum-gravity contribution.
Bare m^2=4h(h-1), h>1/2, standard reflecting boundary conditions, L=1.

## Constraint and boundary normalization

Use areal radius and ds^2=-a(r)dt^2+dr^2/b(r)+r^2 dphi^2. Let
F=1+r^2, a=F+G a1+..., b=F+G b1+G^2 b2+.... The boundary time is
normalized by a/b -> 1. For a real radial mode f with frequency omega,
the vacuum-subtracted one-particle stress and Klein-Gordon norm are

```text
rho = -T^t_t = omega^2 f^2/a + b(f')^2 + m^2 f^2,
p_r = T^r_r = omega^2 f^2/a + b(f')^2 - m^2 f^2,
4 pi omega integral_0^infinity r f^2/sqrt(a b) dr = 1.
```

The factor in the norm includes the full angular integral; choose
f0=F^(-h)/sqrt(2pi), omega0=2h. Then

```text
rho0 = [2h(2h-1)/pi] F^(-2h),
p0 = (2h/pi) F^(-2h).
```

Direct evaluation of the mixed Einstein components gives

```text
G^t_t = b'/(2r),        G^r_r = b a'/(2r a),
b' = 2r - 16pi G r rho.
```

Regularity fixes b(0)=1. Define m(r)=(F-b)/(8G), so m'=2pi r rho.
For this h>1/2 branch the matter tail is integrable and a/b tends to one
fast enough that the asymptotic constant is the vacuum-subtracted ADM
mass in the fixed boundary-time convention:

```text
M = lim_(r->infinity) m(r) = 2pi integral r rho dr.
```

The required rate, not merely the limit a/b->1, follows from
`(log(a/b))'=16pi G r(rho+p_r)/b`. Standard scalar falloff gives
a/b-1=O(r^(-4h)) and a-b=O(r^(2-4h))->0, so both functions have
the same asymptotic constant. The charge is minus that constant divided
by 8G; subtracting AdS gives the displayed expression.

The leading constraint integrates to
b1=-16h(1-F^(1-2h)). The rr equation gives
a1'=(2r/F)(a1-b1)+16pi r p0. Its boundary-normalized solution is
a1=-16h. Thus the first metric response is recovered from the stress,
not merely copied from the final ADM formula. The pure AdS energy
-1/(8G) has already been subtracted.

## Eliminate the unknown mode correction

Write f=f0+G f1 and omega=omega0+G omega1. Define

```text
I0  = integral (r/F) f0^2 dr = 1/(4pi omega0),
I01 = integral (r/F) f0 f1 dr,
J   = integral r(a1+b1) f0^2/F^2 dr.
```

The derivative of the KG normalization gives
I01=-omega1/(8pi omega0^2)+J/4. Expanding the mass integral gives

```text
M1/(2pi) = 2 omega0 omega1 I0
           - omega0^2 integral r a1 f0^2/F^2 dr
           + integral r b1 (f0')^2 dr
           + 2 integral r[(omega0^2/F+m^2) f0 f1 + F f0' f1'] dr.
```

Integration by parts and the unperturbed radial KG equation turn the
last integral into 4 omega0^2 I01. Standard boundary falloff, including
the allowed logarithmic first-order falloff at fixed bare mass, makes
the endpoint term vanish for h>1/2. Substitution cancels omega1 and a1:

```text
M1 = 2pi integral r b1[(f0')^2 + omega0^2 f0^2/F^2] dr.
```

This is the useful result of the constraint calculation. The prior
frequency coefficient is not an input to this mass integral. An explicit
solution for f1 is unnecessary for the integrated coefficient, but is
still necessary for the local second-order stress and metric profiles.

Using x=F, f0 and b1 above gives

```text
M1 = -32 h^3 integral_1^infinity
             [x^(-2h-1)-x^(-4h)] dx
   = -16 h^2 (2h-1)/(4h-1).
```

Consequently M=2h+G M1+O(G^2). At h=3/4:

```text
M = 1.5 - 2.25 G + O(G^2),
b2(infinity) = -8 M1 = 18.
```

Only the asymptotic second-order metric coefficient is obtained; we do
not claim to have constructed b2(r) or the area at finite radius.

## Why the scalar frequency differs

For an actual normalized KG eigenmode the Killing matter energy is

```text
E = 2pi integral r sqrt(a/b) rho dr = omega.
sqrt(a/b) = 1+G l1+..., l1=(a1-b1)/(2F)=-8h F^(-2h).
omega1 = M1 + 2pi integral r l1 rho0 dr.
```

The last integral independently equals M1. This explains, in this model,
the factor two between the frequency and ADM shifts. It is not a rule
assumed to compute the mass, nor asserted for arbitrary states or fields.
The distinction is a consequence of the different redshift weights and
normalization, not evidence for an extra force.

## Published comparison and scope

[Belin and Colin-Ellerin, 2107.07516v3](https://arxiv.org/abs/2107.07516v3),
equations (3.10),(3.13),(3.32),(3.36), provides the comparison. The mass
formula agrees after 1/c=2G/3. Section 3.3's additional mass-counterterm
freedom is held fixed at zero here. This is a reproduction, not novelty.

The derivation assumes the specified normal-ordered semiclassical stress
and a differentiable normalized mode branch. It does not add gravitational
fluctuations, vacuum polarization in a different renormalization scheme,
or interacting-state entropy. The
[next-order ledger](holographic_next_order_ledger_20261001.md) remains open.

## Numerical challenge

The implementation integrates the mass coefficient directly, the
redshift term separately, and the previous radial frequency expression.
Tests also differentiate a KG-normalized trial family on the perturbed
metric with different arbitrary frequency tangents. These trial families
are not exact eigenmodes or self-consistent finite-G solutions. Their
common first derivative checks the normalization cancellation; no finite-G
prediction is taken from them. Quadrature estimates and finite differences
are numerical diagnostics, not certified interval enclosures.

### Preserved numerical edge failure

An independent agent found, and the parent reproduced, a slow-tail
failure at h=0.500001: direct infinite-radius quadrature returned
M0=0.0011337492061077527 instead of 1.000002, with a maximum-subdivision
warning and an error estimate about 3.2588e-5. The five frozen benchmark
rows were unaffected. The original `report.json` is retained.

The corrected `report-v2.json` uses u=(2h-1)log(1+r^2) for this integral:
`2pi r rho0 dr = 2h exp(-u) du`. Integration warnings now raise errors,
and individual mass evaluations check normalization and the analytic
coefficient. The new test includes h=0.500001 and verifies warning
handling. This improves numerical reliability; it does not turn an
adaptive error estimate into a rigorous certificate or validate every
floating-point h in the analytic domain.
