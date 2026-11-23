# Next exterior step: integrate the leading multipole and bound its remainder

2026-10-24. Parent derivation for independent challenge. **Not yet separately
reviewed or an adopted tail correction.** The scaled nonperiodic pilot now
supports its leading normalization at sampled large z; that does not prove
the remainder bounds or an integrated error certificate.

Keep the fixed4/6 spatial window. Put alpha=1/sqrt(2pi),
m_b=integral f_b(Y)d2Y and M2=sum_b j_b m_b^2. The true normalized radial
profile has integral s tau(s)ds=1. At fixed X and large z,

```
q_b=alpha m_b/z^2+O(z^-4),
A_ij(z,X)=a0 delta_ij/z^5+O(z^-7),
a0=3sqrt(2) M2/(8pi).
```

This is an expansion at fixed spatial window, not uniform over the plane.
The polar pilot's a0 is .0052227399376161155 for its fixed source8/cap
quadrature. The actual m_b and profile normalization still require their
own numerical error treatment.

## Candidate uniform fixed-window remainder

Let R=Rc, a=z-R, and
mu2_b(X)=integral |X-Y|^2 f_b(Y)d2Y. For |X|<=Rwin,
mu2_b(X)<= (Rwin+|b|)^2+2ell^2 follows from f_b<=the normalized Gaussian.
One can keep sharper center-specific moments. The polar representation,
|1-J0(u)|<=u^2/4, and
sinh(ps)/(ps)-1 <= p^2 s^2 exp(ps)/6 suggest

```
q0=alpha m_b/z^2,             u0=-2alpha m_b/z^3,
e0=alpha [m_b R^2+(3/2)mu2_b]/a^4 >= |q_b-q0|,
e1=4alpha [m_b R^2+(3/2)mu2_b]/a^5 >= |q_b,z-u0|,

v=3alpha sqrt(m_b mu2_b)/a^4 >= |grad q_b|,
h=12alpha sqrt(m_b mu2_b)/a^5 >= |grad q_b,z|,
H=6alpha m_b/a^4 >= |Hessian q_b|_F.
```

The v,h estimates use |J1(u)|<=|u|/2 and
integral |X-Y| f_b <= sqrt(m_b mu2_b). No compact support of the
Gaussian or positive-mass assumption for individual orthogonal modes
is introduced. Work in the original positive center sum.

Using the reviewed pointwise stress decomposition, a proposed Frobenius
envelope for A_b-a0_b I/z^5 is

```
r_b(z)=z v^2 + z(2|u0|e1+e1^2)
        +q0 e1+|u0|e0+e0 e1 +(2q0 e0+e0^2)/(2z).
```

For its spatial derivative, the leading multipole is constant in X, so
the reviewed derivative inequality gives

```
d_b(z)=2z v H+2z(|u0|+e1)h+(|u0|+e1)v
                         +(q0+e0)h+(q0+e0)v/z.
```

Sum with j_b. Both are O(z^-7) for a fixed window. Thus the masked
moment-gradient remainder should have an O(Z^-5) bound via
|kappa| integral_Z^infinity z[c0 sum j_b d_b+c1 sum j_b r_b]dz.
All displayed constants, Bessel inequalities, branch/domain assumptions
and tensor factors need an independent challenge before implementation.
These estimates do not certify the retained interior fields.

## Exact finite-window functional of the proposed leading term

For the already retained Q=chi kappa integral_0^Z z P A_minus dz and its
reflected partner, let tau0=kappa a0/(3Z^3). The leading added moments on
both caps are tau0 chi I. If the exterior stress were exactly a0 I/z^5,
the additional radial volume would be

```
delta V_mono =
 -2a0/(5Z^5) integral chi tr(Q) d2X
 -kappa a0^2 ||chi||_2^2/(10Z^8).
```

Here the tail-tail scalar integral of K z^-5 t^-5 equals Z^-8/20;
the tensor contraction I:I contributes2. Reflection and the radial mask
make the two mixed terms equal. This is a functional identity for that
model tail, not an assertion that the true tail equals it.

Define the real overlap

```
I_Qchi = integral d2p/(2pi)^2 p^2 conjugate(Pi:Qhat) chihat
       = integral [-Qxx chi_yy+2Qxy chi_xy-Qyy chi_xx] d2X.
```

The real-space form is supported only in the mask's transition annulus.
The leading added conformal-boundary form is

```
delta C_mono = tau0 I_Qchi/kappa
                    +tau0^2 ||grad chi||_2^2/(2kappa)
             = a0 I_Qchi/(3Z^3)
                    +kappa a0^2 ||grad chi||_2^2/(18Z^6).
```

This uses Pi:I=1 for nonzero momentum, the original Fourier measure,
and equality of the two reflected overlaps. The p=0 contribution is zero.
Do not identify this conformal-boundary completion with the QES charge.

Unlike the coarse bound using the entire retained gradient norm, this
overlap keeps the actual tensor structure and spatial location. The
retained norm D4 is about2.79, while the reflected boundary pairing is only
about-7.38e-6. Such norm bounds discard substantial correlation information.
Whether this subtraction is numerically useful must be tested, not assumed.

## Next bounded experiment

First independently review this derivation. Then calculate the two retained
overlaps and compare spectral I_Qchi to the analytic-window-Hessian form.
Apply the leading correction only together with a quantified remainder.
Use the scaled polar representation for a finite intermediate radial
range, with a controlled spatial representation; do not evaluate every
fine-grid point blindly. Source-center convergence, interior error,
spatial exhaustion, contact renormalization and the physical modular
volume/surface remain separate requirements.
