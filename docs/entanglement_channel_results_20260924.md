# Entanglement channel attribution: bounded assessment

Date: 2026-09-24. Status: standard-model identifiability result, not discovery.
The preceding user-facing goal explanation was a status restatement, not
research progress. This batch revalidated the existing calculation and assessed
a concrete intervention against primary literature.

## Reproducible result

Run from the project root:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/entanglement_channel_identifiability.py
```

Exact replay passed for `data/derived/entanglement-channel-v1/identifiability.json`.
The model is H t / hbar = (g+b) Z tensor Z, initially |++>, with unitary
evolution and no decoherence. Complete state tomography cannot separate g
from b: the density matrix depends only on their sum. At total phase 0.37,
negativity is 0.3371439558140726, agreeing with |sin(2*0.37)|/2.
The full-state derivative matrix has rank one at both tested finite-difference
steps (1e-5 and 5e-6). Trace, positivity and zero-phase controls pass.

This is an exact degeneracy by construction, not evidence that all physical
nuisances share gravity's response. No classical mediator was constructed.
No measurement, new gravity theory, apparatus simulation or sensitivity
forecast was performed. Numerical replay is not independent scientific review.

## Physical intervention and its limitation

Conducting screening between two masses is an established proposal, not a new
idea: [van de Kamp et al., 2020](https://arxiv.org/abs/2006.06931)
propose reducing their direct Casimir interaction. Abstract-level inspection
only in this batch; no reproduction of their numerical feasibility estimates.

[Bulling et al., arXiv:2604.22593v1](https://arxiv.org/html/2604.22593v1)
analyze particle-shield interactions and shield vibrations, including a
non-gravitational entangling channel. Their model omits patch potentials and
some material-specific decoherence. The inspected introduction and setup
therefore rule out treating screening as a nuisance-free switch; they do not
establish a universal impossibility result. Header version date is 24 April
2026; rendered manuscript date is 24 August 2026. Quantitative thresholds and
the full dynamical calculation have NOT been independently reproduced here.

Our local algebraic inference, conditional on an unwrapped phase model:

    y1 = g + b
    y2 = g + s*b + c

Here s is a calibrated attenuation of the original unwanted interaction, c is
an additional shield-induced coherent phase, and geometry/time are assumed
fixed so that g is unchanged. With c known and s != 1,

    g = (y2 - s*y1 - c)/(1-s).

With c unknown, the two-by-three response matrix has a null direction
(delta_g, delta_b, delta_c) = (1, -1, s-1). Thus two configurations do not
identify gravity even if s is known. This is elementary parameter counting
and explicit algebra, not a new result about any particular apparatus.
Real shield dynamics may require more than an additive phase c; that makes
this model a necessary caution, not a validated likelihood.

For fixed known s, phase-error covariance C12, and an independent calibration
of c, linear propagation gives

    Var(g) = (Var(y2) + s^2*Var(y1) - 2*s*C12 + Var(c))/(1-s)^2.

Uncertainty in s and correlations with the calibration require additional
terms. Shield insertion can change trajectories and gravity phase as well;
these cannot be assumed away in an actual experiment. A numerical forecast
without measured calibration inputs would not establish feasibility.

## Decision and next gate

No production fit is authorized by this assessment. No experimental dataset
or calibrated control response has been identified locally for this setup.
Do not run arbitrary toy-parameter sweeps or interpret entanglement alone as
gravity attribution. The next useful bounded task is to inspect the cited
paper's dynamical-shield response for a measurable auxiliary observable that
constrains the contaminating channel independently of the entanglement signal.
Require a physical response equation, explicit nuisance assumptions and a
public calibration/data path before starting numerical inference. If absent,
retain this as experiment-design context rather than a discovery search lane.

No scientific-source files downloaded this batch; cumulative local acquisition
accounting unchanged at 4,290,866,493 bytes. Web pages were inspected, not
archived as verified local source snapshots. No long-running job started.
The overall quantum-gravity objective remains unresolved and active.
