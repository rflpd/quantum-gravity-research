# Generator Consistency Check

Audit pinned2502.03489v2, PDF AppendixB(B6-B11), HTML equations30-35.
This prerequisite supersedes a numerical Tilloy-Diosi implementation this batch.
Do not conflate the added mu population-transfer example with the original
Tilloy-Diosi theory. No empirical claim, novelty claim or external review.

For c=x+iy and dc/dt=a c+b conjugate(c), the real matrix must be
[[Re(a+b),-Im(a-b)],[Im(a+b),Re(a-b)]]. PDF B11 prints a plus in the upper
right. Check literal versus derived matrix at a=-1+i,b=0,c=i, plus general
complex tests. Preserve both rather than silently repairing source equations.

Population example: dc/dt=(-lambda+i omega)c, dp/dt=2(mu1 x-mu2 y), trace1.
Freeze lambda=omega=1/s, t=.001s, epsilon=.01; three mu pairs(.1,0),(0,.1),
(.1,.1)/s. Initial p=1-epsilon^2, c=epsilon sqrt(1-epsilon^2)*(mu1-i mu2)/|mu|.
This is a normalized pure state. Compute full3x3 real matrix exponential and
independent closed solution; require agreement<1e-12. Compute determinant at
80-digit precision as roundoff control. mu=0 is the valid dephasing control.
Numerical violations must be<-1e-8, not tiny negative eigenvalues.

Analytic test: at this initial state, determinant derivative is
(1-2p)*2|mu| epsilon sqrt(1-epsilon^2)+2lambda epsilon^2(1-epsilon^2).
For any nonzero finite mu and finite lambda, the negative O(epsilon) term
dominates positive O(epsilon^2) as epsilon->0. Therefore this generator is not
positive on all qubit states for nonzero mu under exact basis-state fixing.
Bounded coherence/stable eigenvalues alone do not establish positivity.
Approximate leakage or a restricted domain would require a different model.
