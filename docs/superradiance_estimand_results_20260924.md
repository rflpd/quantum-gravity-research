# Superradiance estimand comparison

Date: 2026-09-24. Status: bounded comparison completed; no discovery.
Previous turn was progress: the generic novelty claim was rejected using
version-checked primary sources. This batch compared the specified equations.

## Source mapping

[Hoof et al., 2406.10337v2](https://arxiv.org/html/2406.10337v2), Sec. 4,
Eqs. 20-23, weights measured black-hole posterior samples by an allowed-region
indicator. Sec. 5 uses particle-parameter priors and posterior credible regions.
We inspected the printed construction, not the released implementation.

[Witte and Mummery, 2412.03655v3](https://arxiv.org/html/2412.03655v3),
Sec. III, Eqs. 76-78, specifies initial-condition priors and a present-spin
likelihood after finite-time evolution. The mass measurement is folded into
the initial-mass weight and removed from the likelihood under their stated
small-mass-change approximation. The authors explicitly discuss this choice.
Their spin weighting and evolution assumptions also matter. No numerical
boundary or rate calculation was independently reproduced in this batch.

## Mathematical comparison

Use local notation, not the papers' parameter-name conventions. Let lambda
denote particle parameters, x measured present black-hole parameters, z initial
conditions, and E_lambda(z) an evolution map. The respective constructions
have the schematic forms

    A(lambda) = integral p_ref(x|D) I_allowed(x,lambda) dx
    B(lambda) = integral L(D|E_lambda(z)) pi_initial(z) dz.

The second expression is schematic: measurement-conditioned weights must be
handled consistently with the likelihood actually used, as in the cited mass
prescription. They cannot silently be treated as independent data.

For a genuinely data-independent initial prior, its pushforward p_E(x|lambda)
would give B = integral L(D|x) p_E(x|lambda) dx. With
p_ref(x|D) = L(D|x) pi_ref(x)/Z_ref, the first expression is

    A(lambda) = integral L(D|x) pi_ref(x) I_allowed(x,lambda) dx / Z_ref.

Equality up to a lambda-independent factor for arbitrary likelihoods would
require the corresponding integration measures to be proportional. A
normalized evolved distribution does not generically equal an unnormalized
prior restricted by an indicator. This is a model-definition distinction,
not evidence that a paper's fitted values are incorrect.

In particular, if one CHOOSES a truncated generative prior,

    C(lambda) = integral pi_ref(x) I_allowed(x,lambda) dx
    p_trunc(x|lambda) = pi_ref(x) I_allowed(x,lambda) / C(lambda),

then its marginal likelihood is Z_ref*A(lambda)/C(lambda), not merely
Z_ref*A(lambda). This conditional alternative is not asserted to be the
intended physical model of either paper. The unnormalized indicator can also
be used as a compatibility factor in a joint model, but then it changes the
effective marginal prior on lambda. These interpretations must not be mixed.
Support and normalization conventions are prerequisites to comparing contours.

## Decision

The cited formulas do not establish a matched-assumption disagreement.
Therefore no numerical reproduction is launched under the previous gate.
We have NOT explained the reported low-mass factor difference, established a
missing-factor bug in author code, or shown which inference is preferable.
Both analyses describe Bayesian constructions; a Bayesian/frequentist label
alone is not an adequate explanation.

Close this statistical-comparison detour. Reopen only with a precisely matched
physical model and a demonstrable implementation or inference discrepancy, not
because another toy example could illustrate the same normalization point.
No additional superradiance data acquisition, installation or sweep is justified
by this batch. This conclusion does not exclude future physical superradiance
questions or imply all quantum-gravity research is blocked.

Next research selection should prioritize an explicit untested physical
prediction and a feasible observable, rather than another reproduction-only
inference audit. The local heavy-curvature result and prior nulls remain intact.

No new source files, computation jobs or empirical results. Source ledger
unchanged at 4,290,866,493 bytes. Ultimate research goal remains unresolved.
