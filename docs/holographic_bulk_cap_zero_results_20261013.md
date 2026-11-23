# Cartesian zero-momentum extension of the cap radial family

## Regular limit, not isotropy

At fixed positive wall w and smoothing ell, the prescribed nonzero-P
radial family has a continuous Cartesian C0 limit and C2=O(|P|^2).
The exact-zero wall constraints alone do not enforce this continuation;
the allowed Fourier function class must be stated. This resolves a
coordinate-basis singularity, not the physical state/inverse selection.

Let rho=|u|, n=u/rho, and retain C=16*pi^2/sqrt(2), G=1. The actual
zero-momentum weight is

```text
W0(u)=integral_caps J(b)*|fhat_b(u)|^2 db.
```

It is real and nonnegative for this positive source and is even in both
Cartesian axes after including the source x reflection and both caps.
This positivity does not imply positivity of the metric coefficient.
With the loop measure d^2u/(2*pi)^2,

```text
C2(0)=0
C0(0)=C integral W0 exp(-2*w*rho)*[
          I/(2*rho)-(w+1/(2*rho))*n outer n]
Pi(0)=C integral W0 exp(-2*w*rho)*[I-2*w*rho*n outer n].
```

The reflection symmetries make off-diagonal entries zero in the source
axes, but need not make the diagonal entries equal. For a diagonal
Cartesian limit diag(A,B), the LT component in a basis at angle theta
is (B-A)*sin(theta)*cos(theta). Its angular dependence is compatible
with a unique Cartesian limit, not evidence of a singular tensor.

## Dominated convergence

For fixed Cartesian u away from zero, continuity of the smooth profile
Fourier transforms gives W(P,u)->W0(u). Uniformly in P, |W|<=M, the
absolute mass of both caps. With r=|u+P/2|, s=|u-P/2| and Q=r+s,
the radial tensor B has Frobenius norm 2rs<=Q^2/2. Therefore

```text
||R(w)||_F <= C*M*exp(-2*w*rho)*[w+(1+sqrt(2))/Q]
           <= C*M*exp(-2*w*rho)*[w+(1+sqrt(2))/(2*rho)].
```

This is integrable at rho=0 with the polar measure rho drho dtheta,
and exponentially integrable at infinity. The value at exactly u=0
is immaterial for this proof. The growing coefficient satisfies

```text
||C2_integrand||_F <= C*M*p^2*exp(-2*w*rho)*[w/2+1/(4*rho)]
||C2(P)||_F <= C*M*p^2/(8*pi*w).
```

Thus C2->0 independently of approach direction. Since C0=-w^2 C2-R(w),
dominated convergence proves the stated C0 limit. R'(w) has a similar
integrable bound, yielding Pi(0). The proof uses fixed Cartesian
coordinates throughout; it is not a limit of basis labels alone.
It gives C0(P)-C0(0)=o(1), not a fitted power or analytic Taylor series.
None of these estimates is uniform as w tends to zero.

## Exact-zero homogeneous freedom

At P=0, Tzi vanishes and the momentum wall constraint is vacuous. The
normal constraint fixes only

```text
tr Pi0=C integral W0 exp(-2*w*rho)*(2-2*w*rho).
```

For any constant symmetric traceless matrix D, adding

```text
Delta q(z)=(z^2-w^2)*D/(2*w)
```

preserves q(w)=0, the radial vacuum equation, and both zero-mode wall
constraints, while shifting Pi by D. A continuous extension fixes the
point value of the chosen nonzero-P branch. In the ordinary integrable
Fourier class, however, changing a single point value has no effect on
the inverse transform. An actual delta^(2)(P) addition instead creates
a spatially constant homogeneous field; spatial decay excludes it.

This argument does not exclude all distributional boundary modes or
establish the appropriate global state class. Do not equate continuity
of this radial branch with proof of the physical mixed correlator.

## Review and scope

Singer (01a13604-03e5-75f3-922f-8e1d65f2982c) independently reviewed
the limiting coefficients, Frobenius domination, anisotropic basis
conversion and exact-zero freedom without editing. The review supplied
the explicit integrated C2 bound and emphasized that ordinary Fourier
coefficients alone do not specify a single point value. These
qualifications are retained above. This is internal review only.

The numerical calculation uses a dedicated zero branch, not the old
functions that divide by p, and rotates every positive-p tensor into
the same Cartesian frame before comparison. External inversion, outer
regularity, global gauge charges, source-reference matching and the
actual QES/entropy contribution remain open.

## Numerical results and reproduction

At w=.08, ell=.16, the fine zero-loop tensor is approximately

```text
C0(0) = diag(0.5618119488682962, 0.5613015623623485)
Pi(0) = diag(6.509236678844649, 6.506134005887327).
```

Off-diagonal residuals are below 3.17e-17. C0's relative quadrature
refinement is 5.906e-13 and source refinement 1.684e-7. Its diagonal
difference is 0.000510386505947702 against accumulated refinement
differences about 7.197e-10, resolving anisotropy in this fixed-regulator
case. These differences are not statistical or certified error bars.

In direction (1,.7), the Cartesian C0 distances from the zero tensor
are 2.634% at p=.1 and 1.234% at p=.05. These samples support the
analytic continuity argument; they do not establish a power-law rate
or uniform numerical error estimate at all small momenta. Four frozen
gates and two focused tests pass. All comparisons use the same fixed
Cartesian axes, not the rotating longitudinal/transverse entries.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_zero.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_zero.py
```

Report: data/derived/holographic-bulk-cap-zero-v1/report.json
SHA256 365378ed47524e9ba93c53c46350b66bf6c679c601ab46888571ce842be55895.
Full replay matches including six input hashes; no post-run threshold
changes. The previous tail formula evaluated at p=0, U=192 and the
same estimated source mass gives a C0 tail estimate 1.627e-11, not an
interval-certified bound. All production and verification jobs finished.

Next assemble external inversion with this continuous tensor limit,
while retaining the growing-mode gauge and prescribed source boundaries.
Do not assign a physical homogeneous mode by fitting the entropy target.
