# Photon-response identifiability check

Date: 2026-09-26. Status: analytic conditional result with synthetic controls,
not measured evidence for quantum gravity, a novelty claim, or external review.

## Question and result

Can energy-band integration or detector response distinguish propagation delay
from an otherwise unrestricted energy-dependent source emission history? No,
under the pure time-shift model below. This closes the proposed detector-response
rescue of the local GRB timing analysis; it does not invalidate all LIV tests.

Let S(E,u) be an arbitrary nonnegative observer-frame source intensity, K a
known distance factor, a the propagation coefficient, and q(E) its energy law.
The detected intensity in channel c is

```
lambda(c,t) = B(c,t)
            + integral dE R(c|E,t) Aeff(E,t) S(E,t-a*K*q(E)).
```

For any change da, set a_new=a+da and

```
S_new(E,u) = S(E,u+da*K*q(E)).
```

The incoming intensities are identical pointwise. Consequently the folded
intensities, expected counts in any fixed observing window, and point-process
likelihoods are identical. Any parameter-independent time redistribution also
preserves the equality. Temporal translation preserves positivity and full-time
normalization. Multiple bursts do not fix this if each has its own unrestricted
S: each history can absorb its own K-dependent shift.

This argument assumes source histories remain admissible after translation.
Independently known emission timing/support, restricted justified source models,
or linked images of the same source with different propagation paths can break
that assumption. Propagation-dependent absorption or other non-delay physics is
outside this model. Finite observing windows alone do not break the equality.

## Numerical evidence and limits

Script: `scripts/grb_response_invariance.py`.
Output: `data/derived/grb-response-invariance-v1/report.json`.
Both inspected against the current worktree on this date.

Six synthetic controls cover linear/quadratic energy laws and three distance
factors. They integrate a two-pulse energy-dependent source over four broad
energy responses with time-dependent exposure. Compensated intensities agree
within 1.590e-16 relative maximum error. Holding the source fixed instead gives
relative maximum differences from 0.003579 to 0.050269. These controls illustrate
the algebra and demonstrate sensitivity when the identifying assumption is
imposed. They are NOT a Fermi response model or real photon analysis. No extra
dataset was downloaded or posterior sampled for this check.

## Consequences and next evidence gate

Close further unrestricted-source timing replays: extra photons, workers, or
detector detail cannot resolve an exact model ambiguity. Preserve the existing
published-likelihood critique separately; this general argument does not itself
show a publication error or refute a source-restricted bound.

A brief primary-literature screen found that switching to polarization is not
automatically source-independent either. The abstract of
[Wei and Wu (2020)](https://arxiv.org/abs/2006.11528) explicitly assumes an unknown
but constant intrinsic polarization angle. Algebraically, if instead the
intrinsic complex linear polarization P_src(E)=Q+iU is unrestricted, then
P_obs(E)=exp(2i*a*f(E))*P_src(E) is invariant under a change da accompanied by
P_src_new(E)=exp(-2i*da*f(E))*P_src(E). This preserves polarization magnitude and
physical Stokes positivity. It is a conditional identifiability observation,
not a criticism of explicitly conditional published tests.

The next useful gate is an independently justified source restriction or an
observable whose relevant source nuisance cannot absorb the effect. Do not
launch a polarization fit just by imposing a constant angle for convenience.
Before choosing a new route, inspect prior route-specific records to avoid
repeating completed work. No claim that all quantum-gravity observables share
these degeneracies is warranted.

## Continuation audit

The preceding user-facing status turn was no progress under the goal's formal
definition: it changed no research state. This batch inspected the existing
script/report, completed the missing analytic record, and closed a specific
unproductive next action. The broad objective remains incomplete. No external
contact, discovery claim, or running computation is associated with this batch.
