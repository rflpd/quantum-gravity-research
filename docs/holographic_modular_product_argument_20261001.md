# Closed modular product and continuum entropy norm

October1,2026 London. Working proof by this agent, not externally reviewed.
This supplies the operator-product step left open in the
[cutoff L4 argument](holographic_cutoff_lp_argument_20260930.md). The scope
remains the specified free scalar local quench at leading G^0 order.

## The domain criterion

The source is [Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4),
AppendixA.1, EqA.3 and the domain characterization immediately before it.
In its standard Haagerup L2 representation, with faithful reference density
h and modular operator Delta, for0<=alpha<=1/2 it says:

```text
k in Dom(Delta^alpha)
 iff there exists k' in L2 with h^alpha k = k' h^alpha;
in that case Delta^alpha k = k'.
```

Products here are in the measurable-operator algebra; no inverse density
is needed in this characterization. We also use its Theorem2.3 embedding,
Proposition3.12 contraction, and standard Lp Holder multiplication. These
are sourced ingredients. The limiting argument below is our application.

## Bounded observable identity

For bounded self-adjoint a in M define

```text
u_a=h^(1/4) a h^(1/4),
w_a=h^(1/8) a h^(1/8).
```

Holder gives u_a in L2, w_a in L4 and w_a^2 in L2. With Omega=h^(1/2),
the criterion applies to k=a Omega and k'=u_a because
h^(1/4) a h^(1/2)=u_a h^(1/4). Thus
u_a=Delta^(1/4) a Omega. Next put k=a u_a and k'=w_a^2. All products
contain only bounded a and positive density powers, and associativity gives

```text
h^(1/8) a u_a
 = h^(1/8) a h^(1/4) a h^(1/4)
 = w_a^2 h^(1/8).
```

The same domain criterion now proves

```text
w_a^2 = Delta^(1/8) a Delta^(1/4) a Omega.
```

This proves the identity on a general von Neumann algebra, not merely in
a finite matrix representation. Boundedness of a is used before passing
to unbounded observables.

## Unbounded extension with graph convergence

Let A be self-adjoint and affiliated with M. Assume

```text
phi(|A|^6) < infinity,
u = Delta^(1/4) A Omega belongs to Dom(A).
```

The first assumption implies all the lower moments used below are finite.
Define a_m=A 1_(|A|<=m), m>0. The spectral-algebra contraction from the
preceding batch constructs S_phi(A) in L4(M,phi) and in L2(M,phi).
Its Haagerup representatives are limits

```text
u_m=h^(1/4) a_m h^(1/4) -> u_hat in L2,
w_m=h^(1/8) a_m h^(1/8) -> w in L4.
```

In fact the L2 limit identifies u without presuming its modular domain:
a_m Omega tends to A Omega and the bounded identity gives
Delta^(1/4) a_m Omega=u_m. Closedness of Delta^(1/4) implies
A Omega in Dom(Delta^(1/4)) and u_hat=u. Only the additional condition
u in Dom(A) must be checked separately.

Here is the estimate that controls the unbounded multiplication step:

```text
||u_m-u||_2 <= phi(|a_m-A|^2)^(1/2)
             <= m^(-2) phi(|A|^6)^(1/2),
||a_m(u_m-u)||_2 <= m^(-1) phi(|A|^6)^(1/2) -> 0.
```

The first inequality is exactly the spectral-algebra L2 contraction, and
the second follows pointwise from x^2 1_(|x|>m)<=|x|^6/m^4. Since
u in Dom(A), spectral calculus also gives a_m u -> A u. Hence

```text
k_m=a_m u_m -> A u in L2.
```

For every m the bounded result identifies Delta^(1/8) k_m=w_m^2. Holder
supplies convergence of the images:

```text
||w_m^2-w^2||_2
 <= (||w_m||_4+||w||_4) ||w_m-w||_4 -> 0.
```

Closedness of Delta^(1/8) now applies to both convergent graph coordinates.
It proves A u in Dom(Delta^(1/8)) and

```text
w^2=Delta^(1/8) A Delta^(1/4) A Omega,
||S_phi(A)||_(4,phi)^4
 = ||Delta^(1/8) A Delta^(1/4) A Omega||_2^2.
```

This is the required closed-product identity. It does not move an
unbounded operator through a limit without control. A fourth-moment-only
tail estimate would not supply the displayed vanishing bound on
||a_m(u_m-u)||; the stronger finite moment is doing actual work.

## Check the physical single cutoff

For fixed finite T, take A_T=Y_T Y_T^*-N_T I as defined in the preceding
batch. Y_T is a closed affiliated linear combination of scalar creation
and annihilation fields with bounded frequency support. Its action on
particle sectors obeys the ordinary Fock estimate proportional to
sqrt(n+1). The quadratic A_T maps finite-particle vectors into finite-
particle vectors, with an estimate proportional to n+1. In particular
Omega is in the domain of every power, so phi(|A_T|^6)<infinity.

A_T Omega has at most two particles, with bounded individual modular
frequencies. Delta^(1/4) multiplies its one-particle spectral coordinates
by bounded factors on that support and does not change particle number.
The resulting u is a finite-particle vector in Dom(A_T). This supplies
both hypotheses of the unbounded extension at each fixed T. None of
these ordinary-moment constants need be uniform in T.

The prior standard-form identification gives S_phi(A_T)=delta_T. Therefore
its actual L4 norm equals the norm of the modular vector, not merely a
formal Gaussian expression.

## Mixed cutoffs without an unbounded difference assumption

To transfer the mixed Wick bound we also need a norm identity for
delta_S-delta_T. A difference of two self-adjoint unbounded operators
cannot simply be declared self-adjoint. Instead, for real r>=0 define
U_r by the closed positive form

```text
q_r(xi)=||Y_S^* xi||^2+r||Y_T^* xi||^2
```

on the common form domain (for r=0 use only the first domain). This domain
is dense since it contains finite-particle vectors, and it is complete in
the form graph norm since the two Y^* are closed. The associated positive
self-adjoint U_r is affiliated with M. It agrees with
Y_S Y_S^*+r Y_T Y_T^* on the finite-particle domain. Put
A_r=U_r-(N_S+r N_T)I.

Finite-particle estimates again verify the sixth-moment and modular-domain
hypotheses. For positive b in M, evaluating q_r on J b^(1/2) Omega and
using commutant affiliation shows that the positive embedded functional
of U_r is psi_S+r psi_T. Centering gives

```text
S_phi(A_r)=delta_S+r delta_T.
```

Consequently its Haagerup representative is w_S+r w_T. The closed-product
identity holds for every r>=0. Both sides of

```text
Tr(w_S+r w_T)^4
 = ||Delta^(1/8) (A_S+r A_T)
            Delta^(1/4) (A_S+r A_T) Omega||^2
```

are degree-at-most-four real polynomials in r. On the right the products
are evaluated on the finite-particle domain; no unbounded difference
closure is needed to define these vectors. Equality on r>=0 forces equality
of their coefficients, hence equality also at r=-1. This supplies the
mixed L4 norm identity without the unjustified self-adjointness assumption.

## Identify the Wick expression

At fixed cutoff write the modular vector as
sigma_(-i/8)(A) sigma_(-3i/8)(A) Omega. Its squared norm is the expectation
of four A factors at imaginary modular positions3/8,1/8,-1/8,-3/8.
Common imaginary translation by3/8 gives positions3/4,1/2,1/4,0 used in
the existing modular-moment calculation. This continuation is justified
for the cutoff field polynomials by bounded frequency support and finite
Gaussian moments; Omega is modular invariant. Centering removes internal
Wick pairs. Thus the single-cutoff norm is exactly the60-pairing expression,
and the mixed norm at r=-1 is the444colored-term expression already derived.

The global phase rotations and real nonnegative coefficient convention
are the same as in the pinned exact-mode calculation. No newly diagonalized
thermal approximation or independent reset of cutoff states is introduced.

## Remove the spectral cutoff

The prior analytic mixed bound therefore now applies to the actual norm:

```text
||delta_S-delta_T||_(4,phi)^4
 <= C_max^4 (144 epsilon_T^2+240 epsilon_T^3+60 epsilon_T^4), S>=T,
epsilon_T=min(1,2^(d+2) exp[-eta T]),
eta=pi/4-max(s_plus,s_minus)>0.
```

It proves L4 Cauchy convergence. Continuous inclusion into L1 and the
previous physical normal-functional limit identify the L4 limit as
delta=psi-phi. Each cut-off contraction tends to its full positive spectral
integral within this strip. The finite60-term Wick sum then converges to
the previously computed K4. Norm continuity gives

```text
delta in L4(M,phi),   ||delta||_(4,phi)^4=K4.
```

This establishes hypothesis2 of the conditional entropy transfer lemma.
Together with the prior common-algebra construction, that lemma now yields
a finite continuum coefficient Q and

```text
|D(phi+epsilon delta || phi)-epsilon^2 Q|
 <= (epsilon^3/2) K4^(3/4), 0<=epsilon<=1.
```

In particular the previously derived uniform R^9 envelope bounds the
remainder around Q in the stated small-radius range. This is a mathematical
result for the specified field/state/order, subject to review of the full
argument. It is not a theory of quantum gravity or empirical confirmation.

## Remaining requirement

Q has NOT yet been identified with the physical spectral D2 used in earlier
reports. It is defined by increasing finite-algebra Hessians, or equivalently
the one-sided continuum entropy coefficient supplied by the uniform bound.
Until Q=D2 is proved, do not apply the numerical D2-relative error ratios
as certified full entropy errors. That Hessian identification, the same-order
physics synthesis and novelty/external-review assessment remain outstanding.
