# Reduced Map Qualification

## Batch Decision

The previous goal turn made progress by evaluating the conditional sensitivity
and rejecting an unsupported scalar-to-Dirac substitution. This batch checks
the proposed initial-correlation question against prior work and the local
archive. It is not a new physical obstruction or a new quantum-gravity model.

The September 22 `relational_closure_results_20260922.md` already demonstrates
loss of dynamical information under reduction. Do not build another Bell/GHZ
toy example to rediscover that result. Its eight tests were rerun successfully,
and `data/derived/relational-closure-v1/result.json` still has SHA256
73d617d060e34c4cd45b42f297d753be3898e937686e81770d5fbe20cfe528c5.
Those tests do not validate any gravitational clock transformation.

## Literature Qualification

[Buscemi, 1307.0363v3](https://arxiv.org/abs/1307.0363v3), Theorems 1-2,
relates a tripartite Markov-state condition to reduced CPTP descriptions for
all joint isometries, with the stated reference-system and preparation-family
hypotheses. Initial correlations are not by themselves a prohibition on CP
dynamics. The all-evolutions quantifier is stronger than a test for one fixed
physical evolution. We must not infer failure of a specific evolution merely
from failure to establish that universal condition.

PDF retained as `data/raw/reduced-map-source-v1/buscemi.pdf` with acquisition,
size and checksum in `receipt.json`. The theorem statements were read locally,
not inferred solely from the abstract.

[Vacchini and Amato, Scientific Reports 6, 37328](https://www.nature.com/articles/srep37328)
also stresses compatibility domains and nonunique CP extensions. Its online
abstract/introduction were inspected; no local full-text receipt is claimed.

## Operational Criterion

Here is the elementary finite-dimensional linear-algebra criterion we should
use before a reduced-state fit. Let V be the linear span of an allowed joint
preparation family. Define F(X)=Tr_E X and G(X)=Tr_E'(U X U^dagger), with a
specified joint evolution U and initial/final subsystem choices. A linear map
Lambda on F(V) satisfying G=Lambda F exists exactly when

    ker(F restricted to V) is contained in ker(G restricted to V).

Necessity follows by applying Lambda to zero. For sufficiency, define
Lambda(F(X))=G(X); two representatives differ by ker F, so the definition is
unambiguous. This establishes linear well-definedness on the span, not positivity
or a CPTP extension to every density operator. On the physical preparation
family alone, the corresponding necessary single-valuedness test is that equal
initial marginals have equal final marginals. Extending beyond its compatibility
domain is a separate assumption. No new theorem is claimed.

For a hypothesised subsystem change W, an original family rho tensor tau_E
becomes W(rho tensor tau_E)W^dagger. One must transform the full family and
observables, rather than independently resetting a fixed bath in the new split.
If W mixes the factors it CAN create correlations; it need not always do so.
For a product W_S tensor W_E, the family remains product with the appropriately
transformed fixed bath. Neither situation has yet been established for the
actual relational clock change. In field theory, a finite-dimensional tensor
factorisation or unitary W itself needs justification; it is not supplied here.

## Stop And Next Gravity-Specific Check

Close the generic initial-correlation literature question. No additional toy
channel, CP-map sweep or generic information-loss simulation is warranted.
Do not promote an uncomputed correlation to a flaw in the relational paper.

The remaining actionable test is perturbative: use the explicit two clock
constructions in 2206.06397v1, including Appendix A.II.2, to identify how their
physical matter/gravity variables differ and at what order in the gravitational
coupling. Determine whether transforming an initially product preparation can
alter reduced dynamics at the order retained by the published master equation,
or only beyond it. Preserve the distinction between a change of gauge and a
change of physical reference fields. If no admissible transformation is derived,
record that limitation and stop the clock-repair route rather than inventing W.
No observational fit, discovery or independent external validation in this batch.
