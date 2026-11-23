# Conditional continuum transfer of the entropy remainder

September30,2026. Working mathematical argument, not externally reviewed.
This is a conditional lemma explaining what remains to connect the
[physical modular moment](holographic_modular_moment_results_20260930.md)
to the full continuum entropy. The physical hypotheses below are NOT
declared satisfied merely because the spectral integrals converge.

## Assumptions to establish

Let M have a faithful normal reference state phi and a normal state psi.
Let delta=psi-phi, viewed as a self-adjoint normal functional.

1. M has an increasing net of unital FINITE-DIMENSIONAL subalgebras M_i
   whose union generates M. All states below are actual restrictions of
   the SAME phi and psi, not independently constructed cutoff states.
2. delta belongs to L4(M,phi), with ||delta||_(4,phi)^4 equal to (or bounded
   by) the physical K4 just computed. This requires identifying domains
   of the modularly shifted, unbounded field products.
3. To apply the result to our existing output, identify the resulting
   continuum Hessian with the previously derived scalar spectral D2.

Assumption1 is a hyperfinite-approximation hypothesis. It is not justified
by merely calling the model a free field, by increasing matrix size, or
by citing results about FREE Araki-Woods factors from free probability.
Those are different algebras from the bosonic CCR algebra here.

## Established source ingredients

[Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4), section2.2,
Example2.4 and Eq5, gives the finite-density realization and monotonicity
in p of the state-relative Lp norms. Proposition3.12 shows restriction
to a subalgebra contracts these norms. The archived source was read at
these statements and their proofs.

[Hiai1805.02050v1](https://arxiv.org/html/1805.02050v1), Theorem4.1(iv)-(v),
gives monotonicity under restriction and convergence along increasing
generating subalgebras. Applied to f(x)=x log x, this is the required
relative-entropy convergence. Versioned HTML was read, PDF not archived.

These sources supply norm contraction and entropy convergence, not an
automatic verification of assumptions1-3 for our unbounded scalar state.

## Conditional derivation

Let delta_i,phi_i be the restrictions. For each i define D2_i by the
finite-dimensional BKM Hessian. The bound already derived here gives,
for0<=epsilon<=1,

```text
|D(phi_i+epsilon delta_i || phi_i)-epsilon^2 D2_i|
 <= (epsilon^3/2) ||delta_i||_(4,phi_i)^3
 <= (epsilon^3/2) ||delta||_(4,phi)^3.
```

Faithfulness of phi implies faithful restrictions. The path is a convex
combination of normal states, so it is positive throughout this interval.
The second inequality is precisely the source's norm contraction, applied
to the signed functional delta, not a putative operator cutoff.

Data processing at every epsilon>0 implies D2_i is nondecreasing as the
subalgebra grows, by taking the finite-state epsilon-to-zero limit.
The scalar logarithmic-mean inequality

```text
(log x-log y)/(x-y) <= 1/sqrt(xy), x,y>0
```

in the reference eigenbasis gives

```text
0<=D2_i <= (1/2)||delta_i||_(2,phi_i)^2
         <=(1/2)||delta||_(4,phi)^2.
```

Hence D2_i has a finite limit Q. Hiai's convergence theorem then allows
the i-limit at FIXED epsilon, with the uniform cubic estimate unchanged:

```text
|D(phi+epsilon delta || phi)-epsilon^2 Q|
 <= (epsilon^3/2)||delta||_(4,phi)^3.
```

It follows, after this limit, that Q is the one-sided continuum quadratic
coefficient. Setting epsilon1 gives |D(psi||phi)-Q|<=K4^(3/4)/2 under
assumption2. The uniform estimate justifies this order of limits; we have
not interchanged derivatives and an uncontrolled cutoff limit.

Assumption3 is essential before substituting our previously computed D2
for Q. The existence of an abstract coefficient Q is not that identification.

## Physical verification still required

One possible route to assumption2 is to smear and spectrally cut off X in
one common quasifree KMS representation, show the corresponding centered
state differences are Cauchy in L4 using mixed modular Wick moments, and
also show convergence in L1 to the normalized physical one-particle state.
The two limits must agree by the continuous L4-to-L1 inclusion. This is a
proposed proof route, NOT a completed argument. Products containing cutoff
differences, affiliation, closure, and the definition of the chosen Weyl
algebra must all be supplied.

The physical two-point Laplace integrals are finite in the verified strip
max(s_plus,s_minus)<pi/4. That is promising evidence for domination of
mixed moments, but does not by itself verify affiliation or identify the
normal functional. The exact normalization integral must remain intact.

If a compatible finite-dimensional approximating net is unavailable or
unproved for the chosen algebra, either establish the appropriate CCR
structural result with a primary source or extend the finite-state
inequality directly in noncommutative Lp spaces. Do not silently weaken
the target algebra. The current branch remains mathematical feasibility
work under the original goal, not a claim of newly discovered physics.
