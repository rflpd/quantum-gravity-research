# Cap-source internal momentum integration at fixed wall

## Stable source weight

The previous full radial mode solver is now integrated over internal
momentum for one fixed external momentum. Both source caps and the loop
measure are included once. This is not yet the external inverse transform
or a selected physical gravitational response.

For a ket center b_y<=-d, put a=(-d-b_y)/ell>=0. The Gaussian plateau
Fourier transform has the stable representation

```text
I(k_y)=exp(-i*k_y*b_y-ell^2*k_y^2/2)
       -.5*exp(-a^2/2+i*k_y*d)
           *erfcx((a+i*ell*k_y)/sqrt(2)).
```

Add the finite transition integral with its positive sign. The erfcx
argument is in the right half-plane, avoiding overflow in the previous
Gaussian-times-complex-CDF expression. This does not guarantee relative
accuracy at cancellation zeros. Transition refinement and absolute
high-momentum checks remain necessary. The prior report and script are
unchanged; the stable implementation is a separate module.

The x Gaussian factors combine analytically. Because the reflected bra
reverses both y frequencies, the summed temporal product is twice the
real part of the ket product. The remaining source phase is exp(-iP_x b_x).
This retains the actual cap source and its anisotropy; it does not replace
the weight by the unrestricted Gaussian times Jhat(P).

## Tail estimate

Every filtered Gaussian has L1 norm at most one, so |W(P,u)|<=M, where
M is the exact absolute mass of BOTH source caps. For rho=|u|>=p>0,
Q>=2rho. With C=16*pi^2/sqrt(2) and wall w>0,

```text
|sigma| <= C*M*exp(-2*w*rho)*(w/2+1/(4*rho))
||C2||_F <= p^2*|sigma|.
```

The tensor B has eigenvalues 0,-2rs and hence norm 2rs; the weaker
bound ||B||_F<=6rho^2 suffices here. It implies

```text
||R(w)||_F <= C*M*exp(-2*w*rho)*(3*w+3/rho)
||C0||_F <= C*M*exp(-2*w*rho)*(A0+A1/rho)
A0=3*w+w^3*p^2/2, A1=3+w^2*p^2/4.
```

Using the loop measure d^2u/(2*pi)^2, the omitted tail above U>=p is
bounded by

```text
C*M/(2*pi)*exp(-2*w*U)*[
 A0*(U/(2*w)+1/(4*w^2))+A1/(2*w)].
```

For C2 replace A0 by p^2*w/2 and A1 by p^2/4. These bounds establish
absolute loop convergence at fixed positive wall. They are NOT uniform
as w tends to zero. The report evaluates them with a refined numerical
mass estimate, not an interval-certified upper bound for M.

## Computation and limitations

The fixed case is P=(1,.7), ell=.16, w=.08, cutoff U=192. Radial
intervals separate the nonanalytic momentum points and the tail scales.
Angular midpoint quadrature retains all shear components. Coarse, fine
and source-refined configurations run in three worker processes, with
one BLAS thread each. Stable weights are also compared to the previous
implementation at moderate momenta and independently refined in the
transition quadrature at large momenta.

The stored vector order is C2_LL,C0_LL,C0_LT,C0_TT. Overall norm
convergence need not imply resolved small shear. The report separately
compares shear against ten times its accumulated quadrature/source
differences and the conservative C0 tail estimate. A passing overall
gate must not be used in place of that shear criterion.

Ohm (01a135fe-a8c8-74e2-a86f-22b592c639a7) independently reviewed
the stable Fourier sign, normalization, tensor norm and integrated
tail bound without editing. The review confirmed the formulas and
noted that p=0, relative cancellation error, and a certified numerical
mass bound remain separate issues. This is internal review only.

The zero-momentum constraint problem, external inverse transform,
global regularity, gauge charges, state/contour matching and actual QES
surface contribution are still open. No entropy or novelty claim follows
from a converged internal loop at one external momentum.

## Results and reproduction

The fine run gives, in the declared coefficient order,

```text
C2_LL = -0.054582466539025605
C0_LL = +0.12487855315375081
C0_LT = -0.00021679522899959212
C0_TT = +0.07326505575708135.
```

Coefficient-norm quadrature refinement is 1.937e-5; source refinement
1.544e-5. The conservative tail estimates are 3.920e-12 for C2 and
1.630e-11 for C0, using the numerical source mass. The imaginary
coefficient norm is below 1.898e-16 relative. Moderate-momentum stable
weight agreement is 5.989e-15 relative, and high-momentum transition
agreement is below 5.684e-28 on the source-mass scale.

The shear diagnostic is resolved: |C0_LT| is about 2.168e-4 versus a
combined shear difference/tail estimate 3.433e-10. These refinement
differences are NOT statistical error bars or certified total-error
intervals. The result demonstrates nonzero integrated shear for this
fixed cap-regulated case. It establishes neither a universal shear
coefficient nor survival in the zero-heat/zero-wall limits. Dropping
this component via the unrestricted-weight symmetry would be wrong
for the tested source.

Six protocol gates and three focused tests pass.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_loop.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_loop.py
```

Report: data/derived/holographic-bulk-cap-loop-v1/report.json
SHA256 73f7a2d12d953dcf9c6d023955293b68b21c8b628d44d4da3982be93ea3a8585.
Full replay matches including six input hashes. All 51 tests matching
test_holographic_bulk_cap_*.py pass (this is not the entire project
suite). All production/replay/test processes finished. No failed
production gates or threshold changes occurred. The next task is external momentum dependence and
zero-mode/global boundary selection, not further single-mode algebra.
