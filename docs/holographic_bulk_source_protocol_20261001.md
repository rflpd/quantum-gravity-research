# Smooth double trace source preparation protocol

October 1, 2026. Frozen before numerical source comparisons. This batch
advances the physical state dictionary under the active bulk reconstruction
goal; it does not evaluate a gravitational exchange diagram.

## Model and source

Work at G=0 with the real scalar in global AdS3, radius 1, physical
Delta=3/2 and standard reflecting quantization. Normalize the boundary
operator by G_cyl(T,phi)=[2(cosh T-cos phi)]^(-Delta). Define the leading
generalized-free composite T2=:O^2:/sqrt(2), with its vacuum expectation
subtracted. Its two-point function is G_cyl^2. This fixes OUR source
normalization, which must be converted explicitly if the published
O^(2) convention differs. No interacting composite renormalization is implied.

Use Euclidean cylinder action perturbation lambda integral d tau d phi J T2,
with tau<0 and J(tau,phi)=j(tau)/(2pi). Set a=1, gap=1/2 and

```text
j(tau)=exp(-a s-1/s), s=-tau-gap>0;
j(tau)=0 for tau>=-gap.
```

This profile and all its derivatives vanish at the support edge and it
decays toward the Euclidean past. Its first-order ket has a minus sign
from exp(-lambda integral J T2). The bra uses the reflected conjugate source.
The source is angularly uniform and separated from the preparation slice.

## Predictions

Label one-particle modes by p,q>=0, with omega=Delta+p+q, ell=p-q and
c_pq^2=(Delta)_p(Delta)_q/(p!q!). The normalized source tangent is

```text
|psi(lambda)>=|0>+(lambda/2) sum_ab K_ab a_a^dagger a_b^dagger|0>+O(lambda^2),
K_ab=-sqrt(2) c_a c_b M(omega_a+omega_b) delta_(ell_a+ell_b,0),
M(E)=2 exp(-E gap) K_1(2sqrt(a+E))/sqrt(a+E).
```

Here K_1 is the modified Bessel function. The norm of the ket derivative
is (1/2) sum_ab |K_ab|^2, including the identical-mode multiplicities.
The source time integral gives the same M as direct quadrature.

For Delta=3/2 the complete norm and its first energy moment reduce to

```text
N=sum_(k>=0) [(k+1)(k+2)/2]^2 M(3+2k)^2,
E=sum_(k>=0) (3+2k)[(k+1)(k+2)/2]^2 M(3+2k)^2.
```

Compute partial norms through k=4,8,16,32 at 50 decimal digits. Prove a
positive norm tail bound with M(E)<=exp(-E gap)/(a+E); record the bound
separately from floating-point evaluation. The energy moment is diagnostic
unless its own bound is provided. No outward-rounding certificate is claimed.

Independently integrate the reflected source against the angularly averaged
boundary composite two-point function. For T>=2gap its exact angular average is
F(T)=exp(-3T)(1+4x+x^2)/(1-x)^5, x=exp(-2T). Use tensor Gauss-Legendre
rules of orders 64,96,128 on s1,s2 in [0,10]. Require finest relative norm
agreement and last-grid relative change <1e-8. Bound the omitted domain
using F(T)<=C exp(-3T), C=(1+4x0+x0^2)/(1-x0)^5, x0=exp(-4gap).
The domain tail bound is 2 C exp(-6gap) exp(-(a+3)10)/(a+3)^2.
Finite-grid convergence is not a certified quadrature-error enclosure.

Compare M(E) by Bessel formula and independent positive real integration
at E=3,5,7,11,25 to relative error <1e-35. Check boundary angular averaging
by direct phi quadrature at T=1,1.5,2 to relative error <1e-35.

## Independent mode normalization

Use radial coordinate chi with ds^2=sec^2(chi)(-dt^2+dchi^2+sin^2(chi)dphi^2).
For n=min(p,q), l=|p-q|, choose mode radial function

```text
f_nl=(-1)^n N_nl sin(chi)^l cos(chi)^Delta
      P_n^(l,Delta-1)(cos(2chi)),
N_nl^2=n! Gamma(n+l+Delta)/(2pi Gamma(n+l+1)Gamma(n+Delta)).
```

Check its Klein-Gordon norm by direct radial quadrature at (n,l)=
(0,0),(1,0),(0,1),(1,2),(2,0). Check sqrt(2pi) times its analytic boundary
limit against c_(n+l,n). Require both errors <1e-35 at 50 digits.
The sign convention makes boundary amplitudes positive; field phases cannot
be independently changed in the source kernel and bulk modes.

## Range and negative controls

For any local source for this derivative-free T2, K_ab/(c_a c_b) depends
only on total energy and total angular momentum. Test the equal-energy,
spin-zero pairs ((0,0),(2,2)) and ((1,1),(1,1)). Their stripped kernels
must agree. Deliberately changing one pair alone violates this constraint.
This is a restriction on the source-to-GLOBAL-pair map, not a proof that
the target reduced tangent is inaccessible by every possible purification.
Allowing bilocal sources or additional derivative operators changes the map.

Check the pair factor by enumerating ordered and normalized unordered Fock
pairs in the shells k=0..4. Omitting the identical-particle normalization
must fail a fixed control. A source restricted to even two-particle tangent
is not the affine vacuum/one-particle mixture: their first global energy
derivatives differ. This does not alone decide a single-interval reduction.

## Gates

Preserve an exclusive-create report with code, protocol, argument and source
receipt hashes. Verify it and run focused tests before updating research
state. Leave continuum reduced-tangent matching, physical order-G correction,
selected-diagram reproduction and new-physics flags false. A finite-norm
leading ket is not a construction of the full interacting Euclidean path
integral or a proof of absence of composite-source contact counterterms.
