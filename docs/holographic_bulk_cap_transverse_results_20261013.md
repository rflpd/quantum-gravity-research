# Whole-horizon absolute control of the scalar lifting component

## Uniform denominator

Retain the preceding actual interval ray and its fixed affine parameter.
Writing z0=R*sech(Y), x0=R*tanh(Y), the scalar leg is

```text
K=z0^(3/2)*(A+p*B)^(-3/2)/sqrt(2*pi)
A=R^2-2*x0*u_x+u_x^2+u_y^2
B=u_x^2+u_y^2-R^2-2i*R*u_y.
```

On the ket cap u_y<=-d/2, A>=d^2/4, Re B>=-R^2, Im B>=R*d.
Choose p_star=min(1,d^2/(8R^2)) and

```text
c=min(d^2/[8*(1+p_star)], R*d*p_star/(1+p_star)) > 0.
```

For p<=p_star the real part of A+pB is at least d^2/8. For larger
p its imaginary part is at least R*d*p. These give the global bound

```text
|A+p*B| >= c*(1+p), all Y, p>=0 and supported u.
```

The ket branch starts positive at p=0 and remains in the upper half
plane; the bra is its conjugate. No constant in this bound depends on Y.

## Uniform smoothing difference

For each fixed j, in particular 0,1,2, differentiate the rational power
and include up to two source derivatives. Derivatives of A+pB are
bounded by polynomials in u times (1+p); the added inverse denominator
compensates that factor. Derivatives of B are polynomial. Smooth bounded
filter derivatives give

```text
|partial_u^alpha partial_p^j(chi*K)|
 <= C_j*z0^(3/2)*(1+p)^(-3/2-j)*(1+|u|)^N_j, |alpha|<=2.
```

This applies to the global smooth zero extension of the filtered kernel.
The existing filter is flat where it joins zero; multiplying an
undefined excluded kernel by zero is not the definition. At bounded
source centers b with b_y<=-d, chi(b)=1. Gaussian Taylor expansion on
the zero extension has zero linear expectation and a remainder bounded
by

```text
ell^2 * E[|Z|^2*(1+|b|+ell0*|Z|)^N_j], Z standard Gaussian.
```

This is finite uniformly for ell<=ell0. Thus

```text
|partial_p^j(L_ell,b-K_b)|
 <= C_j*ell^2*z0^(3/2)*(1+p)^(-3/2-j).
```

The same argument without subtraction bounds each individual leg.
Leibniz applied to (L_ell-K)*(L_ell+K), and finite absolute source mass,
then proves for psi=pi*G*(S_0-S_ell)

```text
|psi''(p,Y)| <= C*G*ell^2*R^3*sech(Y)^3*(1+p)^(-5).
```

This closes the absolute-rate gap left by the fixed-Y endpoint argument.
It is not a fitted exponent and does not assume positivity of the
complex same-cap bilinears.

## Whole-horizon norm

The induced transverse metric is g_YY=1, and g_pY=g_pp=0. Hence dY
is cross-section length and dp is the chosen affine measure. Their
product is NOT the volume form of a nondegenerate induced null metric.
Since h_sc,pp=-2psi'',

```text
integral_R dY integral_0^infinity dp |h_sc,pp|
 <= 2*C*G*ell^2*R^3 * (pi/2) * (1/4)
 = pi*C*G*R^3*ell^2/4.
```

This justifies Fubini, removal of affine and transverse truncations, and
the zero-heat limit for this affine component, including pairing against
bounded weights. It does not control unbounded or derivative-valued
surface kernels without additional estimates. No transverse derivative
norm or full tensor inverse is established.

The signed integrated endpoint can consequently be written

```text
integral dY dp h_sc,pp = integral dY 2psi'(0,Y).
```

For numerical quadrature put u=tanh(Y). After removing z0^3 from the
endpoint, the weight is R^3*sqrt(1-u^2), treated with second-kind
Gauss-Chebyshev quadrature. This numerical signed integral is not a
measurement of the absolute norm proved above.

## Internal review and next physical gate

Kant (01a135f5-0c24-7b13-afc9-16304561825e) independently challenged
the denominator, branch, global Taylor step, Gaussian moments, product
estimate and measure without editing. The review accepted the bound,
stressing smooth zero extension and the affine-measure qualification.
This is internal review, not external validation or established novelty.

Stop repeating scalar-component convergence checks. The remaining
physical work is the conserved traceless metric response with the actual
boundary/state prescription, plus the nonproper lifting's boundary and
surface accounting. This norm bound alone does not compute the actual
QES displacement, selected modular-Witten surface pairing, matter term
or full entropy. It must not be used to discard a singularly weighted
contribution without checking that weight against this bound.

## Numerical consistency and reproduction

At ell=.04,.02,.01 and G=1, the signed whole-horizon integrals are
1.2797613826135978e-5, 2.9523724977296164e-6 and
7.215502259078186e-7. Maximum transverse quadrature refinement is
4.636e-8 relative; source refinement 3.420e-6; heat refinement 5.579e-8.
The normalized endpoint changes sign between Y=0 and Y=2, reinforcing
why signed numerical values are not absolute-norm evidence. Four
protocol gates and three focused tests pass.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_transverse.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_transverse.py
```

Report: data/derived/holographic-bulk-cap-transverse-v1/report.json
SHA256 69c42ddafb2d9ee8ec10637fcc7930def5510970479729b7cebd75693897358f.
Full replay matches including six input hashes. No post-run threshold
changes or failed production gate occurred. All jobs are terminal.
