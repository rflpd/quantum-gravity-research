# Common continuum algebra and physical state

September30,2026. Working derivation by this agent; not externally reviewed.
This addresses the first hypothesis of the
[conditional transfer lemma](holographic_entropy_continuum_transfer_20260930.md).
It does NOT establish its L4 hypothesis or identify its limiting Hessian.
The model remains the same free scalar, d=3/2, standard reflecting AdS3
boundary condition, one-primary-particle quench, and leading G^0 order.

## Source ingredients

[Derezinski, math-ph/0511030v2](https://arxiv.org/abs/math-ph/0511030v2),
Theorem4, supplies the regular finite-dimensional CCR representation up to
multiplicity. Theorem40(1),(4),(6),(12) supplies the bosonic Araki-Woods
fields, covariance, faithful vacuum state when gamma is injective, modular
operator, and KMS identification. These are established results, not ours.
The archived arXiv PDF has different pagination from the publisher copy:
Theorem4 is on printed page12 and Theorem40 on pages41-43.

[Hiai, 1805.02050v1](https://arxiv.org/abs/1805.02050v1), Theorem4.1(iv)-(v),
supplies entropy monotonicity and convergence for restrictions to increasing
generating unital subalgebras. This does not require our finite-mode spaces
to be invariant under thermal time evolution. Its theorem does not turn
arbitrary cutoff states into restrictions. The construction below is our
application of these source results.

## One fixed algebra

Let H=L2((0,infinity) x R, d omega d k/(2pi)^2). Let
q=exp(-2pi omega) and n=q/(1-q), as multiplication operators. On the
doubled symmetric Fock space F=Gamma_s(H direct-sum conjugate(H)), set

```text
D = Dom(n^(1/2)),
j(f) = ((1+n)^(1/2)f, n^(1/2) conjugate(f)),
M = { W_F(j(f)) : f in D }'',
phi(A) = <Omega,A Omega>.
```

Use the Weyl normalization of the source consistently. The induced
symplectic form is the ordinary imaginary H inner product: the n terms
cancel between the two summands. The norm controlling strong Weyl
continuity is ||f||_D^2=integral(1+2n)|f|^2. This graph norm matters at
omega=0. An ordinary L2-dense set alone would not justify this step.

Both q and 1-q have zero kernel, though neither has a uniform inverse.
The source theorem makes Omega cyclic and separating, so phi is a faithful
normal state. Its modular operator is Gamma(q direct-sum q^(-1)). No trace
density matrix on the full continuum algebra is assumed. The algebra is
the thermal left-wedge mode algebra used in the existing calculation,
not an algebra for arbitrary interacting quantum gravity.

## Compatible finite dimensional subalgebras

Choose a countable graph-norm-dense collection of smooth compactly
supported complex test functions away from omega=0. Such a collection
exists by truncation and local L2 approximation; the weight is positive
and locally bounded above and below there. Perform ordinary H
Gram-Schmidt, discarding dependent elements. Each resulting e_j is in D,
and its finite spans have exactly the same union of spans as the original
collection, hence remain graph-norm dense.

Put F_r=span_C(e_1,...,e_r), and let B_r be its Weyl von Neumann algebra
inside M. This is a regular representation of the nondegenerate
2r-dimensional real CCR. Stone-von Neumann gives a type I factor
B_r isomorphic to B(L2(R^r)), with a possible multiplicity space in the
ambient representation. Orthogonal one-mode symplectic subspaces commute;
the finite-mode theorem identifies B_r with the spatial tensor product of
the first r one-mode factors B_j. This identification respects the
inclusions B_r subset B_(r+1). Correlated phi restrictions are allowed:
neither independence of the state nor frequency eigenvectors are assumed.

In each one-mode factor choose any increasing rank-m projections P_(j,m)
converging strongly to I. Inside that factor define

```text
E_(j,m) = P_(j,m) B_j P_(j,m) + C (I-P_(j,m)),
M_r = tensor product over j=1,...,r of E_(j,r),
```

with identity in the ambient multiplicity space. E_(j,m) is isomorphic to
Mat_m direct-sum C and has the SAME unit as B_j. If a block is A with tail
lambda, its larger-rank block is A direct-sum lambda*I; the tail stays
lambda. Hence E_(j,m) subset E_(j,m+1), and M_r subset M_(r+1) unital.
This is not the nonunital corner P B P alone.

For bounded T in B_j, P_(j,m) T P_(j,m) is in E_(j,m) and converges strongly
to T. Thus the union of M_r generates every one-mode B_j, and hence every
B_r. Graph-norm density plus strong Weyl continuity then generates M.
Consequently {M_r} is an explicit increasing finite-dimensional unital
generating sequence. Its states are the actual restrictions phi|M_r and
psi|M_r, not newly constructed thermal states at each rank. Hypothesis1
of the conditional lemma is thereby supplied for this mode algebra.

## Physical state without an uncut excitation operator

Use the already derived exact mode coefficients, after the same
state-preserving phase rotations. Write s_plus,s_minus in (0,pi),
b=(s_plus+s_minus)/2, v=(s_minus-s_plus)/2, L=b omega+v k,
a=(sin(s_plus) sin(s_minus))^(d/2). With the established spectral F,

```text
u=(1-q) a F exp(L),
v_coefficient=(1-q) a F exp(-L)/q,
h_plus=(1+n)^(1/2)u,
h_minus=n^(1/2)v_coefficient.
```

Complex conjugations in the second Fock sector follow the chosen smearing
convention. They do not affect the norms or cutoff argument. In the
phase-fixed convention these coefficients are real and nonnegative.
The doubled one-particle vector h=(h_plus,h_minus) has squared norm

```text
integral a^2 F^2 (1-q) [exp(2L)+exp(-2L)/q] = 1.
```

This is the prior exact physical normalization, not the norm of a small
selection of modes. Thus xi=a_F^*(h)Omega is a unit vector in F and
psi(A)=<xi,A xi> defines a normal state on M. The Araki-Woods creation and
annihilation formulas reproduce the old thermal contractions and the
published mode coefficients. This identifies the state at the same free
field approximation order; it does not assert an interacting equality.

In particular, do NOT assume the formal uncut expression
X=integral(u b_L^*+v_coefficient b_L) is a densely defined closable operator.
The annihilation smearing has a much stronger high-frequency weight than
its action on Omega. Existence of X Omega alone does not settle its domain
or affiliation. The vector definition above needs no such assumption.

## Cutoffs and a quantitative normal state limit

Use chiral coordinates x=(omega+k)/2, y=(omega-k)/2 and define chi_T as
the indicator of |x|,|y|<=T within omega>0. For finite T, u_T=chi_T u
and v_T=chi_T v_coefficient belong to D: omega and k are bounded, while
both coefficients are O(sqrt(omega)) at omega=0 for bounded k. Their
thermal graph integrands are locally integrable. The corresponding
cutoff fields act on the finite-particle domain, and

```text
xi_T=X_T Omega=a_F^*(chi_T h)Omega,
N_T=||xi_T||^2,
psi_T(A)=<xi_T,A xi_T>,
delta_T=psi_T-N_T phi.
```

psi_T is positive with mass N_T, not a unit state unless normalized.
delta_T is centered. For 0<=epsilon<=1,
phi+epsilon delta_T=(1-epsilon N_T)phi+epsilon psi_T is a unit state.
Since chi_T increases to1, xi_T tends in vector norm to xi, N_T tends
to1, and delta_T tends to delta=psi-phi in normal-functional norm.
These cutoff vectors are NOT the finite-algebra restrictions above.
Both constructions live in the same representation but serve different
purposes.

Here is an explicit bound, derived from the exact spectral normalization.
With

```text
f(omega,k)=|Gamma(d/2+i x) Gamma(d/2+i y)|^2/Gamma(d)^2,
F^2=2^(2d) f/(4 sinh(pi omega)),
```

the norm integrand is proportional to
f[exp((pi-2b)omega-2v k)+exp(-(pi-2b)omega+2v k)]. Reflecting
(omega,k) to (-omega,-k) converts it to one full-plane integral. The
chiral Jacobian is2, and the exponent becomes
(pi-2s_minus)x+(pi-2s_plus)y. The normalized density therefore factors as
p_(s_minus)(x) p_(s_plus)(y), where

```text
p_s(x)=|Gamma(d/2+i x)|^2 exp[(pi-2s)x]/Z_s,
Z_s=2 pi Gamma(d)/(2 sin s)^d.
```

Because chi_T is invariant under the reflection, N_T is exactly the
product of the two probabilities |x|<=T under these chiral densities.
Their moment generating function, using the same gamma Laplace identity,
is [sin(s)/sin(s-theta/2)]^d for -2(pi-s)<theta<2s. Markov's inequality
with theta=s and theta=-(pi-s) gives

```text
P_s(|x|>T) <= E_s(T)
 = (2 cos(s/2))^d exp(-s T)
   +(2 sin(s/2))^d exp[-(pi-s) T],
e_T = min(1,E_(s_plus)(T)+E_(s_minus)(T)),
1-N_T <= e_T,
||delta-delta_T||_(M_*) <= 2 sqrt(e_T)+e_T.
```

The last line follows from the vector-functional inequality
||omega_xi-omega_eta|| <= (||xi||+||eta||)||xi-eta|| and
||xi-xi_T||^2=1-N_T, plus centering. For each fixed positive radius these
bounds vanish as T grows. Uniformity all the way to radius0 at fixed T is
NOT claimed: the needed bandwidth grows as the angles shrink. This is a
physical reason not to fix a small mode list and call it the full state.

## What is still missing

Normality, a common algebra, and a compatible finite-dimensional sequence
are now supplied by the written construction. Numerical tests challenge
its finite block identities and tail estimate, not the infinite-algebra
proof itself. No external replication or novelty claim is implied.

L1 convergence is not enough for entropy continuity, and it does not
identify the previously computed modular Wick expression with an L4 norm.
Next establish the cutoff signed functionals in state-relative L4, justify
the imaginary modular products in that space, and prove their L4 Cauchy
property. Only then may the conditional entropy lemma be applied. After
that, its abstract Q must still be equated to the computed BKM spectral D2.
The full continuum entropy bound therefore remains UNPROVED in this batch.
