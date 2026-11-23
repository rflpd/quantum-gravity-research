# Radial kernel product integration

2026-10-24. This protocol is frozen while the rect-v2 four-case diagnostic
is running, before inspecting its radial-order comparison. It changes only
the numerical radial integration of the saved finite-window mean response.
The original script, arrays and reports remain frozen. The previous goal
turn made progress by recovering the completed preflight and verifying its
207 recorded hashes; the current turn evaluates the qualified finite target.

For each existing radial panel interpolate every spatial stress component
at its n Gauss-Legendre nodes with a polynomial of degree at most n-1.
Retain the window, both reflected legs, all source modes and the spatial
measure hx*hy. Let ell_i be its nodal cardinal polynomial. Construct

```
M_ij = integral dz dt ell_i(z) K(z,t) ell_j(t),
K(z,t) = min(z,t)/max(z,t).
```

For disjoint panels with i on the lower panel, this factors into
`integral z ell_i(z) dz * integral ell_j(t)/t dt`.
On one panel [a,b], split the two triangles:

```
F_i(t) = integral_a^t z ell_i(z) dz,
M_ij = integral_a^b [ell_j(t) F_i(t) + ell_i(t) F_j(t)]/t dt.
```

The diagonal has measure zero. Integrate the inner polynomial using its
Legendre antiderivative and the remaining smooth one-dimensional expression
with Gauss rules of orders32/48. At a=0, F_i(t)/t is polynomial and finite;
there is no singular endpoint evaluation. This rule integrates the cusp
instead of replacing it with the sampled product w_i w_j K(z_i,z_j).

The radial contribution is `-kappa sum M_ij integral A_i:P B_j d2X`.
The moment integral `integral z ell_i dz = w_i z_i` is unchanged because
the original Gauss rule exactly integrates that interpolating polynomial
times z. Therefore reuse each original boundary contribution unchanged;
this is the same finite-window functional applied to the interpolants.

Before processing actual stress arrays require: symmetry, scalar-matrix
positive semidefiniteness up to roundoff, moment identity, 32/48 construction
agreement, and exact polynomial controls. For monomials on [0,Z],

```
integral dz dt K(z,t) z^r t^s
 = Z^(r+s+2)/(r+s+2) * [1/(r+2)+1/(s+2)].
```

Test powers (0,0),(0,1),(1,1),(2,3),(7,6) for orders8/12. Require normalized
errors below5e-12, moment and symmetry below1e-12, construction changes
below1e-11, and minimum scalar eigenvalue >= -1e-12 times matrix norm.
Retain the ordinary sampled rule as a distinct comparator, not a failure
to be overwritten. A separate smooth nonpolynomial control evaluates the
finite-Z kernel integral by adaptive triangular quadrature.

After the original integration terminates, verify its inputs/array hashes,
then process all four cases. Record original and product-integrated radial
pieces, unchanged boundary pieces, completed sums, n8/n12 differences,
period32/48 differences, and padding32/48/64 differences. Do not select a
preferred number before inspecting those comparisons. These differences
are diagnostics, not certified errors or a continuum extrapolation.

An independent model review is requested for the formula, scalar positivity
and interpolation error. Source-center quadrature, Fourier/image/mesh errors,
radial/spatial omissions, regulator changes and the physical modular entropy
ledger remain separate. No novel physical prediction follows from this rule.
