# Static reconstruction and the missing-invariant logarithm

This is a conditional local-NLED calculation, not a complete quantum-gravity
prediction. [The frozen contract](nled_static_contract_20260918.md) fixes the
checks. The [results](nled_static_results_20260918.md) separate calculations
from the remaining boundary-action, finite-response and EFT questions.

## Static physical fields

The original [Nomura/Yoshida/Soda derivation](https://arxiv.org/abs/2004.07560v2),
Eqs3.25-3.47, supplies the harmonic conventions, uneliminated equations and
reconstruction. With finite master fields u,v, the factor1/omega in the
definition of u is canceled by h1 proportional to omega. This defines a
regular static branch. It is not the limit with nonzero h1 held fixed.

Let j2=ell(ell+1), k=j2-2, s=sqrt(k/2), qhat=kappa Qm=sqrt(2eta),
t=qhat/s, C=2qhat s, and z_u=f u', z_v=f v'. For the fixed Regge-Wheeler
and angular electromagnetic-potential gauges define H=h0/kappa and
B=f02/s. The physical perturbations are

```text
delta g_ttheta = -kappa H (partial_phi Y_lm)/sin(theta)
delta g_tphi   =  kappa H sin(theta) partial_theta Y_lm
delta A_t     = -s B Y_lm
delta F_tr    =  s B' Y_lm
h1=f12=0 at omega=0.
```

The reconstruction, with A and E as in the previous batch, is

```text
H = f u+r z_u
B = [z_v+f A'v/(2A)]/sqrt(A)-t H/r^2
H' = (k+2f)u/r+2z_u+C sqrt(A)v/r^2
P = r^2 E B' = j2 sqrt(A)v.
```

Here B is an electric-potential harmonic, not the background magnetic field.
In particular, omitting -tH/r^2 is incorrect even though the background is
purely magnetic. The surviving field equations reduce to

```text
H'' = (f''+j2/r^2)H/f+C A B/(r^2 f)
B' = P/(r^2 E)
P' = j2 A(B+t H/r^2)/f.
```

The other zero-frequency equations vanish on h1=f12=0; the field-strength
Bianchi identity is included in B'. For ell>=2, h1=f12=0 is also implied
by the static constraint equations on the exterior, using the background
Einstein relation. This restriction is not a statement about the ell1
rotation/charge sector, which this calculation excludes.

## State-map and boundary checks

Let w=(u,v,z_u,z_v), W=(H,B,H',P), W=K(r)w. The independent generator
test is K'+K M-N K=0, with w'=M w and W'=N W. It holds to45-digit
precision in two analytic polynomial-NLED backgrounds at three radii.
The full loop-profile calculation then evolves N directly with two numerical
solvers, comparing to the previous M system. These are independent equation
representations, not an external replication or a full independent4D
Einstein-action variation. Their horizon initial data share the same regular
series and are checked by changing the starting offset.

At a finite areal radius R, fix X=(H,B) and define D_phys=X' X^(-1),
where X now denotes the two-column physical solution matrix. This is a
specified field/coordinate-gradient response. It is not yet a worldline
tidal Wilson coefficient or a direct laboratory observable. Its source
matrix contains BOTH master values and momenta, so it cannot be obtained
by simply relabeling the old Y=f Psi' Psi^(-1).

Multiplying the H equation by w_g=j2/k makes the system self-adjoint in
the equation-normalized fluxes p=(w_g H', r^2 E B'). Consequently

```text
K_phys = diag(w_g,R^2 E) D_phys
K^T J_phys K = -j2 J_master
```

with J_phys pairing H with w_g H', B with P. K_phys is symmetric for the
regular solution space, whereas D_phys generally is not. This construction
fixes a useful mathematical flux convention, not the overall normalization
or contact terms of the full Einstein boundary action. Adding a quadratic
local boundary functional shifts that flux matrix by its Hessian, without
changing the bulk solutions. Thus symmetry alone cannot certify an absolute
physical susceptibility. The field/gradient map remains explicitly defined.

## Far-zone logarithmic obstruction

This part is our direct series calculation from the already fixed master
operator, not a fit to the numerical response. Normalize the ell2 growing
master solution to r^3 I. Both theories share their background and A. At
large r the full-minus-S-only potential difference is

```text
deltaV = -6c Pa/r^6 + O(r^-10)
Pa=diag(0,1), c=7lambda chi_h^2/15, lambda=g^2/(12pi^2).
```

For the RN leading operator, mu=1+eta,
Dmat=[[-3mu,4sqrt(eta)],[4sqrt(eta),0]], T=3mu I+Dmat.
The common growing solution begins r^3 I-(T/4)r^2. Write

```text
deltaPsi = b/r + [Clog log(r/L)+Kfinite(L)]/r^2 + ...
```

The r^-3 and r^-4 coefficients of the differential equation require

```text
-4b = -6c Pa
-T b-5Clog = 6c Pa T/4
b = 3c Pa/2
Clog = -3c(T Pa+Pa T)/10
     = -3c/10 [[0,4sqrt(eta)],[4sqrt(eta),6mu]].
```

The factor -5 is the derivative of the indicial polynomial p(p-1)-6 at
the resonant decaying root p=-2. Three rational-charge checks cancel both
coefficients exactly using Fraction arithmetic. This identity concerns the
DIFFERENCE of the two model logarithms, not either complete Love matrix.
The unknown Kfinite requires horizon-to-far-zone matching. Changing L shifts
Kfinite by the corresponding Clog logarithm; a raw finite coefficient
without a scale/subtraction convention is not a unique result.

Higher powers of the background field contribute later in the inverse-radius
expansion and cannot change this first log obstruction. Therefore the
relation does not require the magnetic field to be weak at the horizon.
It still assumes the specified local action; derivative/curvature operators
are not excluded from a complete theory by this argument.

The physical leading sources are H~4r^3 a_g and B~3r^2 a_e; mixed-source
terms are lower powers. Their leading decaying logs transform as

```text
Clog_phys = diag(-1,-2) Clog diag(1/4,1/3)
```

for H~r^-2 log(r/L) and B~r^-3 log(r/L), respectively. The different
source/response powers explain why this matrix need not look symmetric.
The missing-invariant change has zero gg entry at this order, but nonzero
mixed and electric entries. This does NOT imply a zero finite gravitational
response, nor a zero total gravitational running in every higher-derivative
theory. The finite-boundary gravitational contrast is indeed nonzero.

## Prior art and unresolved work

The current [restricted-action paper](https://arxiv.org/abs/2602.00349v2),
Sec5.2 and Eq5.13, already treats logarithmic coupled tidal response; its
footnote26 also distinguishes master and worldline normalizations. We have
not yet converted and compared its complete matrix to the full-invariant
one. Two targeted web searches found no basis for a novelty claim; secondary
summaries and unrelated probe-scalar studies were not adopted as validation.
No exhaustive priority search or independent author confirmation has occurred.
Next calculate the COMPLETE weak-field log matrix and perform an explicit
convention comparison before numerical finite-constant matching. All EFT,
boundary-action and lifetime limitations remain active.
