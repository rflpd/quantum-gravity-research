# Independent Bounded Collar Response Review

Date: 2026-10-15.

## Findings and Scope

No correctness discrepancy was found in the requested checks: the five-structure
Euclidean contraction agrees with the existing inverse, the source raising and
volume factor are correct, the extra physical trace has the correct sign and
normalization, and the batched plane evaluates the same expressions as the
continuous point evaluator at matching numerical settings.

This accepts implementation consistency for the separated-point, finite-window
collar contribution only. The calculation integrates source radius 0 < s < R=.4
and x,y in [-2,2], at observations (.8,.3,.4) and (1,0,0). Exterior scalar-stress
TT response, spatial tails, and coincidence handling for the eventual exterior
integral remain missing. No full metric, Einstein-equation residual, entropy,
or global numerical error is certified. Production amplitudes and diagnostics
belong to the parent; none of the 40 production slices was rerun here.

Only this document was written. No source or test files were edited. Tests ran
with bytecode writing disabled, pytest caching disabled, and numerical libraries
limited to one thread.

## Five Tensor Structures

Reviewed `scripts/holographic_bulk_euclidean_kernel.py:15-66` against
`scripts/holographic_bulk_inverse.py`, particularly `tensor_coefficients` and
`kernel_radial_leg`. The new coefficients retain the complete scalar contribution
and use the accepted reconstructed relation g2=4*g5-3*g4. They do not use the
rejected literal printed g2 branch or the omit-scalar branch.

With u=cosh(d), the coefficient argument is (1+u)/2. The gradients cx,cy,
mixed derivative, unit covectors n=cx/sinh(d), m=cy/sinh(d), and parallel
bitensor P=-mixed+cx*cy/(1+u) reproduce the reference after translating the
source planar coordinates to zero. All source and observation legs are covariant.

For symmetric input array T, let t=sum_c T_cc/s^2, v=T*m,
q=m^T*T*m, B=P*T*P^T, and p=P*v. The returned expression is

    (g1*t+g4*q) gX + (g2*q+g4*t) n*n
      + 2*g3*B + 2*g5*(n*p+p*n).

This is precisely the contraction of the five reference structures with the
numerical components T_cd, without raising or integration. In particular,
`tr` at line 58 is the contraction of the source metric factor gY_cd with
that array; it is NOT the physical stress trace s^2*sum_c Tcov_cc.
The factor two on off-diagonal symmetric contributions is correct. The
implementation presumes symmetric input, as supplied by the stress evaluator;
it is not a general nonsymmetric-array contraction API.

The closed-form calculation uses long double and switches to the reference
at coefficient argument <1.01 or >100. The tests support the sampled values,
not uniform floating-point accuracy arbitrarily near coincidence or infinity.
Coincidence is explicitly rejected rather than silently assigned a value.

## Source Raising and Response Factor

The plane returns coordinate-covariant stress. At the source,
g^{ab}=s^2 delta^{ab}, hence T^{cd}=s^4 Tcov_cd and
dvol=s^-3 ds dx dy. Therefore

    hTT_ab/G = 16*pi integral ds dx dy s G_ab;cd Tcov_cd.

The runner implements exactly this at line 29: `ds*s` multiplies the bare
kernel contraction and the planar quadrature weights. No source raising is
already hidden in `contract`, and no additional s^4 or observation z^2 belongs
in the returned covariant hTT components. The reference convention is
L G2=P2, E=L/2 on TT fields, so the response factor is 16*pi, not the
canonical covariance factor 32*pi.

Direct contraction with Tbulk+Tprep is consistent with the full-domain
projection corollary in
`docs/holographic_bulk_finite_regulator_tt_domain_review_20261015.md`:
G2 annihilates the complete physical conformal Einstein contribution in the
stated Hilbert domain. That global identity does not justify replacing the
stress by a trace-subtracted stress separately on this truncated window;
boundary terms need not vanish on such a window. The present output is a
partial integral of G2*Ttotal, not an independently complete solution for
a conserved windowed source.

## Physical Trace

`ContinuumPlane.plane` line 60 returns

    extra = s^2*Tprep_zz + C/2,
    C/2 = -sqrt(2)*NORMAL*s^3*w'(s)*sum_b weights_b*f_b*psi_b/2.

This agrees with `ContinuumPreparation.preparation` and the established
F=C/2+trace(Tprep). Here `psi_b` is the rescaled scalar leg used in that
source formula, not the metric trace response. The preparation tensor has
no spatial diagonal components, so its geometric trace is s^2*Tprep_zz.

The established equation is (Box-3)psi_extra=4*pi*G*F. With
G3(d)=exp(-2d)/(4*pi*sinh(d)) the positive inverse of -Box+3,

    psi_extra/G = -4*pi integral dvol G3 F.

`green_times_four_pi` returns 4*pi*G3, so runner line 30 correctly uses
`-ds/s**3`, with no further 4*pi, factor two, or index raising. The returned
quantity is psi_extra/G, not a metric tensor or its trace. The complete
physical conformal metric would require
2*(-pi*G*S+psi_extra)*g; the local S term is not assembled by this runner.
The auxiliary scalar contribution already retained inside G2 is distinct
from this physical trace response.

## Batched Plane and Nonperiodicity

`scripts/holographic_bulk_continuum_plane.py:15-60` performs the same weighted
Fourier contractions as `ContinuumCollar.legs/stress` and
`ContinuumPreparation.preparation`. The x/y derivative factors, sqrt(s)
rescaling and radial derivative, source weights, cap reflection signs, heat
derivatives, U/V/W moment terms, mixed stress entries, and trace term agree.
The first half of source centers is the negative cap and the second is its
reflection, matching the inherited ordering and the `signs` array.

The point and plane implementations use nonuniform quadrature of continuous
momenta with dk*dq/(2*pi)^2, analytic heat/cap Fourier amplitudes, and ordinary
position phases. There is no FFT lattice, modulo coordinate, box period, or
periodic image sum in this path. Importing `tail_moments` from a module that
also contains FFT code does not invoke that FFT source construction.

"Exact equivalence" means the algebraic batching of the same finite source,
momentum, cap-transition, and radial quadratures, up to floating-point
summation order. It does not mean exact evaluation of the continuum integrals.
Finite spectral cutoffs and quadrature resolution remain approximations;
finite Fourier quadrature can also behave poorly far beyond tested positions.

## Small Checks Actually Run

System `python3 -m pytest -q -p no:cacheprovider` on
`tests/test_holographic_bulk_euclidean_kernel.py` and
`tests/test_holographic_bulk_continuum_plane.py`: **3 passed in 16.39 s**.
These compare eight coefficient arguments against the high-precision reference,
the complete all-leg contraction and trace annihilation, and plane/point values
inside and outside the collar. The local `.venv` lacks pytest and sympy;
initial attempts there could not run the checks. System Python ran them
successfully without installing or changing dependencies.

Additional in-memory checks, with deterministic random symmetric stresses:

- Three all-nine-leg reference sums at a small source radius, an ordinary
  collar radius, and a separated near-coincidence pair: maximum relative
  Frobenius error 7.67065e-13 against 60-digit reference arithmetic.
- Small plane at s=.02,.4,.8, x=(-.37,.12), y=(-.18,.18), comparing batches
  3 and 64 and matching point evaluations. Source order 2, momentum order 4,
  q cutoff 16, inner radial order 8, transition order 12, moment order 6.
  Maximum absolute plane/point discrepancy 2.25514e-17; assertions used
  rtol=1e-10 and atol=1e-12. This covers the collar endpoint and both cap
  transition signs, not production resolution or continuum convergence.
- The scalar Green helper at axial radii .8 and .2 agrees with
  exp(-2*d)/sinh(d), d=abs(log(.8/.2)), at rtol=1e-14.

No runner `calculate` or `main`, production report replay, production
amplitude comparison, or full-grid integration was executed.

## Caveats for Interpreting Production Diagnostics

The radial observation/source gap is at least .4, so this collar calculation
has no Green coincidence. Extending the source integration through z=.8 or 1
requires a separate coincidence treatment; the near-separated comparison
above does not supply it or check distributional contacts.

The runner's spatial and radial differences only compare quadrature choices
on the same truncated domain. They do not estimate omitted spatial tails,
the exterior scalar TT integral, spectral/source/moment errors, mixed
refinement effects, or a rigorous total error bound. A small kernel trace
residual is a useful algebra diagnostic but does not verify divergence,
contact normalization, the full Einstein equation, or physical completeness.
This review does not report whether the parent's production gates pass.

Reviewed script SHA-256 values (to distinguish later concurrent edits):

    holographic_bulk_euclidean_kernel.py
    e1451ed17cda1603a9a90e827f96205947ab2a8cd1cdaedb54f245c621f4c4dd
    holographic_bulk_continuum_plane.py
    66566b8482ddd97d1f44188f156182ff8057deca4df2f3caa5f434403266d88d
    holographic_bulk_collar_response_run.py
    06614c6907784da4a139253d9afb5a0944c9812308f356b6e2c0d9afa537e791
