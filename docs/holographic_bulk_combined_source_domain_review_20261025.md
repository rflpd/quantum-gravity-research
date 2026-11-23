# Combined original-source modular domain: bounded independent review

2026-10-25, interval 7. **Completed. For the continuum free Dirichlet
wedge with its geometric modular flow, the original quadratic-source
tangent has finite BKM norm. Accept parent B1–B9 for the explicit scalar
charge. Existing-cutoff convergence and gravitational RT traces remain
qualified, as specified below.**
Only this new review is owned. The interval 6
reviews remain frozen. No source, reference subtraction, numerical
campaign, regulator scheme, or gravitational state is introduced.

The parent's [integrated modular charge](holographic_bulk_integrated_modular_charge_20261025.md),
lines 11–51 and 75–90, has the correct finite commutator sign and retains
the necessary geometric-generator defect. It provides a useful route to
the **assembled scalar weak charge**, without defining the separately
imaginary-shifted Wick factors. It does not evaluate a selected E/L graph.
The real reflected whole-J parity statement has precisely the scope in
that proposal's lines 121–157; it is not a statement about an individual
source pair or the ket47/reflected-bra83 diagnostic.

## 1. A concrete weighted bound before any continuum density-matrix claim

At a faithful finite reference, let the centered ket insertion be A,
the bra insertion A-dagger, and X=-(A+A-dagger). Put

```text
xi=A rho^(-1/2),
L=log R_rho-log L_rho,       L xi_ij=log(p_j/p_i) xi_ij,
m(lambda)=lambda/(1-exp(-lambda)),       m(0)=1.
```

Left/right multiplication is indicated by L_rho/R_rho; this L is the
full modular Liouvillian on the reference Hilbert space, not a claim
that the original insertion belongs wholly to the right initial region.
The exact BKM quadratic form and an elementary bound are

```text
Tr X Dlog_rho[X]
 = ||(1+J) m(L)^(1/2) xi||_HS^2
 <= 4 integral m(lambda) dmu_xi(lambda)
 <= 4 integral (1+lambda_+) dmu_xi(lambda).                 (C1)
```

Here Dlog_rho is the divided-logarithm derivative, and J xi=xi-dagger.
Equivalently, its matrix
weight is `(log p_i-log p_j)/(p_i-p_j)`. The equality follows from
`m(-lambda)=exp(-lambda)m(lambda)`; the inequality uses
`m(lambda)<=1+max(lambda,0)`. Thus one positive modular half moment is a
sufficient weight. A stronger convenient sufficient condition is

```text
xi in D(L),
BKM(X,X)<=4[||xi||^2+||xi|| ||L xi||].                    (C2)
```

The same spectral expression makes sense in the vacuum standard
representation with its modular operator and conjugation. It does not
require an infinite-wedge thermal trace or a trace-class rho. Establishing
the original ket vector and this modular spectral domain, rather than
declaring its finite transfer matrix to survive unchanged, is the relevant
continuum task. An arbitrary numerical cutoff need not converge in this
form and need not have the geometric generator.

## 2. The actual ket vector and the relevant distinction of domains

Use the original Dirichlet free scalar, phi=sqrt(z) psi, N=sqrt(2pi),
and unitary cosine transform wc. The accepted
[scalar spectral review, lines 18–64 and 118–145](holographic_bulk_scalar_spectral_review_20261024.md)
gives the one-particle ket coefficient

```text
u_c(p,nu)=N nu wc(nu)/sqrt(2E)
           * exp(-i p c_x-ell^2 p^2/2) A_c(E),
E=sqrt(p^2+nu^2), nu>0, ell=.16,
A_c(E)=integral_(y<=-d) dy chi_-(y) H_ell(y-c_y) exp(Ey),
d=tanh(.25)/2,        |A_c(E)|<=exp(-d E).                 (C3)
```

The one-particle measure is `dp/(2pi) dnu`. The same original radial
profile has epsilon=.04, R=.4, nonzero w(0), and w(R)=0. No massless atom,
radial-contact subtraction, or renormalization of the capped Gaussian
mass is made. The fixed C0 removes precisely the vacuum contraction in
the Euclidean time-ordered square at this background. Accordingly

```text
Q_c |Omega> = (a-dagger(u_c))^2 |Omega>/sqrt(2)
             =u_c tensor_sym u_c,
xi_J=integral dJ_-(c) u_c tensor_sym u_c.                 (C4)
```

The physical tangent has ket sign minus, together with its actual
reflected bra. Both factors in C4 retain the SAME c; the original center
integral is outside their product. This is the first-order prepared vector,
not a claim that every finite-lambda quadratic-source family exists.

The accepted [full-source coefficient graph-core result, lines 376–612](holographic_bulk_boundary_mode_modular_review_20261024.md)
is reused, not repeated: the complete free boundary-metric coefficients
I and G I are in L2 and in the minimal core closure. Those coefficients
are **not** the scalar vector xi_J or an RT trace. That result alone does
not prove C1 for the state. The additional bound below concerns the
original scalar cap vector C3 and is needed for that distinction.

## 3. The shortcut's exact finite defect and what a weak limit needs

Differentiating `[rho,K]=0`, K=-log rho, yields

```text
i Tr rho[O,delta K]=Tr X i[K,O].                           (C5)
```

There is no changed sign from X=delta rho=-(A_J-rho Tr A_J). At a cutoff,

```text
Delta_geom[O]=i[K_Lambda,O_Lambda]-(Lie_xi O)_Lambda,
integrated charge[O]=Tr X_Lambda (Lie_xi O)_Lambda
                     +Tr X_Lambda Delta_geom[O].           (C6)
```

Normality or a BKM bound alone does not make the last term vanish.
For a vector realization a concrete sufficient condition is convergence
of the source vector and of the smeared defect applied to the vacuum,
with the corresponding bra ordering. For an unbounded local stress one
must also specify its test/domain; a pointwise formal commutator is not
an operator-norm estimate.

The proposed continuum weak result is the derivative of the actual
prepared stress

```text
tau_J,ab=-sqrt(2) integral dJ(c) S_ab(L_c,L_c),
K_C,J,mod,ab=Lie_xi tau_J,ab.                              (C7)
```

The first line is the action-source sign and unit-Q normalization. It
contains the continued original cap legs; Euclidean Pprep is not a new
real initial stress insertion. Only the whole real reflected J has
`n^a n^b Lie_xi tau_J,ab=0` on the initial slice. Initial momentum,
RT/cut terms, and the separately selected E/L diagram are not removed.

## 4. The original cap supplies the modular spectral moment

This section uses the continuum geometric modular action of the free
Dirichlet wedge assumed in parent M2. It does not obtain that action for
an arbitrary cutoff or extend it to a gravitational algebra. Let k be
the one-particle generator of unit-rapidity AdS Killing flow. Its
Euclidean coordinate vector is

```text
k_E = (a^2+y^2-x^2-z^2)/(2a) partial_y
                 +(xy/a) partial_x+(zy/a) partial_z,
div_flat k_E=3y/a,                 a=tan(pi/8).            (C8)
```

In the original flat-scalar row, `O_c=integral h_c psi`, with
`h_c=N tau(z) f_c(x,y)`. Because phi=sqrt(z) psi is a scalar under
the AdS isometry, its induced action on psi includes `y psi/(2a)`.
Fix `i[k,phi]=Lie_K phi` and the saved continuation y=i t. Since
`K_L -> i k_E`, the commutator acting on the prepared one-particle vector
is `k_E psi+y psi/(2a)`. Integrating this against the ORIGINAL row gives
the exact row for k u_c:

```text
h_c^[k] = -partial_mu(k_E^mu h_c)+y h_c/(2a)
 = -N {tau[(a^2+y^2-x^2-z^2)/(2a) partial_y f_c
                              +(xy/a) partial_x f_c]
                    +(y/a)[z tau'(z)+(5/2)tau(z)] f_c}.    (C9)
```

This is a derivative of the existing source, not a new freely selected
one. It transports the full collar and heat/cap functions. It is not a
point-primary approximation. In particular both `z tau'` and `5 tau/2`
are required. There is no conformal improvement of the minimal stress.

The integration by parts has no omitted radial face: at R, tau(R)=0;
at zero, k_E^z is proportional to z and the Dirichlet field vanishes.
The temporal cap is smooth with its original support y<=-d; its finite
transition and all Gaussian polynomial moments are retained. The actual
C2 w is enough: C9 uses tau'=-w'', not arbitrarily many radial derivatives.
At spatial/time infinity the capped Gaussian controls every polynomial
appearing in C9. These facts also justify the weak generator identity
against smooth one-particle tests before invoking a closed operator.

For any radial profile a(z) occurring in C9,

```text
|integral_0^R a(z) sin(nu z) dz|
 <= min(nu integral z|a(z)|dz, integral |a(z)|dz).           (C10)
```

The required a are finite combinations of tau, z^2 tau and z tau'.
Both moments in C10 exist. Polynomial x,y factors and derivatives of
the capped Gaussian have uniformly finite L1 moments over the compact
original center set. Their Laplace integrals retain `exp(-d E)`.
Consequently both C3 and the coefficient u_c^[k] obtained from C9 obey,
for some finite integer M and a constant independent of c,

```text
|u_c(p,nu)|+|u_c^[k](p,nu)|
 <= C min(nu,1) E^(-1/2) (1+E)^M exp(-d E).              (C11)
```

No boost-frequency exponential bound was inferred from a spatial
Gaussian. C11 is in the Poincare scalar variables (p,nu), and the
modular derivative has been obtained by the actual transported row.
Near E=0 its squared bound is O(E), with measure proportional to
E dE d(angle), so there is no zero-mode divergence. At infinity the
positive cap gap dominates every finite polynomial. In particular

```text
u_c in D(k),
||(1+E)^n u_c||+||(1+E)^n k u_c|| < infinity              (C12)
```

uniformly in c, for every fixed n. To make the domain assertion precise,
use the self-adjoint geometric one-particle generator: integration by
parts C9 identifies its weak adjoint action with the L2 vector C11 on
its smooth invariant core. Self-adjointness then puts u_c in its operator
domain. This is an infinitesimal domain argument; no finite-flow or
Poincare-patch boundary completion is inferred for the gravitational field.

On the two-particle sector the standard-representation modular
Liouvillian is `L=2pi(k tensor 1+1 tensor k)`. Thus, writing

```text
U0=integral |dJ_-(c)| ||u_c||^2,
U1=4pi integral |dJ_-(c)| ||u_c|| ||k u_c||,
||xi_J||<=U0,         ||L xi_J||<=U1,
BKM_J <=4(U0^2+U0 U1)<infinity.                          (C13)
```

Both U0 and U1 are finite **for the original fixed source** by C11–C12.
They are analytic bounds, not measured constants or a source campaign.
The action minus sign does not change this quadratic norm. A complex
ket weight uses its actual conjugate reflected bra; the later parity
claim additionally requires the original real reflection-invariant J.

L here is the full modular generator in the vacuum representation,
K_R-K_complement. Its role is to define the spectral norm of a state
vector. For a right-wedge observable its commutator agrees with K_R.
This does NOT permit replacing the one-sided generator in an original
windowed interaction, eliminating its complement, or transporting only
the center of the two-angle source. C4 and C9 retain both endpoints of
each same-c square before the center integral.

## 5. A continuum BKM form without an infinite thermal trace

Here is a direct form interpretation of C1, rather than an assertion
that finite faithful density matrices converge to a trace-class object.
In the free vacuum standard representation let Delta be the right-wedge
modular operator, L=-log Delta, and J its modular conjugation. For a
centered self-adjoint analytic right observable O put v=O Omega. The
Tomita relation gives `Jv=exp(-L/2)v`. Its Kubo covariance form is

```text
||O||_KM^2 = ||m(L)^(-1/2) v||^2,
w=m(L)^(-1/2)v,                  Jw=w.                   (C14)
```

The logarithmic mean in the finite spectral formula proves the first
identity there; in standard form it is defined by the same positive
modular spectral calculus. For the actual prepared tangent,

```text
delta omega_J(O)=-2 Re <xi_J,O Omega>
 =-Re <(1+J)m(L)^(1/2)xi_J, w>.
|delta omega_J(O)|<=sqrt(B_J) ||O||_KM,
B_J=||(1+J)m(L)^(1/2)xi_J||^2<=4(U0^2+U0 U1).            (C15)
```

This proves boundedness of the tangent in the dual Kubo form, the
continuum BKM tangent norm (or the same upper bound on a smaller test
algebra). Taking the closure of the analytic test space supplies the
form domain. This uses the vacuum wedge's modular representation, not
an infinite thermal partition function. It proves neither existence of
a bounded operator delta K nor a nonlinear finite-source entropy family.
The fixed vacuum subtraction makes xi_J orthogonal to Omega, so constants
do not introduce a missing zero-eigenvalue term.

The old boundary-metric coefficient core theorem and C13 serve different
purposes. They are compatible, but neither counts as an estimate of the
gravitational interacting density matrix, a modular edge observable, or
the bare oriented fold. No new independent source or state topology was
used to obtain C15.

## 6. Weak stress identity, cutoff convergence, and the initial restriction

For a smooth compact spacetime tensor test g strictly inside the right
wedge, the Wick stress T(g) and its geometric modular derivative have
well-defined vacuum vectors in the stated free theory. This can be seen
directly from their two-particle kernels: the time test controls the
sum of the positive scalar energies, and the compact spatial test and
finite derivative order leave only polynomial weights. C11–C12 control
the paired source vectors with every such energy weight. Thus the
continuum weak functional

```text
C_J(g)=delta omega_J(i[K0,T(g)])
      = integral dvol g^ab Lie_xi tau_J,ab                (C16)
```

exists without separate distributions at imaginary times +Delta/2 and
-Delta/2. Its definition uses the fully prepared state tangent. The
two-angle transfer/resolvent is a regulated representation of that
tangent; C16 does not require factorizing its displaced fields first.

For actual approximating transfers, specify their common embeddings and
source vectors. A concrete sufficient convergence condition for C16 is

```text
xi_J,Lambda -> xi_J,
(Lie_xi T(g))_Lambda Omega_Lambda -> (Lie_xi T(g)) Omega,
<xi_J,Lambda, Delta_geom,Lambda[T(g)] Omega_Lambda>
       plus its correctly ordered bra partner ->0.        (C17)
```

Norm convergence of the defect applied to the vacuum, together with the
uniform source-vector bound, is a stronger sufficient condition for the
last line. If one wants convergence of the BKM norm itself, convergence
in the weighted C1 modular form is needed as well. No arbitrary angular
or spectral cutoff has been proved to meet C17. This is the exact remaining
cutoff identification, not an unspecified assertion that smoothness
implies convergence. In the continuum geometric algebra Delta_geom is
absent by construction; it is still retained in the existing finite
realization until that convergence is demonstrated.

There is an additional distinction for an **initial-only** stress test.
A general Wick quadratic stress spatially smeared on a sharp time slice
need not produce a finite-norm vector from the vacuum. For example in
two spatial dimensions even a generic equal-time Wick-square kernel
has the relative-momentum integral
`integral d^2p/[|p| |P-p|]`, logarithmically divergent at large p for
fixed total momentum P. Stress derivatives need not improve this.
The original radial regulator does not cure an arbitrary bulk stress
operator's sharp-time variance. Therefore C15 cannot be paired with
every initial stress test by assuming a finite dual Kubo norm.

Instead first use C16 with spacetime tests and then restrict its
**prepared matrix element** to the initial slice. The original cap gap
gives L_c and its finite initial jets smooth limits, uniformly on compact
bulk sets and in the original centers. Time mollifiers approaching the
slice therefore converge in the scalar response C16. This yields a weak
initial density/momentum functional, even when an operator restriction
T_ab|_Sigma is unavailable. It is a limit of the assembled matrix element,
not a new definition of separately shifted Wightman products or an
unqualified norm limit of the stress operators themselves.

## 7. Independent challenge of the parent's actual-source spatial bounds

**Accept B1–B9 of the new
[integrated-charge bounds](holographic_bulk_integrated_charge_bounds_20261025.md),
lines 13–183, with the continuum-identification distinction above.**
The following details are needed for the uniform derivative assertion.

1. Use B5 before dividing by z. It gives an expression for
   `F_c=L_c/z^(3/2)` as an integral of
   `4r/[r_- r_+(r_-+r_+)]`, up to the fixed N0/(4pi).
   It is regular at z=0 and keeps the exact first moment
   `integral r tau(r) dr=1`. The nonzero lower value of w was not dropped.
2. For `|(x',y')|<R/4` and sufficiently large R compared with R_c,
   the spatial distances are bounded below by cR. Differentiating the
   kernel first supplies the displayed inverse powers. Each first time
   derivative at t=0 inserts y', so its moment is integrable; the second
   time derivative additionally has a term with no y' and order R^-5.
   This justifies the same R^-5 bound for F_t and F_tt in B6, rather than
   incorrectly assigning two extra inverse powers to both derivatives.
3. On the complementary source region, the Gaussian centered in the
   bounded Cayley set is exponentially small. The positive |y'| gap
   bounds all small denominators for the finite derivative orders used.
   Polynomial derivative numerators are absorbed by Gaussian moments.
   Apply this split AFTER differentiating the kernel: differentiating a
   moving characteristic partition would otherwise add unnecessary faces.
4. On bounded R the gap gives uniform bounds, including a smaller common
   complex t-neighborhood. The expansion at z=0 has odd image parity;
   its z^(3/2) and z^(7/2) powers and the required initial derivatives
   follow uniformly. No uniform large-real-time estimate is implied.

The actual minimal stress yields the B3 coefficients. In particular
`tau_tt+tau_xx=-sqrt(2)integral J[(L_t)^2+(L_x)^2]` has its leading
O(z) terms canceled identically; estimating them separately would lose
the improved x momentum. The B6 bounds give B7 term by term, and M6
then gives exactly

```text
|j_mod,z|<=C z^3(1+sqrt(x^2+z^2))^(-6),
|j_mod,x|<=C z^4(1+sqrt(x^2+z^2))^(-7).                  (C18)
```

For a covector on the complete hyperbolic initial plane the metric
factors cancel in its squared L2 norm, leaving `integral dx dz |j|^2`.
The far polar integral is O(integral R^-5 dR); at z=0 it is finite too.
Thus this is an L2 **one-form on hyperbolic H2**, not a claim of a Sobolev
H^2 norm. Smoothness on finite interior sets and C18 give the specified
source for the auxiliary complete-plane constraint inverse. They do
not determine its physical finite-wedge boundary condition.

At RT, x=a tanh u, z=a sech u, the same bounds give
`j(m)=O(z^5)`, `j(e)=O(z^4)` with the parent's unit frame. The induced
measure is du, so both are L1 and L2 along the whole RT curve, including
the two conformal endpoints. This is proved for the **scalar geometric
charge candidate itself** using its explicit kernel. It is stronger
than simply invoking a bulk L2 trace theorem, which would be false.

Consequently C16, followed by the justified scalar response restriction,
has an RT-limit candidate with these bounds. To transfer an existing
finite-cutoff charge to that RT limit still requires uniform convergence
in a trace-controlling norm or the same explicit dominated kernel
estimates for its difference. Interior weak convergence C17 alone is
insufficient: a shrinking tubular layer can have vanishing interior weak
limit and a nonzero surface value.

The physical gravitational RT current needs additional data. For example,
on an initial collar of RT, strong convergence of metric data in
H^(3/2+epsilon) and of their conjugate momentum in H^(1/2+epsilon), with
endpoint weights controlling the surface product, is a sufficient local
trace hypothesis for values and first normal derivatives. No such metric
or edge convergence follows from C13 or C18. The actual joins, gauge
compensator, source-volume term and their orientations are unchanged.

## 8. Scope of the advance and the remaining folded-kernel obstruction

The combined construction now has a concrete sufficient modular weight,
C1, met by the original scalar cap vector through C9–C13, and a finite
continuum tangent form C15. The parent's M1 sign, M4 normalization and
distinction from Pprep are accepted. M5–M7 and B3–B4 retain the full real
reflected J restriction. No cancellation is asserted for individual
same-c endpoint terms, an unmatched ket/bra pair, or a selected diagram.

The cosh/resolvent and the two-angle sinh representation agree first at
the common cutoff. The continuum estimate here concerns their assembled
state tangent and the full integrated weak charge. It does not assign
independent continuum distributions to their intermediate imaginary-time
factors. In particular the accepted
[fold divided difference, lines 33–88](holographic_bulk_modular_fold_spectral_20261025.md)
has only a 1/omega tail at fixed nu. C1's positive half modular moment
does not turn that bare kernel into an exponentially damped one. An
attempt to bound a separated factor carrying exp(Delta |omega|/2) by
that polynomial modular moment fails; an exponential weighted estimate
for the separated factor, or the actual combined contour cancellations,
would be required. No such extra weight is imposed on the physical
source here, and divergence of the completed source is not inferred.

The smallest missing identification for the present finite calculations
is C17 and its surface-strengthened version if an RT limit is requested.
For the full gravitational question the matched metric/edge domain is
also needed. BKM boundedness and the smooth scalar charge do not prove
convergence of the isolated E/L amplitude, the physical sewing residual,
the full entropy, or a gravitational Hilbert-space factorization.

## 9. Bounded checks and closeout

Five exact in-memory SymPy checks passed: the off-diagonal BKM
standard-form equality; the reflected modular weight; the flat divergence
of k_E; every term of the transported original row C9; and agreement of
that row with transport of the AdS-volume density
`s_c=N z^(5/2) tau f_c`. The diagonal BKM equality is directly
`X_ii^2/p_i=4(Re xi_ii)^2`. The elementary bound on m follows from
`exp(x)>=1+x` for x>=0, with its continuous zero limit. No source
integrations, new scripts, numerical runs, agents, or auxiliary artifacts
were used. Parent M/B coordinate checks were not rerun or counted here.

Inputs at review:

```text
3356acbc9ae757c653b56b06d0b5f4b006b53dfa21bc3c77f83e74c88a047ce1
docs/holographic_bulk_integrated_modular_charge_20261025.md
ce873970d095f3d722a8ed7f30bbcfc5b3cbeec6f2f5e59509ded05adc5e55da
docs/holographic_bulk_integrated_charge_bounds_20261025.md
4241c523b1642964dce27261690828d1a51d3bea720a2130322018af9f5d2690
docs/holographic_bulk_scalar_spectral_review_20261024.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
docs/holographic_bulk_boundary_mode_modular_review_20261024.md
```

The interval 6 W and G review hashes were verified unchanged. This
finishes the assigned scalar-domain and parent-bound challenge. The
concrete advance is a finite BKM tangent form for the actual source and
an identified route to its assembled weak charge; the precise remaining
obstructions are cutoff geometric/form convergence and the independent
physical metric/edge trace, with the isolated-fold limitation retained.

## 10. Final supplement: an explicit scalar modular proof sequence

2026-10-25, bounded follow-up. **Accept S1–S6 of the parent's
[scalar modular mollifier](holographic_bulk_scalar_modular_mollifier_20261025.md),
lines 27–153, including both quantitative constants.** This closes C17
for the particular assembled scalar proof representation specified there.
It does not validate the earlier finite angular/spectral matrices or a
metric/ghost/edge regulator. Sections 1–9 are preserved; their remaining
cutoff qualification is now sharpened for this one explicit sequence.

### 10.1 The standard-representation implementation, and its scale

In the continuum define the automorphism on the right algebra M_R by

```text
sigma_u(O)=exp(iu L) O exp(-iu L),     L=-log Delta,
R_n=exp(-L^2/n^2)
   =integral du [n/(2sqrt(pi))] exp(-n^2 u^2/4) exp(iu L).
                                                               (C19)
```

The parent's `exp(iu K_R) O exp(-iu K_R)` denotes this right-algebra
action. It must not be taken to assert an affiliated one-sided K_R in
M_R, an inner modular automorphism, or a factorized right Hilbert space
with a thermal density matrix. The implementer needed for this proof is
L on the vacuum standard representation. This is a notation qualification,
not a coefficient correction. The parent correctly distinguishes u from
the unit-rapidity variable s=2pi u used for the source's sinh window.

The real even multiplier commutes with J because J L J=-L. It commutes
with all spectral functions of L, including m(L) on its domain; it is a
contraction and converges strongly to I. It fixes Omega and therefore
preserves the source's centering. Applied to the original two-particle
vector it is a function of the SUM of the two modular generators. It is
not two independent endpoint filters. Both endpoints of each same-c
source, its weights, and the original cap/collar data have already been
assembled before this proof approximation is made.

At finite n the tangent vector is an approximation to the original
prepared vector, not literally the unchanged Euclidean insertion. The
parent says this explicitly in lines 103–107. No new physical source
parameter, change of ell/epsilon/R, or independent bilocal source is
introduced by taking this approximation back to its fixed limit.

### 10.2 Algebra membership, Tomita domain, and loss of compact localization

For bounded O in M_R, the Gaussian integral

```text
O_n=integral du k_n(u) sigma_u(O)
```

is a normal weak operator integral in the SAME von Neumann algebra, with
`||O_n||<=||O||` and `O_n Omega=R_n O Omega`. It preserves adjoints. In
fact the original bounded O need not already be analytic: Gaussian
smearing supplies an entire norm-analytic modular element through the
integrable complex translates of k_n. This does not make O_n local in
the original compact spacetime support. The Gaussian samples the full
real modular orbit; wedge-algebra localization is the justified statement.

For self-adjoint O, v=O Omega satisfies the Tomita relation
`S v=v`, with `S=J exp(-L/2)`. Since R_n commutes with J and exp(-L/2)
on their domains,

```text
S R_n v=R_n S v=R_n v.                                   (C20)
```

Thus the approximation respects the real Kubo test space used in C14–C15.
The same statement applies to a Wick-stress vacuum vector with the stated
Tomita/domain property. However, a vector identity by itself does NOT
construct a bounded stress operator, prove essential self-adjointness
of an integrated unbounded field, or establish a new affiliated operator
from a formal Gaussian integral. The parent's lines 50–56 correctly use
vacuum vectors and weak forms for T(g), so none of these stronger claims
is required.

If an operator approximation is desired, start with bounded self-adjoint
algebra approximants whose vacuum vectors converge to the given stress
vector. At fixed n, boundedness of L R_n and m(L)^(-1/2) R_n then gives
convergence of the derivative and Kubo vectors as well. This is a
form-level route; it does not assert that an arbitrary formal unbounded
integral is an affiliated self-adjoint operator. No such additional
construction is needed for the present scalar charge.

### 10.3 BKM convergence and the stated quantitative coefficient

With b from C15, commutation gives exactly

```text
b_n=(1+J)m(L)^(1/2)R_n xi_J=R_n b,
||b_n-b|| ->0,
B_n=||b_n||^2 increases to B_J=||b||^2.                  (C21)
```

In particular this is convergence of tangent vectors in the BKM form,
not merely convergence of their scalar norms. Also J commutes with
|L|, so xi_J in D(L) gives

```text
|||L|^(1/2)b||^2
 <=4 integral |lambda|m(lambda) dmu_xi(lambda)
 <=4[||xi_J|| ||L xi_J||+||L xi_J||^2].
```

For t>=0, `1-exp(-t^2)<=t`: use t^2<=t for t<=1, and 1<=t otherwise.
Setting t=sqrt(2)|lambda|/n in the spectral expression for
`B_J-B_n` proves the parent's constant exactly:

```text
0<=B_J-B_n
 <=4sqrt(2)/n [||xi_J|| ||L xi_J||+||L xi_J||^2].          (C22)
```

No additional exponential modular-energy assumption is needed. This
uses the actual scalar graph-domain bound already proved in C9–C13.
It does not reuse the separate boundary-metric graph theorem as a
scalar-state proof and does not invoke a continuum thermal trace.

### 10.4 The charge error and the geometric defect

For a real compact spacetime tensor test g in the open right wedge,
let v=T(g) Omega. Repeated geometric differentiation transports the
test and all tensor indices; the resulting tests remain smooth and
compact for each fixed derivative. In the stated free theory this
puts v in D(L^2), and in particular in D(L). Define the charges as
the C15–C16 continuum weak-state functionals:

```text
C_n(g)=-2 Re <R_n xi_J, i L R_n v>,
C_J(g)=-2 Re <xi_J, i L v>.                              (C23)
```

Both sides are defined before an initial-slice restriction. The two
mollifiers combine to R_n^2 in the pairing, rather than to a single
R_n. Strong convergence nevertheless gives the stated limit. Splitting
the difference between its two slots and using `1-exp(-x^2)<=|x|`
gives precisely

```text
|C_n(g)-C_J(g)|
 <=2/n [||L xi_J|| ||L v||+||xi_J|| ||L^2 v||].            (C24)
```

This is parent S6; neither the sign nor its factor requires correction.
For v in D(L) without the second derivative, convergence still holds,
but this particular rate need not. The same reasoning supplies the
correctly ordered bra partner through the real part in C23.

The fixed continuum modular derivation commutes with Gaussian smearing.
For stress, its geometric version must smear the FULL tensor test by
the dual Killing transport, including its indices and volume density.
With that convention the derivative vectors agree identically and
Delta_geom=0 for this sequence. A fresh stress test at a merely shifted
center, or one with reset source widths, is not that transported test.
No finite-matrix commutator identity or putative operator delta K_n is
needed: the proof is the continuum C15 form and its derivative C23.

### 10.5 Precisely which ordered limit is now closed

At each fixed smooth spacetime test, take n to infinity first. C21 and
C24 now give a constructive version of scalar C17 with the geometric
generator unchanged. Next restrict the resulting smooth prepared stress
matrix element to the initial slice, using the original cap gap. For
an RT approach, first keep the spacetime tests compactly inside the
wedge; shrink their time support while staying inside, then approach
RT on compact u intervals. Finally exhaust the RT curve using B9's
integrable endpoint bounds. This defines an iterated limit of the
assembled scalar response. It does not require uniform sharp-time or
surface operator norms for the mollified tests.

The constants ||L v|| and ||L^2 v|| in C24 can diverge as the time
test narrows or a tube approaches RT. Thus no simultaneous n/time/tube
limit or uniform RT trace for the n-dependent vectors follows from
C24. This is precisely why the prescribed order is substantive.
The known final scalar charge and its B9 trace are sufficient for the
ordered matrix-element restriction; they do not control boundary
layers in another cutoff or supply the gravitational RT current.

**Disposition:** the parent's explicit mollifier removes the need to
assume C17 for this assembled scalar proof representation. The old
matrix-cutoff comparison, physical metric/edge regulator, isolated
fold's 1/omega limit, and selected gravitational sewing residual remain
outside that result. No source changes, finite thermal state, numerical
checks, agents, or new programme were used in this follow-up.

Reviewed parent input SHA256:
`4e713389722a0fe9dc64e8dfe59a70df25139b48eeb7b5b1981f3bc8c6c9587d`.
The accepted section 1–9 prefix was preserved at SHA256
`9dcd76a907851b4fd776171a65c8b9a4e653d5fb1f8f643f2e4d7e83bc7200c5`.
