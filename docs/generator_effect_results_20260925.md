# Independent Finite-Map Check

## Proof Without The ODE

Let Phi be a linear positive trace-preserving map on all qubit states, and
P=|L><L|. Its adjoint sends this measurement to E=Phi^dagger(P), satisfying
0<=E<=I. This follows because its expectation in every input state is a valid
output probability. If both basis states retain their populations, E00=1 and
E11=0. A positive2x2 matrix with those diagonal entries has E01=0. Thus E=P:
the output left population equals the input left population for EVERY state.

This independently confirms that exactly basis-fixed positive evolution cannot
have the proposed nonzero coherence-to-population terms. It does not require
complete positivity, a semigroup, numerical differentiation, or small-time
expansion. It is elementary known operator reasoning, not a novel theorem.

## Finite Witnesses

For the earlier lambda=omega=1/s generator at t=.001s, the adjoint effect is
E=[[1,conj(q)],[q,0]], q=(mu1+i mu2)*expm1((-1+i)t)/(-1+i).
Its determinant is exactly-|q|^2. Eigenvector inputs constructed from E give
negative left-output probabilities when evolved using the independently
implemented real matrix exponential:

- mu=(.1,0) or(0,.1): probability -9.9900048985e-9.
- mu=(.1,.1): probability -1.9980009597e-8.

Effect eigenvalues and evolved probabilities agree within4e-24. These are
mathematical counterexamples, not experimental observations. The earlier
80-digit determinant checks remain a separate roundoff safeguard.

## Exact-Fixing Scope Is Essential

If leakage is allowed, E has diagonal(1-l0,l1), and the necessary restriction is

    |E01|^2 <= min((1-l0)l1, l0(1-l1)).

Nonzero leakage can permit nonzero coupling. Real unitary rotations at angles
0,.001,.1rad satisfy and saturate the bound with l0=l1=sin(theta)^2. Therefore
one must not apply the exact-fixing result indiscriminately to approximate
two-state models or claim that arbitrary population/coherence mixing is invalid.
In particular, O(t^2) leakage can accompany O(t) mixing. The inequality controls
one measurement effect and is NOT sufficient to prove an entire map positive.

## Verification And Disposition

Six focused tests pass: three new effect tests and three previous generator
tests. Previous artifact hashes and current inputs/code/test/protocol hashes
verified. No full workspace suite rerun. Saved all witnesses and scope controls
in data/derived/generator-effect-check-v1/. No external review, sent messages,
empirical fitting, new data acquisition or active jobs.

The compact review note is docs/asymmetric_generator_review_note_20260925.md,
UNSENT. Local independent checks are not independent external validation and
do not meet the overall goal's discovery/completion criterion. Stop further
counterexample grids; the sign and exact-positivity issues are established
locally with clear scope. Return to the original Tilloy-Diosi model source and
its actual regularized generator, keeping it separate from the added mu example.
