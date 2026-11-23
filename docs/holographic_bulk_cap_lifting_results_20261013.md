# Leading boundary lifting of the cap scalar response

## Construction

The preceding boundary obstruction can be removed at the level of a
particular metric representative, without changing its bulk Einstein
source. With psi=pi*G*(S_0-S_ell), define

```text
xi^a=-nabla^a psi
h_sc,ab=2*psi*g_ab-2*nabla_a nabla_b psi
       =-2*(Hess_ab-g_ab)psi.
```

The added term is exactly Lie_xi g. On an Einstein background its
linearized Einstein response vanishes by covariance. The direct
connection-variation check gives

```text
E[2psi*g]=-Hess psi+g Box psi-2g psi
E[h_sc]=E[2psi*g]
tr h_sc=-2(Box-3)psi=-8*pi*G*tr T_ell.
```

Consequently the conserved traceless remainder source derived in the
constraint result is UNCHANGED by this lifting. This differs from the
earlier scalar-homogeneous subtraction, which did change that source.
The lifted scalar metric itself is not TT. Its local C^k norm is
O(ell^2) using the previously established C^(k+2) bound on psi.

## Source-boundary expansion

For fixed ell, each cap profile f is smooth and rapidly decreasing.
The Fourier representation P_z*f=exp(-z|D|)f gives a boundary expansion
with controlled tangential derivatives and at least two radial
derivatives. Hence S_ell=z F_ell+z^2 G_ell+O(z^3). The unsmoothed
source obeys its retained expansion with roots -1 and 3 and first
resonance z^3 log z. Therefore the actual psi has the form

```text
psi=A(X)/z+z B(X)+z^2 C(X)+z^3 log(z)D(X)+O(z^3)
A=-pi*G*sqrt(2)*J(X)/4.
```

There is no constant-in-z term or log(z)/z term. These exclusions and
derivative control are substantive; a pointwise asymptotic alone is
insufficient. The regular z^3 coefficient does not affect the leading
limits below. With H=Hess-g,

```text
H_zz psi=psi_zz+psi_z/z-psi/z^2
H_zi psi=partial_i(psi_z+psi/z)
H_ij psi=partial_i partial_j psi-delta_ij*(psi_z/z+psi/z^2).
```

The A/z pole cancels in normal and mixed components and leaves only
its tangential Hessian divided by z. Symbolic leading coefficients are

```text
z*h_sc,ij -> -2*partial_i partial_j A+4*B*delta_ij
h_sc,zi -> -4*partial_i B
h_sc,zz = -6*C+O(z log z).
```

Thus z^2*h_sc,ab tends to zero in all components. The unwanted z^-3
term of the conformal representative is gone. A remaining O(z^-1)
source-supported tangential term is allowed by this leading test,
but its required coefficient and boundary momentum are NOT established.
Negative controls confirm that a constant scalar term would change the
leading induced metric, and log(z)/z would restore a z^-3 term. A
z*log(z) term, if present in a different problem, would still pass the
leading rescaled limit but weaken the strict O(z^-1) falloff.

## Not a proper gauge equivalence

The vector has

```text
xi^z -> A(X), xi^i=-z*partial_i A+o(z).
```

On source support it is not tangent to the fixed conformal boundary.
For our actual source at G=1, A at (0,-.5),(.1,-.5) is
-0.0033579713608506236 and -0.0033511875789951984. This cannot be
discarded as a boundary-trivial gauge vector. At a finite cutoff its
normal displacement must be included in boundary/surface/reference
variations. The relative displacement scales as perturbation amplitude
times A/z, so exponentiating a finite-amplitude coordinate change and
taking z to zero is not justified by this linear construction.

Accordingly this result supplies a useful local representative with
the leading boundary obstruction removed, not physical equivalence of
two regulated entropy prescriptions. Surface charges and the anchored
boundary problem remain to be calculated. A homogeneous-leading tensor
correction is no longer ruled out by the old z^-3 coefficient alone;
its full boundary domain, gauge and state still require justification.

## Evidence and failure record

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_lifting.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_lifting.py
```

Six symbolic gates, full replay with four input hashes, and two focused
tests pass. All command sessions finished. Report:
data/derived/holographic-bulk-cap-lifting-v1/report.json
SHA256 5d7ff399df0c3c26dacee9b9ddd567dacac0140f63b2e8a9dc3dc4b39a6cd057.

The first production run failed before writing a report because SymPy's
limit collector does not support multivariable derivative atoms. A
premature replay attempt encountered the same failure. The original
script is preserved as script.sympy-limit-failure.py in the output
directory. The fix replaces only z-independent function/derivative
atoms with temporary scalar symbols while taking the radial limit,
then restores them. No equations, limits or gates were weakened.

Chandrasekhar (01a135eb-daec-7f02-bcc6-d834eb525aea) independently
reviewed the component expansions and source regularity without editing.
The review confirmed the leading cancellation, required derivative
control and the absence of a constant term, and stressed that the
vector is not proper gauge. This is internal, not external, review.

Next use the completed representative to formulate the tensor inverse
with the full induced data and track the boundary displacement terms.
The actual modular-Witten metric/surface prescription is still open;
no entropy, novelty or physical discovery is claimed.
