# Independent bounded review: exterior Fourier ring

Date: 2026-10-15. Static review of `scripts/holographic_bulk_exterior_fourier_ring.py` and `tests/test_holographic_bulk_exterior_fourier_ring.py`, with inspection of their source, cap, radial, and direct-image dependencies. No tests, benchmarks, production jobs, or report replay were run. The parent owns verification and benchmarks; no production report is certified here. Only this review document was written. Code, tests, and frozen inputs were not modified. References use repository-relative paths and inspected line numbers.

## Findings

1. **Material accuracy limitation: fixed momentum panels do not provide uniform geometry accuracy.** The inherited grid uses fixed panel edges, with positive k limited to 48 and positive q controlled by `cutoff` (`scripts/holographic_bulk_continuum_collar.py:25-28,38-39`). Neither those panels nor their order adapt to observation coordinates (`scripts/holographic_bulk_exterior_fourier_ring.py:40-57`). Large lateral separations make the cosine and complex phases increasingly oscillatory within each panel. Large z instead concentrates the integral near p=0 on a scale of order 1/z. At any fixed finite grid, the smallest sampled p is strictly positive, so the eventual computed decay is exponential times powers of z, rather than the continuous algebraic tail. Increasing the upper cutoff alone addresses neither failure. The local tests at z=.401,.8,2 and small lateral coordinates cannot certify far-lateral rings, deep-z behavior, an integrated exterior response, or a uniform relative error. This is a restriction on deployment and claims, not an identified local algebra error.

2. **Interface caveat: inherited single-point methods do not use the new radial multiplier.** `ExteriorFourierRing` subclasses `ContinuumCollar` at line 14 but overrides neither `legs` nor `stress`. Those inherited methods call `cross_kernel` (`scripts/holographic_bulk_continuum_collar.py:46-64`), which integrates the derivative of the radial density against a Green function (`scripts/holographic_bulk_regulated_quantum_ward.py:19-36`). The new `jets`/`stress_points` path instead uses the finite image sum at lines 23-31. Continuum integration by parts relates these formulas, but finite quadrature does not enforce that identity exactly. Thus `calc.stress(z,x,y)` is not guaranteed to equal `calc.stress_points(z,[[x,y]])[0][0]`, even with the same object and fixed Q36; inherited methods also accept interior z. The bounded approval below applies specifically to `jets` and `stress_points`. A caller treating the inherited methods as interchangeable would need separate handling or evidence. The added tests do not exercise this distinction.

3. **Comparison qualification: matching radial order is insufficient unless normalization also matches.** The new constructor always sets Q=Q36 at line 18. A bare `ContinuumExterior(radial_order=n)` retains Qn (`scripts/holographic_bulk_continuum_exterior.py:34`; `scripts/holographic_bulk_collar_smear_transport.py:15-22`). They have exactly the same finite radial measure when n=36, or when the direct-image object's normalization is explicitly set to Q36 and the radial nodes/orders match. The added direct-image test uses n=36 and satisfies this condition. Other radial-order comparisons must preserve Q36 on both sides; otherwise they combine quadrature error with a source amplitude change.

No blocking sign, Fourier normalization, source weighting, or derivative defect was found in the new paired-point contraction under these qualifications. It approximates the same continuous capped boundary legs as the direct-image formulation with common raw/Q36 density, but it does **not** exactly preserve the finite Gaussian/cap quadrature used by that formulation.

## Radial images and normalization

Set N=sqrt(2*pi), p=sqrt(k^2+q^2), R=.4, and

    a_r = radial_measure_r * raw(r)/Q36.
    P(z,p) = (N/2) sum_r a_r [exp(-p*(z-r)) + exp(-p*(z+r))].

This is precisely `multipliers` at lines 26-31. For z>R, both image depths are positive. The two-dimensional inverse Fourier transform convention is d k d q/(2*pi)^2. With h>0,

    inverse_Fourier[exp(-p*h)] = h/[2*pi*(h^2+x^2+y^2)^(3/2)].

Multiplication by N*sqrt(z) produces the `unsmoothed_jet` field h*sqrt(z)/[sqrt(2*pi)*(h^2+x^2+y^2)^(3/2)] (`scripts/holographic_bulk_heat_realspace.py:25-31`). Its equal-weight images h=z-r and h=z+r are exactly those used by `ContinuumExterior.legs` at lines 49-57. No extra p, 1/p, sign reversal, or image factor is missing.

All radial nodes and weights are independent of z. Therefore Pz=-p*P exactly for this finite image sum. The explicit exterior check z>R at lines 24-25 is essential to this formula. The implementation uses two decaying exponentials directly, avoiding an unnecessary growing cosh factor.

`CollarWeight.base` divides by the current normalization dynamically (`scripts/holographic_bulk_collar_smear_transport.py:37-39`), so resetting Q after the superclass constructor takes effect before multiplier evaluation. Changing radial order changes the integration nodes, not Q36. The finite mass sum_r a_r need not be exactly one at other orders; the continuous target mass is integral(raw)/Q36. Fields scale as Q36^-1 and quadratic observables as Q36^-2. No subsequent mass renormalization is present.

## Capped legs and quadrant reduction

For a ket center b_y, the target y amplitude is

    F_b(q) = integral dY exp(-i*q*Y) chi_-(Y) G_ell(Y-b_y), ell=.16.

`cap_transform` (`scripts/holographic_bulk_continuum_collar.py:12-22`) computes the full Gaussian transform, subtracts the analytic Gaussian half-line above -GAP, then adds the capped transition on [-GAP,-GAP/2]. The subtraction sign and phase exp(+i*q*GAP) agree with the lower endpoint -GAP. The erfcx expression represents the same Gaussian tail with its exponential factors combined. The cap is applied at the integration coordinate Y, after Gaussian spreading, not at the center or observer. `cap_filter` supplies the original cap profile (`scripts/holographic_bulk_heat_preparation.py:27-33`).

The reflected leg is F_b(q).conj(): reflection changes Y to -Y for a real profile. It correctly pairs with the unchanged x center and the opposite y center (`scripts/holographic_bulk_continuum_collar.py:34-41`). No separate exp(-i*q*b_y) should be inserted in the new loop because that source-center dependence is already in F_b. The x phase exp(i*k*(x-b_x)) and Gaussian exp(-ell^2*k^2/2) likewise appear exactly once.

The momentum nodes/weights are symmetric pairs and exclude zero. P is even in each momentum. Pairing +/-k gives a cosine and changes wk/(2*pi) to wk/pi; pairing +/-q uses F_b(-q)=conj(F_b(q)) and changes wq/(2*pi) to wq/pi. Consequently the real inverse transform is

    psi_b = sum_{k>0,q>0} (wk*wq/pi^2) exp(-ell^2*k^2/2)
            * cos(k*(x-b_x)) * P(z,p) * Re[F_b(q)*exp(i*q*y)].

Lines 42-54 implement this expression without another factor of two or four. The reduction is exact algebra for the chosen symmetric finite Fourier grid, up to floating-point arithmetic. It does not assert that this finite grid evaluates the continuous integral exactly.

Each row of xy is one paired observation point. The batched matrix product contracts k while retaining that row's x and y pairing; it does not construct a Cartesian product of coordinate lists. Source batches slice the same original leg indices in bx, fy, and weights. The final short batch uses its actual length in the reshape.

## Derivatives and quadratic contraction

The x derivative of the cosine is -k*sin(k*(x-b_x)), as at line 48. The y derivative is Re[i*q*F_b(q)*exp(i*q*y)], as at line 51; taking a real part before multiplication by i*q would be incorrect, but the code does not do so. The z derivative uses Pz=-pP at line 55. Finally,

    field = sqrt(z)*psi,
    gradient = sqrt(z)*(psi_z + psi/(2*z), psi_x, psi_y).

Lines 58-59 include the required positive derivative of sqrt(z). These are coordinate derivatives ordered (z,x,y), suitable for the existing covariant-component stress routine; no orthonormal-frame factor belongs here.

`source_grid(source,2*source)` returns the original center weights (`scripts/holographic_bulk_metric.py:161-180`). The superclass duplicates them once for the reflected support, with no unit-mass normalization. `stress_points` at lines 65-67 forms each leg's quadratic stress first and then contracts its weight exactly once:

    T_ab(point) = sum_leg w_leg T_ab[field_leg, gradient_leg],
    square(point) = -sqrt(2) sum_leg w_leg field_leg^2.

This retains cross terms between momentum contributions, radial images, and smoothing contributions within each individual leg. It introduces no products between distinct source centers or between the two reflected legs. In particular, it is neither the square of a weighted source sum nor a sum with squared source weights. The reflected supports already occur explicitly, so no additional doubling is appropriate. The einsum labels `abnm,n->mab` correctly turn gradient axes (component,leg,point) into (point,component,component).

The shared stress expression is

    T_ab = -[2*gradient_a*gradient_b
             - delta_ab*(sum_c gradient_c^2 - .75*field^2/z^2)]/sqrt(2),

from `scripts/holographic_bulk_heat_realspace.py:54-57`. The mass term, insertion sign, and scalar-square coefficient match the direct-image path.

## Continuous target versus finite quadrature

The direct-image code uses finite Hermite nodes in x and split finite Gaussian/cap nodes in y, including a standardized y cutoff of 10 (`scripts/holographic_bulk_continuum_exterior.py:10-28,40-57`). The new path uses the analytic Gaussian transform in x and an analytic half-line plus finite transition quadrature in y, followed by truncated momentum quadrature. It does not Fourier-transform those direct-image atomic smoothing nodes. These are distinct numerical approximations to common continuous capped Gaussian legs, even when the radial image sum and source-center arrays match exactly.

Thus nonzero Fourier/direct-image differences are not by themselves evidence of a sign error, and agreement is not an exact finite-quadrature identity. Refining radial order under Q36 preserves the continuous radial target but still changes its finite measure. Changing source order also changes the source-center quadrature; no source compression or state substitution is justified by the Fourier reorganization. There is no periodic box, FFT, or source compression in the new evaluation path. The imported Ward module contains other FFT routines, but this path does not call them.

## Test evidence and remaining scope

The inspected tests encode the following checks; this review does not claim they were executed or passed:

- Lines 12-35 compare the positive-quadrant jets with a full complex transform on the same symmetric nodes, including all three derivatives and an incomplete final batch. This is a useful algebraic pairing check. Its reference shares the cap transform, radial formula, and source arrays, so it is not an independent continuum accuracy test.
- Lines 38-48 compare stress and square with direct images at three local depths and two local points, using common Q36 and a norm-relative threshold of 1e-4. The direct reference also has finite smoothing errors. The test compares aggregate norms, not every leg, derivative, or small tensor component, and uses source=2 rather than the default source=16.
- Lines 51-63 check batching, tensor reflection, fixed normalization, and selected invalid inputs. The reflection matrix diag(1,1,-1) is appropriate to (z,x,y) components. Equal normalization alone does not prove equality of radial measures across orders.

There is no added geometry-dependent momentum refinement, deep-z low-momentum resolution check, far-lateral oscillation check, transition-order convergence sequence, or independent finite-difference derivative check. The analytic derivation supports the signs and normalization; it cannot supply those missing numerical accuracy bounds. Any parent verification should retain separate control of momentum order/panels, cutoffs, cap transition, radial quadrature with fixed Q36, and direct-image smoothing error at the geometries actually used. This review supplies no uniform geometry accuracy claim, production approval, tail-transfer certificate, or conclusion about a complete physical state.

## Parent follow-up before numerical reports

The inherited single-point interface caveat was fixed by overriding both
`legs` and `stress` to call the new exterior image-multiplier path. A new
test covers those methods at deliberately low radial order, where equality
of distinct quadratures must not be assumed. The paired path is unchanged.

The first near-boundary test failed with direct smoothing orders20/28:
the tensor mismatch was about4.86e-4 against threshold1e-4. Refining the
direct reference to40/48 and64/80 reduced its mismatch with fine Fourier
evaluation to1.209e-4 and3.840e-5. Fourier order/cutoff refinement changed
the tensor by about2.8e-9 at those points. The direct reference at z=.401
was therefore refined to64/80 with the same1e-4 threshold; other reference
points retain20/28. The coarse failed comparison is retained in the planned
control report, not interpreted as a passing or exact-reference result.
This follow-up does not constitute an independent review of the new tests
or numerical controls, and does not remove the geometry accuracy limitation.
