# Collapse-inference validation: closed as prior art

Date: 2026-09-21 Europe/London. Approved batch:
[execution record](collapse_validation_execution_20260921.md), implementing
the unchanged [next gate](collapse_inference_validation_next_gate_20260921.md).

## Decision

**ALREADY COVERED. Stop this issue as a discovery branch.** Our conditional
noise-decomposition concern is supported by the sources, but its application
to the specific CSL paper was already explicitly discussed in 2025. The
previous selection report's unknown-novelty status is now resolved negatively.
That earlier report remains unchanged as a historical record.

Decisive source: [Altamura, Vinante and Carlesso2501.08971v2](https://arxiv.org/abs/2501.08971v2),
Physical Review A111,L020203(2025), **PDF p5, SecV, final discussion**, with
**Ref26 on PDF p7** identifying Dai/Miao/Ma2411.17588. The discussion questions
the error-bar-only construction for the same reason we were investigating:
the background estimate depends on phenomenological outgassing assumptions
and quantities such as spacecraft gas pressure are not independently measured.
It distinguishes that situation from experiments with independently controlled
thermal calibration. This is direct paper-specific prior art, not merely a
similar title or generic statistical warning.

We checked the PDF page image because the two-column text extraction puts the
end of the discussion before its beginning. The article's version history
gives v2 on2025-02-25; dynamically rendered HTML dates are not revision dates.
No outreach or public correction was made. Finding that a concern is known
does not invalidate all collapse bounds, detect collapse, or prove a bridge
between GR and quantum mechanics. The later paper discusses CSL explicitly;
applying the statistical principle to a specified DP model still requires its
own dynamical and measurement assumptions.

## Strongest calibration counterarguments checked

| Evidence | What it establishes | What it does not establish here |
| --- | --- | --- |
| Armano2405.05207v3 p7 Eqs3-4; Appendix B | A fitted total white component plus frequency-dependent excess, with a stated spectral likelihood | An independent determination of the environmental share of that white component |
| Armano p8 Eq5 and Fig3 | A gas-physics relation allows pressure to be inferred if the measured plateau is gas dominated | Independent pressure data: the displayed pressure conversion uses that plateau |
| Armano p8 Eq6 and temperature rescaling | A joint phenomenological temperature/time trend describes ordinary-run noise | A fitted uncertainty on a new constant offset, or a validated zero-offset hypothesis |
| Armano cold run, p8 | Additional temperature leverage; noise decreased at lower temperature | The cold run was excluded from that fit because of temperature/data uncertainty; no joint offset bound at the quoted precision is supplied |
| Armano Appendix F1, pp29-30 | An explicit adsorption-model least-squares comparison using measured temperature | Reliable subtraction to the plateau's statistical error: the reported fit has reduced chi-square about2 and problematic physical parameters |
| Cavalleri1107.2520v1 pp1-3 Eqs1,4 and Fig4 | Ground experiments independently measured damping and noise versus controlled pressure, supporting fluctuation-dissipation physics | An independent on-orbit damping/pressure calibration at the time of each spacecraft noise run |

Source links: [Armano et al.](https://arxiv.org/abs/2405.05207v3),
[Cavalleri et al.](https://arxiv.org/abs/1107.2520v1).
The Armano audit uses the actual fitted quantity and the calibration domains;
it does not turn the paper's ordinary-noise interpretation into a claim of
extraordinary unexplained physics. Correlated/uncertain environmental modeling
could support a conditional offset constraint if properly supplied and tested.
No such model has been fitted in this batch.

An earlier warning is also explicit in
[Carlesso et al.1606.04581v3](https://arxiv.org/abs/1606.04581v3), Physical
Review D94,124036(2016), **PDF p6, SecIV**. It distinguishes independently
calibrated thermal subtraction from Pathfinder's uncertain gas pressure and
composition. The later 2025 source makes the connection to the exact 2024
claim, closing the specific novelty question.

## Analytical comparison retained

This is a standard identifiability argument, not a new theorem. No new
numerical experiment or fitted confidence interval is implied.

For total one-sided differential acceleration PSD at run k and frequency i,

```text
Model F: S_ki = E_ki + B_k + C,    B_k >= 0, C >= 0
C -> C + delta, B_k -> B_k - delta, 0 <= delta <= min(B_k)
```

All predicted spectra remain identical. Any spectral likelihood determined
only by those spectra is identical as well. The full covariance model must
be retained if additional channels or correlations are claimed to discriminate
the components; those channels cannot be assumed independent without evidence.

A scientifically stronger model could instead impose

```text
Model T: S_ki = E_ki + b(T_k,t_k;theta) + C
L_total = L_spectrum(data | S) * L_calibration(z | theta,T,t,...)
```

The likelihood product is valid only for appropriately conditionally independent
calibration data; shared-data dependence requires a joint likelihood. Reusing
the measured plateau as both data and independent background calibration is
not such a construction. The actual Armano spectral fit has a high-frequency
minimum likelihood factor as well as low-frequency factors; neither separates
B from C if each is white over those frequencies.

Locally, for an illustrative Gaussian summary model with fixed positive-definite
covariance V and nuisance Jacobian J=db/dtheta, whiten using V=LL^T:

```text
u = L^(-1) * ones
K = L^(-1) * J
I_C,profile = u^T * (I - K*K^+) * u
```

Here K^+ is the Moore-Penrose inverse. This follows by projecting the linearized
residual onto the complement of the nuisance columns. If the background has
a freely varying constant offset, u is in their span and the information is
zero. If it is not in their span, there can be local information about C.
Parameter-dependent covariance, boundary C=0, uncertain T/t, model discrepancy
and nonlinear/global identifiability require additional treatment. This local
Gaussian illustration is not a replacement for Armano's Wishart/Gamma spectral
likelihood and is not a confidence-coverage result. No numerical rank or fit
was performed after the prior-art stopping condition fired.

For a possible calibrated thermal comparison, Cavalleri Eq1 gives the
one-sided force PSD SF=4*kB*T*Re(Z), with viscous Re(Z)=beta. Temperature
and dissipative response must be determined independently at the relevant
conditions. For independent masses, the one-sided differential acceleration
power is (SF1+SF2)/M^2. Cross forces require their cross spectrum instead.
Relative generalized force/torque conventions in other papers introduce
additional factors; do not transfer a number between conventions unchanged.

## What remains valid, and what was not computed

The later rotational paper takes a conservative all-observed-noise budget
in SecIII rather than the fitted-background error alone. Its angular-
acceleration to relative-torque conversion is PDF Eq10. We have not
independently rederived its complete torque kernel or reproduced its exclusion
curve, and we do not certify it as the strongest available bound in2026.

Its Ref14 is Carlesso et al., New Journal of Physics20,083022(2018), not the
2016 paper. Therefore our previous 2016-number reproduction must not be called
the current best translational bound or the replacement for the disputed
2024 number. No empirical replacement DP/CSL limit is produced here.
The conservative spectrum upper-budget principle remains a control, subject
to measurement uncertainty and its stated collapse-model assumptions.

## Execution against the five steps

1. Calibration audit completed for the cited source sections and the directly
   relevant ground-calibration paper. No exhaustive instrument certification.
2. Three new primary full texts checked, within the cap of four. Exact
   paper-specific prior art found; remaining allowance left unused.
3. Analytical comparison documented above. A calibrated model can break the
   free-background degeneracy, but no empirical calibrated fit was claimed.
4. **Synthetic cases skipped: zero new cases.** The explicit prior-art stop
   condition fired. No numerical specification, fit, coverage test or new
   science test suite was launched to expand a closed novelty claim.
5. Decision completed: already covered; preserve as a known limitation and
   do not continue this objection as a discovery programme.

Three new PDFs+receipts: **3,022,718bytes**; counted cumulative acquisition:
**2,196,477,411bytes**. No raw telemetry, paid work, installation, author-code
execution, publication, outreach or deletion. PDF conversions exited zero
without warnings. No acquisition failure/retry occurred. No numerical workers
were launched; downloads were serial. No between-turn background work claimed.
Source-reading time was not separately instrumented; checkpoint tools record
their own verification time, not human-equivalent research effort.

## Reproducibility and next decision

The source/equation/decision ledger is
`data/index/collapse_validation_audit_v1.json`. Versioned PDFs and retrieval
receipts are under `data/raw/physics-bridge-references/collapse-validation-v1/`.
Text extracts and two inspected page images are under
`data/derived/collapse-validation-v1/`. A small checkpoint and its verification
receipt are under `data/verification/collapse_validation_*`.

```bash
.venv/bin/python scripts/fetch_collapse_validation_sources.py
.venv/bin/python scripts/checkpoint_collapse_validation.py
```

The first command verifies cached sources without network or science runs and
writes a fresh receipt report. The second verifies frozen dependencies and all
five cited PDF payloads, then archives only the bounded evidence set and checks
every member. The full historical science suite is not rerun: no science
implementation changed. This archive supplements earlier backups, not replaces
them. Local hashes establish byte identity, not scientific correctness.

The next research action is **reselection**, not another prerequisite batch
for this known objection. Any proposed replacement must identify a specific
claim beyond its nearest prior result, supply a controlled theory-to-observable
map or a new useful mathematical restriction, and identify what independent
measurement or derivation could disprove it. Do not automatically reopen the
stopped transfer/filter/Mercury branches or resume the incomplete black-hole
correction without its novelty/control gate. A new candidate is not selected
by this report; the broad GR/quantum objective remains unfinished.
