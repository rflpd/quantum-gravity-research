# Discovery Strategy Reset

2026-09-22. Recommendation in response to "how do we move forward? we need to
find new physics". PROPOSED, not an executed data analysis or new approval.

Subsequently approved and executed: see
[the actual cross-probe results](cross_probe_results_20260922.md). The primary
test ran; the separate calibration comparison remains incomplete. The original
recommendation below is preserved as the historical decision record.

## Diagnosis

Recent batches mainly verified established theoretical results. They clarified
limitations but were not a strong empirical discovery programme. Do not repeat
the GHZ or compact-circle controls. Do not equate new code, a synthetic mismatch,
an improved fit or a mathematical reformulation with new physics. Keep the
unification goal, but seek one independently testable departure first.

## Recommended Primary Target

Expansion-history consistency using released DESI cosmology measurements and
one independently documented supernova likelihood. Our earlier cosmology work
was a ledger, not a joint likelihood analysis. In particular,
`data/index/hubble_tension_measurements.csv` contains explicitly labeled summary
placeholders and is NOT a fitting dataset.

Original sources verified during this recommendation:

- [Official DR2 products](https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html)
  and [release announcement](https://www.desi.lbl.gov/2025/10/06/desi-dr2-cosmology-chains-and-data-products-released/).
  Published chains support reproducibility; they are not automatically likelihoods
  for arbitrary new theories. Inspect actual measurements, covariance, priors and
  executable likelihood requirements before fitting.
- [DESI2026 primary paper,2607.27410v3](https://arxiv.org/abs/2607.27410v3):
  updated Ly-alpha Alcock-Paczynski/BAO constraints and cosmological comparisons.
  Its abstract reports model/data-dependent preferences, not established new
  physics. The availability of every2026 joint input is not verified by the
  existence of2025 chains. Do not double-count correlated Ly-alpha AP and BAO
  measurements or claim reproduction of the new release using old products.

This is a tractability-based recommendation, not a demonstrated maximum of the
probability of discovery. Dark-energy variation would not by itself unify GR
and quantum theory. This is also not the same problem as the Hubble tension.

## Execution Shape

1. Define a single question: does a departure from the standard flat-LambdaCDM
   expansion history predict a second probe better than the baseline after
   calibration and selection uncertainty are accounted for? Identify one
   specific published claim/robustness gap before expensive exploration.
   Ordinary w0-wa fits are known controls, not a novelty target.
2. Verify a compact, complete data/likelihood package and reproduce one matched
   published baseline as a prerequisite inside this batch, not a standalone
   endlessly renewed programme. Freeze versions, covariance, priors, sound-horizon
   treatment and supernova absolute-magnitude nuisance parameters. No inference
   from a list of headline H0 values.
3. Predeclare baseline, ONE physically specified extension, and a motivated
   calibration-only alternative with justified nuisance priors. Derive the
   extension's observables and recovery limit; reject unstable/inconsistent
   proposals. Avoid unconstrained formulas that merely interpolate residuals.
4. Fit a development probe and test predictive performance on the second probe
   without tuning the theory to its residuals. Public data already influenced
   hypothesis selection, so call this a held-out analysis, not a genuinely blind
   discovery validation. Account for shared calibration/covariance and disclose
   all trials. Synthetic null/injection studies calibrate false positives and
   sensitivity. Failure should kill that candidate, not prompt moving the target.
5. A survivor must explain more than its selection feature and make a further
   measurable prediction. Check nearest prior art and seek independent scrutiny
   before announcing new physics. Negative results and tighter bounds remain
   useful but must be labeled accurately.

Use parallel workers for independent fixed-seed fits, injections and robustness
checks, not an unrestricted search over equations. Reserve a small theory effort
for deriving discriminating relations for the selected empirical problem.
No numerical significance can guarantee discovery. Unblinding thresholds,
trial counts, data/file budgets and any dependency installs need a frozen
execution contract before running; this strategy note is not that contract.

## Immediate Deliverable And Boundaries

The next approved batch should aim for one actual cross-probe predictive
comparison with a documented error model, not another collection of toy passes.
If the required joint inputs cannot be obtained within the agreed limits,
report the specific missing files and use no invented covariance or likelihood.
Do not silently substitute a different dataset, model or claim.

No acquisition or science run in this recommendation turn. Existing caps and
branch closures remain. Counted acquisition2,217,602,848bytes; no background jobs.
No author contact, spending or promise of a final theory.
