# Scalar lifting on the actual interval future horizon

## Geometry and normalization

For R=tan(pi/8), fixed finite Y, z0=R/cosh(Y), x0=R*tanh(Y), define

```text
X(p)=(t,z,x)=(R*p,z0,x0)/(1+p), p>=0.
k=X'(p)=(R,-z0,-x0)/(1+p)^2.
```

This lies on t+sqrt(x^2+z^2)=R, from the interval extremal surface to
the boundary tip. It is null. On a conformally flat null ray,
Gamma(k,k)=-2(z'/z)k=2k/(1+p), which cancels X''; p is affine.
This fixes k^t(0)=R. Under lambda=c*p, c>0, the component integral
transforms by 1/c. No identification with another paper's affine
normalization is implicit.

## Kernel and tail proof

The actual continued boundary scalar leg becomes

```text
K_u(X(p))=(a+b*p)^(-3/2)/sqrt(2*pi)
a=[R^2-2*x0*u_x+u_x^2+u_y^2]/z0
b=[u_x^2+u_y^2-R^2-2i*R*u_y]/z0.
```

Here a=[z0^2+(x0-u_x)^2+u_y^2]/z0>0. On the supported ket cap,
u_y<=-d/2, so Im(a+bp)>=p*R*d/z0. The branch continued from p=0
stays in the upper half-plane for p>0. The reflected bra is its
conjugate. Excluded cap points are not evaluated at possible poles.

Writing c_Y=R*d/z0, for every fixed derivative order j and p>=1,

```text
partial_p^j K = (-1)^j (3/2)_j b^j (a+bp)^(-3/2-j)/sqrt(2*pi)
|partial_p^j K| <= C_(j,Y,d)*|b(u)|^j*p^(-3/2-j).
```

The source centers are bounded. Since b(u) is quadratic and the cap
filter has absolute value at most one, Gaussian moments of |b|^j are
bounded uniformly for 0<=ell<=ell0. Differentiating the smeared leg
is justified, yielding L^(j)=O(p^(-3/2-j)). Finite absolute source
mass and Leibniz then give S_ell^(j)=O(p^(-3-j)), uniformly in ell,
including the unsmoothed S_0. Thus for psi=pi*G*(S_0-S_ell),
psi'=O(p^-4) and psi''=O(p^-5). Constants here may depend on Y.

## Exact integrated scalar correction

For the lifted representative h_sc=-2*(Hess-g)psi, affinity and
nullness imply

```text
h_sc,pp=-2*psi''
integral_0^infinity h_sc,pp dp=2*psi'(0)
integral_P^infinity h_sc,pp dp=2*psi'(P).
```

Both integrals converge absolutely by the tail bound, and the upper
endpoint vanishes. At the lower endpoint,

```text
psi'(0)=(R*partial_t-z0*partial_z-x0*partial_x)psi at X(0).
```

The established compact C^1 convergence proves that the full signed
horizon integral is O(G*ell^2) at each fixed finite Y. This endpoint
argument alone does not establish an O(ell^2) rate for the absolute
integral. It also does not establish a uniform transverse Y integral.

## Validation scope

The production code independently integrates -2psi'' across the full
affine half-line using p=v/(1-v) and compares to 2psi'(0). It uses
the actual cap source, separate leg smoothing, and reflected bra,
not a substitute compact Lorentzian source. Tests check affinity,
the kernel map and numerical differentiation of the computed scalar.
The frozen protocol supplies refinement thresholds and retained inputs.

Lagrange (01a135f1-16d4-7342-97b5-f6b058ae9be6) independently reviewed
the proof without editing. The review confirmed normalization, branch,
Gaussian moment bound, endpoint sign and fixed-Y limitation. It stressed
the distinction between signed and absolute convergence rates. This is
internal review, not external expert validation.

This is the horizon integral of a particular scalar correction, not
the complete physical metric. It neither chooses the remaining tensor
inverse nor proves the actual QES displacement, transverse surface
pairing, matter contribution or entropy. Those requirements remain open.

## Numerical results and reproduction

At ell=.02 and G=1, direct half-line integrals are
5.8568870136874265e-6 at Y=0 and 3.7968867515401062e-6 at Y=.5.
Endpoint agreement is better than 7.26e-15 relative. This is an
identity check on a shared source discretization, not physical accuracy
at that precision. Independent source refinement is at most 3.050e-6;
heat refinement 1.884e-8; horizon quadrature refinement 2.270e-13.

For ell=.04,.02,.01, endpoint values are respectively

```text
Y=0:  2.36624425819e-5, 5.85688701369e-6, 1.45977144884e-6
Y=.5: 1.56024532245e-5, 3.79688675154e-6, 9.42092223684e-7.
```

Tails at P=16 are about -5.583e-11 and -3.942e-11; their sign is
allowed. The analytic tail bound, not these two samples, justifies
the infinite endpoint. Four protocol gates and three focused tests pass.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_horizon.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_horizon.py
```

Report: data/derived/holographic-bulk-cap-horizon-v1/report.json
SHA256 dcf5363bf247173a497bfc5c11d4247d71bd8da2763cf38cefb4f4a989dad442.
Full replay matches including five input hashes; no thresholds were
changed after running. All production and verification sessions finished.

Next determine whether the explicit z0 dependence yields a uniform,
integrable transverse bound for this correction, and carry the remaining
tensor response and anchoring data through the same horizon prescription.
Do not reuse the original scalar-only result as the full metric inverse.
