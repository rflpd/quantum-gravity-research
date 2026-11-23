# Cutoff entropy norms and mixed moment control

September30 UTC / October1 London,2026. Working derivation, not externally reviewed. Same scalar
field, local quench, boundary conditions and approximation order as the
[common algebra construction](holographic_continuum_domain_argument_20260930.md).
Two advances are distinguished: actual L4 membership at finite spectral
cutoff, and a uniform bound on mixed Wick expressions. Their identification
in the continuum operator algebra remains a separate proof obligation.

## A sourced contraction and our application

[Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4), Theorem2.3, fixes
the state-relative Lp embedding. Proposition3.12 contracts these norms
under positive trace-preserving maps. The construction after Eq16 also
gives a state-preserving transpose map for restriction to a subalgebra.
The archived text at these statements and their proofs was reread. The
application to the spectral algebra below is our argument, not a new
theorem attributed to the paper.

Let phi be faithful normal on M, h its Haagerup density, and A a self-adjoint
operator affiliated with M. Write N=W*(A), an abelian spectral algebra,
phi_N=phi|N, h_N its density, and R for the phi-transpose of restriction.
The source construction implies, for bounded a in N,

```text
R(h_N^(1/2) a h_N^(1/2)) = h^(1/2) a h^(1/2),
R(h_N)=h,
||R(k)||_(p,phi) <= ||k||_(p,phi_N).
```

To verify the first line, pair both sides with arbitrary b in M and use
the defining transpose identity. Since N is abelian, h_N commutes with a;
cyclicity of the L1 pairing gives the displayed equality. No conditional
expectation preserving phi onto N is assumed or needed.

Consequently, for bounded real a in N,

```text
||h^(1/2) a h^(1/2)||_(p,phi) <= phi(|a|^p)^(1/p).
```

If phi(|A|^p)<infinity, take spectral truncations a_m of A. Their classical
Lp Cauchy property in N and the contraction construct a unique element
S_phi(A) in Lp(M,phi), also converging in L1. The bound persists. This
defines an unbounded embedding by a Banach-space limit instead of assuming
that a formal product of density powers is already a measurable operator.
For positive A, the L1 image is the positive functional associated to
J A^(1/2) Omega; monotone truncations verify this characterization.

## Apply it to the physical cutoff

Let chi_T be the chiral spectral cutoff from the preceding batch. Define
X_T with the cut-off exact scalar creation and annihilation coefficients.
Let Y_T be its imaginary modular translate sigma_(i/2)(X_T), understood
on the common finite-particle domain. Explicitly, in the phase-fixed mode
convention,

```text
Y_T = integral chi_T g [exp(L)b^* + exp(-L)b],
g=a F(1-q)/sqrt(q),
U_T=Y_T Y_T^*,
A_T=U_T-N_T I,
N_T=||X_T Omega||^2.
```

The bounded frequency support and the previously checked infrared weights
make the creation and annihilation smearings elements of the thermal
graph domain. Their natural closed linear combination is affiliated with
M, and its adjoint is defined on finite-particle vectors. Use this closed
Y_T, so U_T=Y_T Y_T^* is positive self-adjoint. Repeated action on Omega
has only finitely many particles and finite Gaussian moments. In particular
phi(|A_T|^4)=||A_T^2 Omega||^2 is finite for each fixed T.

The embedding lemma gives S_phi(A_T) in L4(M,phi). We must still identify
this functional; a finite norm alone would not do that. The standard-form
relation supplies the identification without an uncut operator:

```text
Y_T^* Omega = Delta^(1/2) X_T^* Omega,
J Y_T^* Omega = J Delta^(1/2) X_T^* Omega = X_T Omega.
```

Every modular power here is defined: the cutoff field creates only bounded
modular-frequency one-particle vectors from Omega. The second equality is
the Tomita relation. The functional S_phi(U_T) equals the vector functional
of J Y_T^* Omega. One can see this using the polar decomposition of Y_T:
the commutant partial isometry relates that vector to J U_T^(1/2) Omega
and leaves its functional unchanged on its support. Therefore

```text
S_phi(A_T)=psi_T-N_T phi=delta_T,
||delta_T||_(4,phi)^4 <= phi(|A_T|^4) < infinity.
```

This establishes L4 membership and the physical identification for EVERY
finite spectral cutoff, within the written argument. It does not identify
the sharper, previously computed Wick expression with that L4 norm.

## Why the ordinary moment bound is not enough

The upper bound phi(|A_T|^4) is an ordinary reference expectation, not the
modularly weighted fourth moment K4. It has60centered Wick pairings with
all modular separations zero. In the real phase-fixed convention all
contractions are nonnegative. One pairing alone gives

```text
phi(A_T^4) >= [phi(Y_T Y_T^*)]^2 [phi(Y_T^* Y_T)]^2
            = N_T^2 [phi(Y_T^* Y_T)]^2.
```

For example, label the eight slots0,...,7 as Y,Y*,Y,Y*,Y,Y*,Y,Y* and
take pairs (0,7),(1,6),(2,5),(3,4). All are between different centered
blocks. The second contraction diverges as T tends to infinity. At fixed
k in any bounded nonzero-width interval and large positive omega, Stirling
asymptotics give its positive integrand proportional to
omega^(2d-2) exp(2b omega+2v k); b>0. The chiral cutoffs exhaust this region.
Since N_T tends to1, the ordinary fourth-moment upper bound diverges.

This does NOT show that the true L4 norm diverges. It shows why the
ordinary-moment shortcut cannot establish its uniform bound. The imaginary
thermal shifts in the existing K4 calculation cannot be dropped.

## Mixed cutoff Wick moments

For S>=T decompose Y_S=Y_T+Y_H with H the spectral band chi_S-chi_T.
This split is special: both projections commute with q and n, so the
Araki-Woods covariance is block diagonal. All retained/added cross
contractions vanish. This is NOT an assertion that arbitrary finite wave
packets diagonalize the thermal state. The centered difference is

```text
A_S-A_T = Y_T Y_H^* + Y_H Y_T^*
          + Y_H Y_H^* - N_H I.
```

Every quadratic block contains at least one H slot. In the four-block Wick
expansion, centering removes internal pairings. Each surviving pairing of
the8slots has4edges. Color each edge retained or added, because its two
endpoints must lie in the same spectral region. Every block must be
incident to an added edge. Thus added edges form an edge cover of the
four-block graph and there must be at least two of them.

There are12pairings with two doubled edges between paired blocks, and
48pairings whose block graph is a four-cycle. Independently of the slot
enumeration, their edge-cover generating polynomials are

```text
12 (2z+z^2)^2 + 48 (2z^2+4z^3+z^4)
 = 144 z^2 + 240 z^3 + 60 z^4.
```

Hence444colored terms survive, with144containing two added contractions,
240containing three, and60containing four. This positive expansion avoids
subtracting nearly equal large fourth moments to estimate a small tail.

## A uniform physical tail estimate

Use the previously derived physical contraction

```text
C(tau,e)=a^2/[sin(pi tau-e s_plus/2) sin(pi tau-e s_minus/2)]^d,
tau in {1/4,1/2,3/4}, e in {-2,0,2}.
```

Its normalized chiral integrand is the product of the same gamma-tilted
probability densities used in the last batch, now with angles
theta_plus=pi tau-e s_plus/2 and theta_minus=pi tau-e s_minus/2.
The spectral cutoff remains reflection symmetric, so the previous
Chernoff estimate applies to its omitted fraction.

Put eta=pi/4-max(s_plus,s_minus)>0. All these angles lie between eta
and pi-eta. Each single-coordinate two-sided tail is at most
2^(d+1) exp(-eta T). The union bound for the two coordinates gives

```text
epsilon_T=min(1,2^(d+2) exp(-eta T)),
C_H(tau,e) <= epsilon_T C(tau,e),
C_T(tau,e) <= C(tau,e),
C_max=a^2/sin(eta)^(2d).
```

The first inequality holds for every added band S minus T, independently
of S. Consequently the mixed centered Wick expression obeys

```text
Wick4(S minus T)
 <= C_max^4 [144 epsilon_T^2+240 epsilon_T^3+60 epsilon_T^4].
```

It tends to0 exponentially at fixed physical parameters and is uniform
in the upper cutoff S. If the outstanding L4/Wick identity is supplied,
this immediately makes {delta_T} L4 Cauchy. The prior L1 limit then
identifies its limit as the actual physical delta=psi-phi, and the full
fourth moment is the existing K4. This last implication is CONDITIONAL.

## The remaining operator identity

In a finite faithful matrix model, for self-adjoint A,

```text
W4=h^(1/8) A h^(1/8),
W4^2 <-> Delta^(1/8) A Delta^(1/4) A Omega,
||W4||_4^4 = ||Delta^(1/8) A Delta^(1/4) A Omega||^2.
```

At finite spectral cutoff the right-hand vector is well defined also in
our doubled Fock representation: A is a quadratic field polynomial with
bounded frequency transfer and every vector in that expression has finite
particle number and bounded modular-frequency support. Its Wick expansion
is the previously calculated expression. But this does not alone prove
that the vector represents the square of the L4 element constructed by
the spectral-algebra contraction. That requires a closed-product or
approximation argument in the Haagerup algebra. The matrix identity is
verified below as an algebra control, not substituted for that proof.

Next establish this identification, including the mixed A_S-A_T case.
Do not declare uniform L4 convergence from the conditional bound alone.
The continuum Hessian Q=BKM D2 identification remains required after it.
