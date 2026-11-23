# Nonlocal induced-metric response missing from the raw remainder

## Exact radial bridge

Use the newly verified a(0)!=0 DN variation and the interior derivative
expression from the old raw-remainder weak pairing. With Q=r+t,

```
DN_eff = integral exp(-Qs)[2rt*a-a'/z]ds-a0*Q,
G_raw = integral exp(-Qs)a'*(2rt/Q-1/z)ds,
DN_eff-G_raw = a0*(2rt/Q-Q) = -a0*(r^2+t^2)/Q.
```

This follows from integrating the derivative of exp(-Qs)*a(s).
It is independent of the rest of the radial profile and wall position.
The identity concerns the RAW remainder expression, not the complete
Einstein action with all boundaries, growing pieces and reference terms.
Its extension to a0!=0 is precisely why the previous a0=0 result is
insufficient here.

Both induced heat legs combine with the displayed endpoint into the
intrinsic product-family response. Set A=-Delta_g0 on half densities,
delta A_kl=-(r^2+t^2)*omega_hat(k-l), f_ell(lambda)=sqrt(lambda)e^(-ell^2 lambda).
The divided-difference kernel for delta f_ell(A) is

```
-(r^2+t^2)*(r exp(-ell^2 r^2)-t exp(-ell^2 t^2))/(r^2-t^2).
```

Its diagonal is removable. This functional-calculus identification keeps
both heat legs; retaining only the new DN term gives a different answer.
The formulas are in the old trace normalization before sqrt2*pi and
per source Fourier weight. Scalar O-squared response instead multiplies
by -2pi; unit Q divides that bysqrt2. Do not mix these normalizations.

## Exact plane response

Let I_ell(p) be the kernel integral with d^2u/(2pi)^2 and p=|P|.
Independent internal review derived the exact expression

```
I_ell(p) = 1/(4sqrt(pi)*ell^3)
 +p^3/(16pi) integral_0^(pi/2) sin(theta)^4
                         exp[-ell^2 p^2 sin(theta)^2/4]dtheta.
```

One proof writes the original smooth divided difference as two terms
with the inherited symmetric principal value at r^2=t^2. After shifting
to k=u+P/2, the angular principal value of
1/(2kp cos(phi)-p^2) is -2pi/[p sqrt(p^2-4k^2)] for k<p/2 and
zero for k>p/2. It follows that, for the decaying spectral function f,

```
I_f(p)=1/pi integral_0^infinity k f(k^2) dk
 +2/(pi*p) integral_0^(p/2) k^3 f(k^2)/sqrt(p^2-4k^2) dk.
```

The principal value is inherited from the nonsingular original kernel;
no new pole prescription is introduced. Substituting k=(p/2)sin(theta)
gives the exact formula, including the finite positive sign. In particular

```
I_ell(p)-I_ell(0)=3p^3/256-5ell^2 p^5/2048+O(ell^4 p^7).
```

There is NO p^2/ell term and no ell*p^4 term. An independent elliptic
finite-part derivation gives the same leading coefficient, but the exact
convergent formula above avoids relying on a subtraction of elliptic powers.

## Locality, regulator class and smooth-source bound

For f_ell(lambda)=sqrt(lambda)chi(ell^2 lambda), sufficiently decaying
chi continuous at zero with chi(0)=1, the same exact identity replaces
the exponential by chi and the volume divergence by
ell^-3/pi integral_0^infinity v^2 chi(v^2)dv. The finite coefficient
3|P|^3/256 is unchanged in this class. This is NOT invariance under
arbitrary changes of operator, state or nonlocal reference.

A local rotationally invariant counterterm has a polynomial momentum
kernel in p^2. It cannot remove |P|^3. Consequently, the full heat-DN
variation cannot be equated to this raw remainder merely by extending
the previous list of local boundary jets.

For the heat cutoff, 0<=1-exp(-x)<=x gives the exact uniform bound

```
0 <= 3p^3/256-[I_ell(p)-I_ell(0)] <= 5ell^2 p^5/2048.
```

For exact compact smooth J, its Schwartz Fourier transform makes
integral |P|^(k+5)|Jhat(P)| finite. Fourier differentiation and dominated
convergence therefore give an O(ell^2) bound in every finite C^k norm
for the residual applied to J, with limit (3/256)(-Delta)^(3/2)J.
Sobolev versions follow with corresponding weighted L2 norms. This proof
uses exact J, not a finite quadrature sum of delta sources. It concerns
this unrestricted-plane operator only, not all finite-cap or QES limits.

## Numerical verification

The original independent 2D quadrature subtracts the p=0 integrand before
integration. At p=1 it gives:

| ell | Subtracted trace |
| --- | ---: |
| .2 | .0116215197173 |
| .1 | .0116943626204 |
| .05 | .0117126481534 |
| .025 | .0117172242293 |
| .0125 | .0117183685537 |

The analytic target is3/256=.01171875. Finest relative discrepancy is
3.25501e-5. Angular128/192 changes are below1.92e-11; radial bridge
identities differ by at most1.11e-15. Cubic scaling tested at p=.5,2.
Five original gates/full replay/three hashes and two tests pass.

Original report: `data/derived/holographic-bulk-induced-bridge-v1/report.json`.
SHA256: `2f51df29b238a6d1de01c24c91d2d2259b567b7b7e5432e22113a7e8facc0b23`.

Separate exact-formula supplement compares all saved 2D values to the
1D expression, proves its first coefficients symbolically, tests the
uniform inequality and checks the alternate cutoff chi(u)=(1+u)^-3.
Supplement report: `data/derived/holographic-bulk-induced-bridge-exact-v1/report.json`.
SHA256: `aa79c20c51663c6a474119a63add6ddab6fdc77e2dc4800c880e0289857c9608`.
Four supplement gates, fresh full replay/four hashes and three supplement
tests pass. Maximum exact-versus-2D discrepancy1.70e-11. Alternate-cutoff
relative discrepancy6.25e-5. All command sessions terminated; no failed
gates. Original artifacts were not modified.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_induced_bridge.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_induced_bridge_exact.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_induced_bridge*.py' -v
```

## Review and next physical decision

McClintock (01a135b7-ed70-7583-ab9a-793f23c0c30e) independently checked
the radial sign and functional-calculus identity and supplied the exact
principal-value reduction and spectral-cutoff generalization. Read-only
analytic review; no numerical reruns. Completed and closed. No external
peer review or novelty claim.

The nonlocal remainder is a concrete target for the missing full
gravitational boundary terms, not evidence that the full theory fails.
Next derive the growing/homogeneous and boundary-momentum contributions
for this nonzero-induced-metric variation and compare with the exact
3|P|^3/256 kernel. A finite intrinsic local term alone cannot suffice.
Only after the complete comparison should one select or translate the
off-shell reference and use it for the physical modular/QES calculation.
The full entropy and original goal remain incomplete.
