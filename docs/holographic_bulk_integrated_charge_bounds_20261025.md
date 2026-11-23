# Bounds for the original integrated initial matter charge

2026-10-25, interval7. Parent supplement to the
[modular-charge candidate](holographic_bulk_integrated_modular_charge_20261025.md).
This proves regularity of its explicit Euclidean-prepared stress and
geometric integrated-charge candidate. Identification with the full
modular limit still requires that note's weak-state/generator domain.
It is not a bound on every separately shifted Wightman factor or on
the complete gravitational RT current.

## 1. Direct original-source representation near the real initial slice

Use the original positive radial weight tau(r)=-w'(r), r<=R_c=.4,
heat width ell=.16 and capped Gaussian f_c(x',y'). The cap enforces
|y'|>=d=tanh(.25)/2. The original Cayley centers obey
|c|<=coth(.25); the compact cylinder measure has finite total variation.
The saved source_grid(8,16) has those same bounds. Gaussian moments are
therefore bounded uniformly in the original center label; no finite
spatial box or different Gaussian is introduced.

At this fixed AdS3 background, the minimal m^2=-3/4 scalar Green
function is the flat Dirichlet image kernel with its two conformal
factors. This does not conformally improve its metric stress variation.
For N0=sqrt(2pi), the actual source field is

```text
L_c(z,x,t)=N0 sqrt(z)/(4pi) integral_0^Rc dr tau(r)
   integral dx' dy' f_c(x',y') [1/r_- -1/r_+],
r_+/-^2=(x-x')^2+(y'-it)^2+(z+/-r)^2.                   (B1)
```

The analytic roots are the positive Euclidean roots at t=0. The source
gap gives a common complex neighborhood of t=0, for example |t|<d/2,
without a direct source singularity for any real z,x. It permits the
finite derivatives used below under these source integrals. The radial
normalization gives integral r tau(r) dr=integral w(r)dr=1; all higher
radial moments are finite. The tail of f_c is Gaussian, although its
support in y' is restricted to its own original cap.

For z<d/2 the odd image difference can be expanded with uniform
derivative bounds, yielding

```text
L_c=z^(3/2) l_c(x,t)+O(z^(7/2)),
l_c(x,t)=N0/(2pi) integral dr r tau(r) integral dx' dy' f_c
          [(x-x')^2+(y'-it)^2+r^2]^(-3/2).               (B2)
```

The uniformity concerns any fixed finite set of initial derivatives;
there is no assertion of a uniform bound at arbitrarily large real t.
Both reflected banks use their same analytic continuation. A real
time derivative is i times the Euclidean observation-y derivative.

## 2. Boundary powers of the integrated charge

Put A(x,t)=integral dJ(c) l_c(x,t)^2. This is the ordered bilinear
square, not |l_c|^2. The full reflected real J supplies its reality
and time parity. The prepared stress tau_J=-sqrt(2)integral J S(L,L)
has, at t=0,

```text
tau_tt=-(3sqrt(2)/4) z A+O(z^3),
tau_xx=+(3sqrt(2)/4) z A+O(z^3),
tau_zz=-(3sqrt(2)/2) z A+O(z^3),
tau_xz=-(3sqrt(2)/4) z^2 A_x+O(z^4),
partial_t tau_tz=-(3sqrt(2)/4) z^2 A_tt+O(z^4).           (B3)
```

These coefficients use Delta=3/2 and m^2=-3/4 in the MINIMAL stress.
In particular the leading tau_tt+tau_xx cancels; keeping their
absolute bounds separately loses a useful power in the momentum.
With f0=(a^2-x^2)/(2a), define the finite initial functions

```text
B_x=integral dJ(c)[l_c,tt l_c,x+l_c,t l_c,tx],
C=integral dJ(c)[l_c,t^2+l_c,x^2].
```

The explicit M6 momentum candidate is

```text
j_mod,z=(3sqrt(2)pi/2) z^3
             [-f0 A_tt+(x A_x+3A)/a]+O(z^5),
j_mod,x=2pi sqrt(2) z^4
             [-f0 B_x+(x C+3A_x/4)/a]+O(z^6).           (B4)
```

The normal density candidate remains zero for the full reflected real
source. Neither statement is applied to an individual c term, a lone
fold graph or the diagnostic cross pair. At a regulator with geometric
or reflection defects, M3's additional term remains.

## 3. Uniform spatial bounds and an actual H2 domain

Let R=sqrt(x^2+z^2). The exact image identity is

```text
1/r_- -1/r_+=4zr/[r_- r_+ (r_-+r_+)].                   (B5)
```

For large R split the source integration into |(x',y')|<R/4 and its
complement, with r<=Rc fixed. In the first region all denominators
are bounded below by a constant times R. In the complement the
Gaussian tail, uniformly over the bounded centers, controls every
fixed polynomial moment; the y gap controls any small denominator.
It follows that L_c=z^(3/2) F_c with uniform initial bounds

```text
|F_c| <= C(1+R)^-3,
|partial_x F_c|+|partial_z F_c| <= C(1+R)^-4,
|partial_t F_c|+|partial_t^2 F_c| <= C(1+R)^-5,
|partial_x partial_t F_c|+|partial_z partial_t F_c|
                                              <= C(1+R)^-6. (B6)
```

For the time derivatives, the first derivative differentiates the
y'-dependent denominator and introduces its integrable source moment;
the second includes a direct denominator derivative of order R^-5.
On bounded R the common gap and bounded source moments absorb the
constant into C. Source integration in c preserves these estimates
because its total variation and the relevant center moments are finite.

Consequently the initial stress obeys

```text
|tau_ab| <= C z(1+R)^-6,
|tau_xz| <= C z^2(1+R)^-7,
|tau_tt+tau_xx| <= C z^3(1+R)^-8,
|partial_t tau_tx| <= C z^3(1+R)^-9,
|partial_t tau_tz| <= C z^2(1+R)^-8.                     (B7)
```

Use the exact identity tau_tt+tau_xx=-sqrt(2)integral J
[(partial_t L)^2+(partial_x L)^2] for the third bound. Combining these
bounds in the FULL tensor Lie derivative M6 gives globally

```text
|j_mod,z| <= C z^3(1+R)^-6,
|j_mod,x| <= C z^4(1+R)^-7.                             (B8)
```

On the complete initial H2 slice gamma=z^-2(dx^2+dz^2), a covector's
L2 norm is exactly integral dx dz (|j_x|^2+|j_z|^2). Equation(B8)
is integrable both at z=0 and at spatial infinity: in polar variables
the far radial integral is bounded by a constant times integral R^-5 dR.
The field is smooth in the interior by (B1). Thus the explicit geometric
candidate j_mod belongs to the complete-H2 L2 one-form space.

This supplies a genuine source input to the already established
shifted Hodge inverse G1=(Delta_Hodge,1+2)^-1. The forced maximal-slice
solution -kappa L G1[j_mod] is mathematically defined on that auxiliary
complete-space domain. The bound does not fix its finite-wedge Poisson,
TT, slicing or physical boundary data. A vector inverse acting on an
L2 source is not by itself the physical gravitational cut.

## 4. The charge itself has a controlled RT trace

On the original geodesic x=a tanh u,z=a sech u, R=a is constant. The
unit outward normal and tangent have components

```text
m=(z^2/a)partial_z+(zx/a)partial_x,
e=-(zx/a)partial_z+(z^2/a)partial_x.
```

Equation(B8) therefore gives

```text
j_mod(m)=O(z^5),
j_mod(e)=O(z^4),
|j_mod|_gamma=O(z^4)                                    (B9)
```

at both conformal endpoints. In the middle of the curve, (B1) is
smooth. Since the induced measure is du and z=a sech u, these traces
are absolutely integrable and square integrable on the whole RT curve.
This is a bound for the original FULL integrated matter-charge
candidate, not just a compact interior test.

It does not supply the trace of G1[j], the metric propagator, the
individual modular fold or the bilinear gravitational current. Nor
does it justify the limiting equality between a finite spectral charge
and this candidate unless M1--M3's common domain argument is supplied.
The source and operator limits cannot be exchanged merely because
the final candidate is smooth. No production run or entropy result
is claimed.
