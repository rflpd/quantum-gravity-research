# Original preparation: a Gaussian tangential source norm

26 October2026. Parent candidate for the unresolved tracefree cap. This
proves an additional INITIAL norm from the actual fixed heat smoothing;
it does not assume real-time propagation in that norm. No radial profile,
cap, source term or reflecting condition is changed.

## 1. Use the actual separable heat/cap factor

The original continuum preparation has, at each center c=(c_x,c_y),

```text
f_c(x,y)=1/(2pi ell^2) exp[-((x-c_x)^2+(y-c_y)^2)/(2ell^2)]
                                  cap_filter(plus/minus y),
ell=.16.                                                   (PT1)
```

The cap filter depends on y only. This is explicit in the original
[continuum source implementation](../scripts/holographic_bulk_continuum_preparation.py),
source() and factors(). The center integral has compact support and finite
total variation. The radial C2 collar remains fixed. Each scalar leg is
linear in f, and the full completed K_E=sqrt(2)S(L,L)-P is bilinear in
the same source, including its differentiated and radial-moment terms.
These operations commute with real x translations. No complex cap mask
or center is introduced.

Let f_(c,s)(x,y)=f_c(x+i s,y), for real s. Direct Gaussian algebra gives

```text
f_(c,s)=exp[s^2/(2ell^2)] exp[-i s(x-c_x)/ell^2] f_c(x,y).
                                                               (PT2)
```

Every fixed finite set of its Schwartz seminorms is bounded by
C(1+|s|)^M exp[s^2/(2ell^2)], uniformly on the original centers.
Only x is shifted; the smooth nonanalytic y cap is kept on real y.

## 2. Repeat the original source bounds with complex inputs

Define X_(2,alpha) by ||K||_X^2=||K||_H2^2+||z^(-alpha)K||_H2^2,
0<=alpha<1, with positive bundle norms. Set the optional spatial moment
weight delta to zero, so this norm and the frame connection commute
with x translations. The prepared-domain D2--D6 proof uses finitely many
Schwartz seminorms of f, scalar Poisson multiplier bounds, and absolute
product estimates. It is valid for complex inputs as well. Applying it
to PT2 in BOTH factors gives

```text
||K_(E,s)||_X(2,alpha)
                  <= C_alpha (1+|s|)^M exp[s^2/ell^2].      (PT3)
```

In particular the lower frame order remains z^2, including P; the squared
radial majorant is z^(1-2alpha). At large z the original z^(-7-2alpha)
majorant remains valid, with the s-dependent constant in PT3. Geometric
derivatives through order two still require only w'' and finitely many
ordinary source derivatives. Infinite radial smoothness is not assumed.

For real translations, K_(E,s) is translation of the completed K_E.
Equivalently, Fourier transformation in x in each bilinear term gives
the imaginary-translation identity: the factors exp(-s k1)exp(-s k2)
combine into exp[-s(k1+k2)]. Hence

```text
hat K_(E,s)(k;y,z)=exp(-s k) hat K_E(k;y,z).                (PT4)
```

This argument defines the complex translation by the original source
integrals; it does not assume an analytic continuation theorem for an
arbitrary metric or evaluate a Lorentzian sourced field in the cap slot.

## 3. Gaussian norm and the exact allowed margin

Let D_x=-i partial_x. Parseval in x, Tonelli and the elementary Gaussian
integral, applied to each weighted geometric derivative, give

```text
int_R ds exp[-s^2/(2sigma)] ||K_(E,s)||_X^2
           =sqrt(2pi sigma) ||exp(sigma D_x^2) K_E||_X^2.   (PT5)
```

The geometric derivative coefficients and z weight depend only on z,
so they commute with the Fourier multiplier. PT3 makes the left side
finite whenever

```text
0<sigma<ell^2/4=.0064.                                   (PT6)
```

This is a proved Gaussian tangential norm for the FULL original source.
It is stronger than every finite ordinary x-Sobolev order. It is not an
inverse-radial weight, a bandlimit or a regulator-uniform statement.
The endpoint sigma=ell^2/4 is not included by this proof.

## 4. Transfer to the same Euclidean inverse and initial data

P_E, its reflecting complete-H3 inverse and trace reversal commute with
x translations. Spectral truncation of exp(sigma D_x^2), followed by the
existing X2-to-Y2 bound, therefore gives for the SAME recombined cap map

```text
||exp(sigma D_x^2) A_E K_E||_Y2,alpha
 <= C_alpha |kappa| ||exp(sigma D_x^2) K_E||_X2,alpha.       (PT7)
```

The value trace, Wick map and normal first jet all commute with x
translations. Taking alpha=1/2 supplies the earlier initial energy
weights as well. The tracefree projection is algebraic and commutes too.
This proves an initial-data property; no Lorentzian evolution estimate
has been inserted into PT7.

## 5. Approximation order is an essential qualification

Nonzero compact-in-x smooth functions cannot have a finite Gaussian
backward-heat norm. Thus the old arbitrary compact source approximants
must NOT be claimed to converge in PT6. A concrete analytic approximation
is available: choose sigma<a<ell^2/4, put J=exp(a D_x^2)K_E, approximate
J by smooth compact J_n in X2,alpha, and define

```text
K_n=exp(-a D_x^2) J_n.
||exp(sigma D_x^2)(K_n-K_E)||_X2,alpha ->0.                (PT8)
```

The heat contraction commutes with geometric derivatives and z weights.
These K_n have Gaussian x tails and compact y,z support; they are not
compact sources. Their ordinary X2 convergence identifies the same
initial cap data via the existing extension. Compact tests and the
original source definition must be matched before a stronger noncompact
evolution limit is claimed. Generic J_n do not preserve conservation;
if a proposed theorem requires that constraint, its approximation must
also preserve it. PT8 alone does not solve that extra requirement.

The remaining question is precise: does the same reflecting tracefree
evolution map this Gaussian-in-x initial range into TD7 or TD8, with the
actual radial behavior and source constraints? Even Gaussian x damping
does not by itself control arbitrary behavior as z tends to zero.

Inputs: [prepared-domain bounds](holographic_bulk_actual_prepared_domain_review_20261025.md),
[original source moments](holographic_bulk_boundary_mode_modular_review_20261024.md),
[recombined cap map](holographic_bulk_assembled_fold_domain_20261026.md),
[remaining propagation criteria](holographic_bulk_tensor_energy_domain_review_20261026.md).
