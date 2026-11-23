# Unprojected Initial Constraint Discriminant

October4,2026. Prospective actual-field test after the source-transport
batch. Restore the full advanced probe on the original fold; do not
substitute a global angular projection or change the source. The retained
selected-diagram/full-sum requirements remain incomplete.

## Physical Input and Independent Routes

Keep the plane probe j_P(s,b)=bump(s;1,.3)bump(b;2,.3) and its exact
advanced scalar q_A and H[q_A]. The canonical scalar is minimally coupled,
m^2=-3/4, unit composite Q=:O^2:/sqrt2. The target full commutator is
i<[T_ab,Q(j)]>=3H_ab[q_A]/(16pi sqrt2), subject to independent Wick/mode
verification. The particular metric h/G=(3/sqrt2)H[q_A] then has the
correct sourced Einstein response, not a homogeneous graviton equation.

For arbitrary total levels P,Q, verify the complete ordered physical pair
sum at shells(0,0),(1,0),(0,2),(2,1),(3,4),(8,3) against
3H[R_PQ exp(-iEt+iell phi)]/(32pi), E=3+P+Q,ell=P-Q.
Use r=.8,t=.17,phi=.31 and all six tensor components. Require1e-10
relative agreement. Derive the identity analytically; finite samples alone
do not prove all shells.

The unprojected boundary moments are

```text
B_PQ=integral ds db j_P Omega_b^(-3) exp(i E T_b-i ell phi_b),
u=atan(s+b),v=atan(s-b),T_b=u+v,phi_b=u-v,
Omega_b=1/(2cosu cosv),
B_PQ=integral du dv 4cosu cosv j_P e^(3i(u+v)) e^(2i(Qu+Pv)).
```

Use a full two-dimensional chiral FFT, with extended-precision input and
accumulation, on4096 and8192 point grids per direction. Keep the phase
from the starting coordinate -pi/2 and transpose the Fourier indices
explicitly. No observer or source angular average is allowed. Compare
selected low/mid moments to direct plane quadrature. Require1e-7 scaled
agreement with denominator max(1e-10,abs(direct moment)).

Sum scalar modes and their full gradient/Hessian through square cutoffs
P,Q<=256,512,768,1024. Use a weighted Jacobi recurrence so exponentially
large polynomials and small radial powers are not separately multiplied.
The scalar is -2Im sum B_PQ R_PQ exp(-iEt+iell phi), where
R_PQ=(-1)^min(P,Q)(max(P,Q)+1)(max(P,Q)+2)/2 times
r^abs(ell)(1+r^2)^(-(3+abs(ell))/2)P_min^(abs(ell),2)((1-r^2)/(1+r^2)).

Compare exact plane tensors transformed to global coordinates with the
spectral result at t=0 on original-fold points(rho,Y)=(1.8,.4),(1.95,.5),
(2.1,.6), and at global(r,phi)=(5,2). Include global(.2,2) as an exact
prearrival zero. Refine exact source order512to768 separately. Require
nonzero tensor/scalar/gradient scaled error1e-5, zero absolute error1e-8,
and independent FFT/mode/source refinements1e-5 (zero1e-8). Preserve any
failed grid/report; do not alter the source or average away a failure.

## Constraint and Contour Gate

Record the actual unprojected initial Hamiltonian/momentum source
components T_tmu. A homogeneous free-graviton mode cut obeys the vacuum
linearized initial constraints. Its coefficients may depend on the probe,
but that cannot create a nonzero initial constraint. Independently review
whether this contradicts identifying the literal homogeneous fold-only
response with the full interacting mixed commutator absent an initial
constraint/contact sector. Initial constraints involve only the metric
and its first time derivative; avoid assuming an arbitrary off-slice
extension when making this argument.

Distinguish a particular sourced representative from the full constrained
operator: proper gauge, boundary/homogeneous data and the physical cut
still require matching. This test does not prove the selected diagram
zero, establish the full contour, or compute all entropy terms.
Obtain independent analytic challenge, preserve all provenance and run
focused tests/full replay. At most28 FFT/numerical threads and2review
threads, with BLAS1; do not overlap full-size FFT jobs unnecessarily.
