# Causal-Filter Pilot: Results And Pivot Decision

Date: 2026-09-17. **ALL FIVE APPROVED BATCH STEPS COMPLETE.**
Classification: **KNOWN_CONTROL / SYNTHETIC_METHOD_AUDIT**.
Decision: **STOP expanding the filter branch; PREPARE the contrasting
quantum-mediation question.** No new physics, new theorem or published-paper
error is claimed. The original ten-step discovery programme is not complete.

## What Was Run

The [five-step plan](discovery_next_steps_20260917.md) was approved. We fixed
the implementation choices without changing the original proposal, verified
independent limits, ran the complete stress matrix, independently checked
stored scores, and made the stop/pivot decision. See the
[implementation contract](discovery_filter_implementation_20260917.md) for
the source-to-code mapping and derivation.

Science output:
`data/derived/discovery-filter-v1/run_20260917T104549757994Z/`.
Artifact verification:
`data/derived/discovery-filter-v1/run_20260917T104826613498Z/`.

The synthetic truth was `g(w)=1/(1-(w+0.2i)^2)`. We used the frozen three
windows, three grids, two tail completions, three deterministic controls and
eight measurement-noise seeds: **198 histories and 990 saved iteration rows**.
All **48 independent control checks** passed. There was no failed science
attempt, no omitted case, and no post-result parameter/tolerance change.

This is a test of an explicitly discretized response-filtering rule, not a
full holographic reconstruction, a gravitational observable, or new data
about astronomical black holes. The input functions have known answers by
construction. Their frequency and response units are dimensionless.

## Main Quantitative Results

Below: N=1025 cell centres; full-window relative L2 errors as percentages.
Noisy-input entries are means over the eight fixed seeds. The exact-tail
oracle supplies additional truth outside the measured window; it is not an
algorithm that infers those tails from the observed data.

| Half-width W | Completion | Raw noisy error | After 1 pass | After 50 passes | Noiseless-input error after 50 |
| --- | --- | ---: | ---: | ---: | ---: |
| 4 | Zero | 7.229% | 4.535% | 9.270% | 9.114% |
| 4 | Exact-tail oracle | 7.229% | 4.446% | 1.858% | 0.401% |
| 8 | Zero | 10.216% | 6.286% | 4.323% | 3.513% |
| 8 | Exact-tail oracle | 10.216% | 6.284% | 3.006% | 1.577% |
| 16 | Zero | 14.447% | 8.882% | 6.714% | 5.855% |
| 16 | Exact-tail oracle | 14.447% | 8.884% | 6.631% | 5.751% |

For W=4 with zero completion, iteration 50 was worse than iteration 1 in
**all eight paired seeds**. Its error range was 9.149%-9.396%, versus
4.332%-4.655% after one pass. With oracle tails, all eight instead improved.
For W=8 and W=16, iteration 50 improved the **full-window** error over one
pass for every seed under both completions. Thus the evidence does not
support a blanket claim that repetition is always harmful or always useful.

The scoring region matters. For W=16, zero completion, the central [-2,2]
mean noisy error increased from **3.045% to 5.700%** between iterations 1 and
50, even though full-window error decreased. All central and edge-inclusive
scores are retained; none was chosen after the fact as the only outcome.

![Noise and bias](../data/derived/discovery-filter-v1/run_20260917T104549757994Z/bias_and_noise.png)

### Refinement And Contaminants

At W=4, noiseless distortion after 50 passes under zero completion was
10.697%, 9.216% and 9.114% as N increased from 257 to 513 to 1025. The
corresponding oracle values decreased from 5.725% to 1.575% to 0.401%.
This is evidence distinguishing truncation/tail effects from discretization
error in this test, not a proof of a continuum error bound.

At fixed N, increasing W also coarsens the grid, so it does not isolate the
effect of more frequency coverage. The larger noiseless oracle bias at W=16
is consistent with that resolution tradeoff. Wider-window full L2 noise scores
also include more noisy frequency range; do not compare them as if the
underlying sampling experiment were identical.

![Grid refinement](../data/derived/discovery-filter-v1/run_20260917T104549757994Z/refinement.png)

The ideal periodic zero-mean projection was idempotent to 1.22e-15; repeating
it to iteration 50 changed the one-pass result by at most 2.47e-14. An ideal
causal contaminant survived to 3.15e-15 residual. These reproduce known
identities, not new laws. In the finite-window test, the coherent-contaminant
gain after 50 passes was 0.931, 0.989 and 0.987 for W=4,8,16 respectively at
N=1025. This gain subtracts the identically filtered noiseless baseline; it
does not mistake tail-induced baseline bias for contaminant removal. Equal
gains across the two tail variants are expected because the fixed affine
oracle term cancels in that difference.

## Adversarial Interpretation And Novelty Check

The strongest counterargument to an overbroad criticism is present in our
own results: repetition can reduce actual noisy-data error, including without
oracle tails. A finite-window implementation is not the ideal full-line
projector. Bias, interpolation and noise reduction must be assessed jointly;
the exact identity alone does not invalidate every iterative procedure.

We rechecked the cached [Fan-Yang source](https://arxiv.org/abs/2511.12886v2),
section 4 and conclusion, against the source ledger. It already considers
noise, truncation and filtering. The earlier audit also identifies older
finite-window inverse-problem literature. Our discretization, decaying
response model and oracle completion have not been matched to the authors'
implementation or their CFT UV subtractions. We cannot turn our numerical
warning into a demonstrated failure of their particular published figures.

**What is established locally:** this specified filter can distort an exact
signal and can improve or worsen noisy truth error depending on window,
resolution, completion and scoring region. We now have reproducible controls
for detecting those effects. **What is not established:** a novel information
bound, a new reconstruction theorem, an error in a published calculation,
or any implication that GR or quantum mechanics is violated.

The novelty comparison was repeated using the cached papers and existing
ledger, not a new exhaustive online search. No additional source was fetched.
An author implementation and a more complete specialist novelty review remain
missing. These gaps are reasons not to claim novelty, not reasons to keep
scanning the same toy family indefinitely.

## Decision And Prepared Next Question

The batch achieved its operational objective but did **not** meet the threshold
for `CANDIDATE_NEW_RESULT`. Stop expanding this filter branch. Reuse its tests
when a later inference genuinely needs them; do not launch a full metric fit
simply because unused compute budget remains.

Prepared alternative, **PROPOSED / NOT EXECUTED**:

**For fixed, operationally defined interferometer subsystems, which calibrated
bound on coherent matter transfer, together with the measured postselection
success rate, can bound a false-positive entanglement witness without
assuming that endpoint leakage alone bounds the whole interaction?**

The first task in any later batch is to fix the allowed matter Hamiltonian,
initial state, local readout algebra and selected measurement branch. Start
from the existing B1-B4 comparison in the source ledger. A population-transfer
probability is not silently identified with a norm bound on the full quantum
channel. Additional restrictions on coherent phases, hidden modes or virtual
processes must be explicit and physically defensible.

The general product-unitary result, diffusion-induced mode entanglement,
species/barrier controls and standard channel-continuity bounds are prior
work. A useful extension must connect an actual calibration to a quantitative
witness bound in a stated class; otherwise reject it as another known toy
demonstration. We have no apparatus/calibration data, and this question's
novelty and experimental reach remain unresolved. No alternative simulation,
new acquisition, outreach or experiment is authorized by this pivot note.

## Verification, Costs And Recovery

All **138 main-environment tests pass**, including 14 new filter/verifier
tests. An initial test fixture had its periodic Fourier direction reversed;
the failed log was preserved and the fixture was corrected before science
execution. The algorithm sign was independently checked by full-line
quadrature. No tolerance was relaxed. Separate ringdown/native suites were
not rerun.

The artifact verifier checked all 18 manifested science files, case coverage
and identical inputs across completion variants. It independently recomputed
**1,980 full/central error scores**, with maximum absolute discrepancy
4.17e-16. This is verification of stored calculations, not an independent
physical experiment. Both generated plots were visually inspected.

Science run, including controls and plots: **5.493254 seconds**. Additional
artifact verification: **0.138652 seconds**. Charged aggregate: **5.631906
seconds / 300 seconds**. Peak science RSS: **141,672,448 bytes**, with a 1 GiB
address-space cap. One worker, one inner thread. Aggregate pilot output after
verification: **8,571,632 bytes / 20,000,000 bytes**. These are pilot products;
the whole-project checkpoint is a separately reported local backup copy.

Regression logs report the initial 12 tests in 0.092 s, the corrected 136-test
suite in 0.939 s, and final 138-test suite in 0.953 s. Implementation/review
time was not separately instrumented and is not included in numerical wall
time; 5.63 seconds is not a total-turnaround claim.

No new acquired bytes: cumulative counted acquisition remains **2,133,035,838**.
No observations, MCMC, metric/action fits, fitted-family changes, holdout
access, purchases, deletion or external publication. Parent protocol and
validation-register hashes match the previous checkpoint. All batch jobs
finished; the alternative question has not been run.

```bash
.venv/bin/python scripts/discovery_causal_filter.py
.venv/bin/python scripts/discovery_causal_filter.py --verify-run data/derived/discovery-filter-v1/run_20260917T104549757994Z
.venv/bin/python -m unittest discover -s tests -v
```

The first command checks frozen inputs only; verification also charges the
shared budget. A science rerun requires `--run` and is **not** the next action
recommended by this decision. The original implementation is saved inside
the science run; the current script adds only the post-run verification mode
and retains the same science algorithm. Run-local `MANIFEST.json` files list
byte counts and SHA256 hashes. Logs live under `data/verification/` with the
`discovery_filter_` prefix. The local checkpoint includes both run directories,
configuration snapshots, source references, plots, tests and this decision.
