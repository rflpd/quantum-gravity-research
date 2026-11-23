# Finite-Map Positivity Audit

Independent proof uses measurement effects, not the previous state determinant
derivative. For any linear positive trace-preserving qubit map Phi, define
E=Phi^dagger(|L><L|). Then0<=E<=I. If both basis populations are preserved,
E has diagonal(1,0); positivity of E forces its off-diagonal entry to vanish.
Hence the output left population equals the input population for every state.
This requires only positivity, not complete positivity or a Markov semigroup.

If basis leakage probabilities are l0=1-E00,l1=E11, determinant constraints give
|E01|^2 <= min((1-l0)l1,l0(1-l1)). This is a necessary finite-map restriction,
not a sufficient characterization of a full channel. It permits nonzero
population/coherence mixing if populations are not exactly preserved.

Use a real unitary rotation at angles0,.001,.1rad as a valid scope control:
l0=l1=sin(theta)^2, |E01|^2=l0(1-l0), saturating the bound. This illustrates
why O(t^2) leakage can accompany O(t) coherent transfer without violating
positivity. Do not extend the exact-fixing no-go to arbitrary small leakage.

For the frozen lambda=omega=1/s example and t=.001s, let
q=(mu1+i mu2)*expm1((-1+i)t)/(-1+i). The effect of the literal generator is
[[1,conj(q)],[q,0]], which has determinant-|q|^2. Three frozen mu pairs from
the prior check must fail effect positivity. Construct its minimum-eigenvector
input and verify the independently evolved output left probability is negative.
No random scan, external data or theory-discovery claim. Tolerance1e-12;
invalid probabilities must be below-1e-10. Keep prior artifacts immutable.
