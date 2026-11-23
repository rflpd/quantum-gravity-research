# Clock Repair Closure

## Outcome

Previous turn qualified reduced-map existence and avoided duplicating known
information-loss tests. This batch inspected the explicit gravity equations.
No admissible quantum transformation of the preparation family between the two
clock constructions was derived. Close this as an unqualified repair route, not
as an inconsistency of the source or an impossibility theorem. The earlier Dirac
ordinary-translation result remains a separate, precisely limited statement.

## Source Check

Retained source: `data/raw/relational-reservoir-sources-v1/clocks.pdf`,
[2206.06397v1](https://arxiv.org/abs/2206.06397v1).
Appendix A.II.2, pp.68-69, identifies the same radiative transverse-traceless
variables in both constructions. The displayed Hamiltonians differ in scalar
self-interaction. Eqs. A.II.19-20 give matter-dependent coordinate relations but
explicitly suppress coupling/convention factors. Eq.3.10 has a sqrt(kappa)
matter-bath coupling and kappa times the matter-only self-interaction. Eq.4.52
has a leading dissipative contribution proportional to kappa.

Page 69 was rendered locally and visually checked against the text extraction.
The suppressed factors are not a PDF extraction error. Do not use the displayed
coordinate relation as a fully normalised quantum state-transformation operator.
Online PDF retrieval failed in this batch; the retained version remained usable.

## Conditional Power Counting

Our bookkeeping, with formal expansion parameter e and e^2=kappa, is

    H = H_S + H_E + e V + e^2 U_S,
    Tr_E(V tau_E) = 0.

Assume the same leading free Hamiltonians, the same V, a fixed product initial
state rho_S tensor tau_E, and a regular finite-time perturbative expansion.
At order e^2, the reduced generator contains both

    -i e^2 [U_S, rho_S]
    -e^2 integral ds Tr_E [V(t), [V(s), rho_S tensor tau_E]].

Changing U_S changes the coherent term at the retained order. If one includes
e^2 U_S in the system propagator inside V(t), its correction is O(e^2) at fixed
time, so its effect in the displayed second-order kernel starts at O(e^4).
Thus formal equality of leading bath kernels does NOT imply equality of the
whole reduced dynamics or equivalence of relational observables.

This calculation is not uniform in times growing as inverse powers of e, and
does not justify exchanging weak-coupling, infinite-time or secular limits.
It applies only under the stated product-preparation identification, not to an
uncomputed physical clock transformation.

If a transformed initial state has a correlation contribution
chi=e^r chi_r with vanishing marginals, the interaction-picture reduced equation
also has the initial-correlation term

    -i e Tr_E [V(t), chi] = O(e^(r+1)).

For r=1 it can affect the retained e^2 order; for r>=2 this particular term
starts later. Vanishing marginals remove the free Hamiltonian contribution.
The actual r and coefficient have NOT been established for these clock choices.
Counting explicit classical factors without the canonical normalisation and
state map is insufficient. This rules out neither possibility.

## Decision And Next Batch

There is no demonstrated bath inconsistency, new noise prediction, or improved
Dirac model here. No additional toy simulation, clock sweep or observational
fit is warranted. Reopen only with an explicit normalised canonical/quantum
map and matched physical preparations/observables, or a new primary derivation
that supplies them. No additional data was downloaded in this batch.

Return to a physically distinct question: can nonlinear environmental coupling
alter the tiny linear-model sensitivity while remaining perturbatively valid?
The previously located primary lead is arXiv:2605.25936. Next inspect its actual
Hamiltonian, expansion parameters and claimed enhancement before implementing
anything. A known toy-model correction alone will not qualify as a discovery
or justify a data campaign. Overall goal remains open.
