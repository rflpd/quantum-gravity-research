# Static scalar frequency from the radial equation

Date: 2026-10-01. Independent route to a published coefficient, using
published first-order geometry as input. This is not a new prediction,
an independently solved Einstein metric, or a generalized-entropy result.
The [ledger and gate](holographic_next_order_ledger_20261001.md) were written
before running this benchmark.

## Derivation

For the static diagnostic choose ds^2=-A dt^2+B dr^2+r^2 dphi^2,
angular momentum zero, f0=(1+r^2)^(-h), omega0=2h, m^2=4h(h-1).
The first-order metric is the input from equation (3.13) of
[2107.07516v3](https://arxiv.org/abs/2107.07516v3). Put F=1+r^2:

```text
A = F - 16 h G + O(G^2),
B = F^(-1) [1 + (16 h G/F)(1-F^(1-2h))] + O(G^2).
```

Separate the Klein-Gordon equation as phi=e^(-i omega t) f(r):

```text
-(p f')' + q f = omega^2 w f,
p=r sqrt(A/B), q=m^2 r sqrt(A B), w=r sqrt(B/A).
```

Regularity at the origin and the standard normalizable boundary branch
remove integration-by-parts endpoint terms. Restrict to h>1/2; logarithmic
BF-bound and alternative-quantization cases are not covered. Writing
p=p0+G p1 and similarly for q,w gives

```text
p1 = -8 h r (2-F^(1-2h)),
q1 = -8 h m^2 r F^(-2h),
w1 = 8 h r F^(-2) (2-F^(1-2h)).

d(omega^2)/dG = N/I,
N = integral_0^infinity [p1 (f0')^2 + q1 f0^2 - omega0^2 w1 f0^2] dr,
I = integral_0^infinity (r/F) f0^2 dr = 1/(4h).
```

The first-order variation of f cancels by self-adjointness and the
unperturbed eigenvalue equation. The normalization of f0 also cancels.
Changing variable x=F in N reduces the combined integrand to

```text
N = integral_1^infinity [-32 h^3 x^(-2h-1) + 16 h^2 x^(-4h)] dx
  = -16 h^2 + 16 h^2/(4h-1).
d omega/dG = N/(2 omega0 I) = -32 h^2 (2h-1)/(4h-1).
```

This recovers the cited mode shift without fitting a coefficient or
importing the published corrected wavefunction. The radial quadratures
in the script keep the three numerator terms separate, so their
cancellation and the radial normalization are visible.

## What is independently checked

Five h values, 0.6, 0.75, 1, 1.25 and 2, reproduce the reference coefficient.
At h=3/4, omega=1.5-4.5 G+O(G^2). This is the scalar mode frequency, not
the total ADM energy. The paper's ADM coefficient is -2.25, which is
recorded as a cited comparator only; the first-order radial calculation
does not independently derive it. A finite bare-mass counterterm would
change the frequency result. No physical G value is inferred from data.

An additional test integrates the Rayleigh quotient using A,B directly
at positive and negative small G, keeping f0 fixed, and differentiates
the quotient. Its first variation is valid by stationarity; its finite-G
value is not the exact mode eigenvalue or an exact backreacted spacetime.
The tests do not establish full interacting/gravitational corrections.

## Numerical limitation and preserved failure

The first finite-difference test used quadrature tolerances 1e-12 and
step 1e-6. At h=0.6 it gave relative error 2.578360325244944e-8,
just outside its unchanged 2e-8 test tolerance. Step-size checks gave
errors -8.8054e-10, -2.5652e-10 and 6.8794e-10 at steps 4e-6,
2e-6 and 5e-7 respectively. This isolated excursion was consistent with
quadrature noise amplified by subtraction, not a stable physics offset.

Tightening the quadrature to 5e-14, without changing the production
formula or the assertion tolerance, gave 7.2167e-10 and 3.5063e-10
at the two tested steps 2e-6 and 1e-6. Both are now checked. This is an
empirical numerical diagnosis, not rigorous interval arithmetic.
The production report retains quadrature error estimates, explicitly
not certified enclosures. Replay compares numerical values with declared
tolerances, rather than demanding bitwise floating-point identity.
