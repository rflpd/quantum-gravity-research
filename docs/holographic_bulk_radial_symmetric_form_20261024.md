# Symmetric radial form for the fixed-regulator Euclidean response

2026-10-24. Derivation and finite-control protocol. This reduction is
conditional on the separately reviewed Hilbert construction and conformal
boundary formula. It is not a physical modular-contour identification.

Write A(z,X)=T_spatial(z,X), P(A)=delta tr(A)-A for spatial 2x2 tensors,
and kappa=8pi G. P is self-adjoint and P^2=1. The radial moments are

```
Q = kappa integral_0^infinity t P(A(t)) dt,
R2 = -kappa integral_0^infinity P(A(t))/t dt.
```

For p>0 rotate the plane so p points along x. The sourced constraints give
t0=-(tr R2+p^2 Qyy/2)/kappa and
u=(-ip R2yy,ip R2xy)/kappa. Insert these and
sigma=Qyy/2, epsilon=(i(Qxx-Qyy)/(2p),iQxy/p) into the boundary pairing.
With conjugation on the first source, its complete value is

```
beta12 = [conjugate(R2_1):P(Q2)
          +(p^2/2)conjugate(Q1_yy)Q2_yy]/kappa.
```

The first term is generally not symmetric by itself. The bare radial volume is

```
kappa integral d2X dz dt theta(t-z)(t/z-z/t)
                      conjugate(A1(z)):P(A2(t)).
```

Substituting the R2 and Q moments into the first boundary term subtracts
kappa integral (t/z) conjugate(A1(z)):P(A2(t)) over the full radial square.
Splitting that square at t=z therefore gives the symmetric completed form

```
B(T1,T2) = -kappa integral d2X dz dt [min(z,t)/max(z,t)]
                         conjugate(A1(z,X)):P(A2(t,X))
           + (1/(2kappa)) integral d2p/(2pi)^2
                         p^2 conjugate(Q1_perp(p)) Q2_perp(p),
Q_perp = (delta_ij-p_i p_j/p^2) Q_ij.
```

Here perp denotes a transverse spatial contraction, not the full bulk
transverse-traceless projection. There is no independent zero-momentum
delta function; the weighted Fourier multiplier has a harmless measure-zero
value at p=0. The last term is the conformal-boundary completion, not a
QES surface charge. Its nonlocal spatial projection must be retained.

The original source estimates give ||A(z)||_L2_X=O(z) near zero and
O(z^-4) at large z. Cauchy-Schwarz and min/max then make the double radial
integral absolutely convergent: on 0<z<t<1 the bound is O(z^2), on
1<z<t it is O(z^-3 t^-5), and the mixed region is also integrable.
The Fourier term requires Q in H1, supplied only if the radial-domain
argument is accepted. These statements are at fixed preparation regulators.

Although only spatial stress appears explicitly, the preparation has not
been deleted. Its normal components enter the constraints and boundary
completion. This representation is invalid for the nonconserved bare bulk
stress by itself. It does not remove preparation variations in C2 or any
quantum counterterm, and it does not justify replacing the original state.

## Computational consequence and frozen checks

In u=log z the radial kernel is exp(-|u-v|). A quadrature implementation
can use two cumulative sums rather than a full double radial array. For
ordered z_i with radial weights w_i,

```
Y_i = (1/z_i) sum_{j<=i} w_j z_j A_j
      + z_i sum_{j>i} w_j A_j/z_j,
B_radial = -kappa sum_i w_i conjugate(A1_i):P(Y2_i).
```

This reduces radial summation from quadratic to linear work at each spatial
point. It does not yet bound the cost/error of producing those stresses
or of the transverse Fourier term, and no end-to-end speedup is claimed.

Before any actual-source integrated production, check the formula exactly
on both already defined analytic families. For the conformal family the
spatial stress is z exp(-az)(M0+z M1)/kappa with
M0=diag(-4a,-4a), M1=diag(a^2,a^2-p^2). For the anisotropic family,
M0=-a^3 Q/2, M1=0. Integrate each radial triangle by elementary exponential
moments. The symmetric form must reproduce both previous closed B_ab
expressions with an exactly zero symbolic residual; no target fitting.

Independently test the cumulative algorithm against a direct dense min/max
matrix on sorted log-spaced z in [1e-3,1e3], sizes17 and128, eight spatial
columns of complex symmetric 2x2 test tensors, random seed724 and positive
nonuniform weights. These are algorithm tests, not physical sources.
Require relative array and pairing discrepancies below1e-12 and a Hermitian
reciprocity check below1e-12. Keep the zero-mode and normalization conventions
of the previous protocols. Freeze hashes and write exclusively to
data/derived/holographic-bulk-radial-symmetric-v1. Any failed check stays
failed; passing does not constitute the full original-source amplitude.
