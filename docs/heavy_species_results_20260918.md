# Many Heavy Species: Conditional Reach Remains Small

Date: 2026-09-18. Continuation under the user's explicit instruction to keep
working until stopped or a genuinely significant finding is established.
This batch is complete; the larger research goal remains active.

**Result:** multiplying the matched heavy-field contribution by additional
species does not yield an order-one normalized lifetime shift while satisfying
the selected positive collective-loop screen. The absolute rho envelope is
**5.076525e-10** for the two saved Schwarzschild fundamental responses.
This is not a universal species bound, a detector limit or a new discovery.

## Derivation

Use the [previous matched coefficient](heavy_curvature_results_20260918.md).
For real scalars, complex scalars and full Dirac fields let w_i=1,2,-4,
respectively. N_i is a nonnegative integer, u_i=m_i M and v=kappa4/M.
The known one-loop contribution is

```text
alpha = sum_i N_i*w_i*v^2/(241920*pi^2*u_i^2).
g_i = N_i*abs(w_i)*(u_i*v)^2/(16*pi^2) >= 0
G_proxy = sum_i g_i
alpha = sum_i sign(w_i)*g_i/(15120*u_i^4).
```

We deliberately define G_proxy as a positive degree-weighted measure; it is
not a beta function which may cancel between fields. It is a chosen loop
power-counting diagnostic, not a calculated bound on all quantum diagrams.

If every u_i>=u_min and G_proxy<=eta, the triangle inequality immediately gives

```text
abs(alpha) <= sum_i g_i/(15120*u_min^4)
           <= eta/(15120*u_min^4).
```

With u_min=10 and eta=0.01, `abs(alpha)<=6.613757e-11`. This argument allows
arbitrary masses/multiplicities satisfying those conditions; no grid search
or fabricated spectrum is needed. Extra conditions such as kappa4*m_i<=0.1
can only shrink this selected domain. We have not shown that the positive
proxy condition is necessary for all UV theories, or sufficient to certify
their complete EFTs. A cancellation in a renormalized coupling does not by
itself prove the proxy is irrelevant, nor does the proxy rule out every
theory with cancellations.

## Ringing Envelope

Reuse the same two chi=0, Q=0, ell=2, n=0 responses and 0.001 diagnostic
component padding. Neither modes nor numerical errors were recalculated.

| Parity | Padded abs(rho/alpha) | abs(rho) envelope | Proxy necessary for abs(rho)>=1 |
| --- | --- | --- | --- |
| minus | 6.285891 | 4.157335e-10 | 2.405387e7 |
| plus | 7.675706 | 5.076525e-10 | 1.969852e7 |

The last column is about two billion times the chosen proxy ceiling, not an
estimate of the actual number of particles in nature. It only states a
necessary condition from this inequality. rho=|Re(omega0)|delta_tau is the
prior conjectural order-one reach measure, not a fractional lifetime shift
or an instrumental detection threshold. Numerical padding is not rigorous.

## Controls

Five explicitly frozen arithmetic fixtures use v=0.001. Single real and
Dirac fields recover their expected relative weight -4. Four equal-mass
real fields plus one Dirac field give exact zero alpha, but a positive loop
proxy. That familiar coefficient cancellation is not a complete supersymmetric
theory or a statement that every quantum correction vanishes.

The mixed-mass fixture (two real fields at u=10, three Dirac fields at u=20)
passes the selected screens and the triangle inequality. The negative control
with 10,000 Dirac fields at u=10 has G_proxy=0.02533030>0.01; its formal
coefficient is retained, but its within-screen prediction is null. No rejected
control was silently accepted to increase the effect.

## Decision And Next Work

Do not run a multiplicity scan of this heavy/local, weak-collective-loop
mechanism. Under its declared assumptions it does not reach the target.
The actual spectrum, independent UV cubic term, complete error and all
observational likelihoods remain unknown.

Next bounded task under the standing approval: investigate the finite-mass,
frequency-dependent response where mM is not large. Require a physically
appropriate retarded kernel, conservation/gauge checks, a specified quantum
state and a recoverable heavy-mass limit before any black-hole mode claim.
Barvinsky-Vilkovisky's form factors are a method lead, not a supplied retarded
RN solver. A quantum-corrected background with an unrelated test-field wave
equation is not automatically a quantum-corrected gravitational QNM.
No light-field, nonlocal or near-extremal calculation has run yet.

## Reproducibility

- Frozen config: `config/discovery_heavy_species_v1.json`, SHA256
  `e40138989fa105a933ae49e7e10bbed8e8a1345064aff2a1154ca700ba38a642`.
- Contract SHA256: `7847253c940f53c6b6f7aed44fe519b87c638f054f2f79e99ec2c886a5ff8a1d`.
- Script: `scripts/heavy_species_reach.py`, SHA256
  `ce35d97ccb45129b9d076e43c35908e051cf3756cd5133308e0fc7ff28085781`.
- Ledger: `data/derived/heavy-curvature-v1/species_20260918T170233751244Z.json`,
  SHA256 `247ece7a93116d180a22d68a1d2e8987e3319ad711ee88cf2bf27b09e733e724`.
- Five fixtures, two response envelopes, one worker; 0.002759 s excluding
  imports; 4,751-byte output. No new acquisitions; cumulative retained source
  acquisition stays 2,170,455,133 bytes.
- **224 main software tests pass in 1.275 s**, including six new collective
  tests and the earlier twelve matching tests. Separate ringdown/native
  suites not rerun. All tests passed on first execution.
- No new mode solve, author program, fit, holdout, MCMC, installation, paid
  work, outreach or deletion. Older frozen records remain unchanged. Logs:
  `data/verification/discovery_heavy_species_*20260918.log`.

```bash
.venv/bin/python scripts/heavy_species_reach.py --run
.venv/bin/python -m unittest discover -s tests -v
```

This is our algebraic application of the previously sourced coefficients;
not a result attributed as new to their authors and not a completed novelty
audit. The absolute triangle envelope is elementary, not a new gravity law.
