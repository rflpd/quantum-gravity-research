# Approved follow-up results: steps1-5

2026-09-22. Decision: **retire this particular discovery lead**. No new physics,
and no exclusion of canonical scalar-field dark energy. Steps2-5 executed;
step1 investigated but compatible SN calibration decomposition remains unresolved.
Previous v1 results and their checksum index are unchanged.

## Step1: calibration provenance

Read the original repository history, original SN likelihood and documentation;
performed additional covariance diagnostics without altering the published full
likelihood. STATONLY and the CALIB grouping file both entered the release in
commit7fc680548d1ea9fe6ee983a89d8b5635bb5784a8, July5,2022. No later change to
either file at these paths appears before our pinned release. Therefore a later
update to one file is not an established explanation for the mismatch.

On the fixed1590-row SN subset:

| Difference matrix | Smallest eigenvalue (mag^2) | Interpretation |
| --- | --- | --- |
| CALIB - STATONLY | -0.09397599 | Not an additive covariance |
| STAT+SYS - STATONLY | -0.00344937 | Also not a PSD systematic component |

The most negative CALIB-minus-STAT mode is dominated by three light curves of
SN2007ca (survey IDs57,5,64; selected-row indices53,54,55). One diagonal
difference is negative too. This is a reproducible compatibility diagnostic,
not evidence that the collaboration's full covariance or cosmology is wrong.
The full STAT+SYS covariance remains positive definite and is used unchanged.

Needed to close this step: the calibration-response vectors or an explicitly
matching statistical baseline and row-order/construction explanation for that
grouping file. No eigenvalue clipping, guessed matrix repair, author contact,
or selective removal of these supernovae was performed. Inspected public issue
discussions about covariance invertibility did not supply this decomposition.

## Step2: independent baseline implementation

The [released SN-only likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2B_only_cosmosis_likelihood.py)
specifies zHD>0.01, m_b_corr and luminosity-distance conversion using both
zHD and zHEL. Implemented that prescription independently using Astropy's
angular-diameter distances and an explicitly projected precision matrix.
Original source was READ, not imported or executed. This is a numerical
cross-check, not a full CosmoSIS/CAMB pipeline reproduction.

- Five frozen Omega_m points agree with v1 to8.28e-11 in chi-square or better.
- Independent optimum Omega_m=0.331575777619, only5.97e-10 from v1.
- A one-dimensional flat-Omega_m-prior posterior gives mean0.33225848 and
  standard deviation0.01821006. Thus mean-versus-mode accounts for only part
  of the difference from the paper headline0.334; do not claim it explains all.
- Original released flat-LambdaCDM chain contains49,600 rows. Its all-row mean
  is0.331889 and best-posterior row has Omega_m=0.331555. Descriptive means
  after discarding20% and50% are0.331389 and0.331575. These are not independent
  samples or convergence-certified posterior summaries.
- Chain metadata specifies CAMB thermal backgrounds, finite neutrino density,
  and sampled h and M. Those are not identical to our low-redshift massless
  approximation and analytically marginalized offset. No exact equality of
  posterior means is promised. The released chain supports a baseline near our
  optimum, rather than an unexplained numerical error of0.0024 in our code.

Audit output, fixed grid, eigenvector diagnostics and original chain settings:
`data/derived/cross-probe-followup-audit-v1/`.

## Step3: frozen predictive contract

[Contract](chronometer_prediction_contract_20260922.md) was written before
downloading or reading the new measurement rows. Retained EXACTLY the BAO-only
Omega_m,w values from v1, with no cosmology retuning to SN or chronometer data.
Integrated H0 over the same broad uniform20-120 km/s/Mpc prior for every model.
No calibrated r_d, CMB prior or combined v1/CC p-value was introduced.

The new probe measures expansion through galaxy aging, not SN brightness.
This is a distinct observable, not proof of object-disjointness or complete
independence of errors. It is already established in cosmology, not our invention.
Galaxy-age methodology and correlated SPS uncertainties follow the
[author-maintained release](https://gitlab.com/mmoresco/CCcovariance/-/tree/881413330a7f1e1e5203607d6964db49b4c6c461)
and [Moresco et al.2020](https://arxiv.org/html/2003.07362v2).

Nominal covariance follows the released BC03 example: supplied diagonal errors
plus correlated IMF and odd-one-out SPS-model terms. The calibration-only
LambdaCDM alternative REPLACES the odd-one-out term with the supplied full
SPS-model spread. Both are valid positive-definite covariances, with fixed
Gaussian unit-prior response modes. Nothing was subtracted from incompatible
SN files, and no calibration variance was tuned to residuals.

## Step4: distinct-probe data test

14 of15 BC03 expansion measurements are within the published systematic-template
support0.075<=z<=1.475. The z=1.965 row was excluded by the frozen support rule;
it is still retained and indexed. No silent endpoint clamping or extrapolation.
This supported-range subset is not a reproduction of the entire author's table.
Included z range0.1791-1.363: eight rows from
[Moresco et al.2012](https://arxiv.org/abs/1201.3609), five from
[Moresco et al.2016](https://arxiv.org/abs/1601.01701), and one from
[Moresco2015](https://arxiv.org/abs/1503.01116).

These older observations are new to OUR analysis, not new measurements by the
community. The2016 contribution uses BOSS galaxy spectra. The compact release
does not supply object-level IDs or a CC-DESI cross-covariance, so disjoint
galaxies/shared-survey effects are not certified. We evaluated a conditional
distinct-probe diagnostic, not an independently validated joint discovery test.

| Fixed BAO-trained shape / CC calibration | Profile chi-square | Marginal score |
| --- | --- | --- |
| LambdaCDM / nominal | 6.238719 | 82.367433 |
| Constant-w scalar / nominal | 6.292866 | 82.458846 |
| LambdaCDM / full SPS spread | 6.235609 | 82.735510 |

Scores are -2 log likelihood integrated over the same H0 prior, with common
constants omitted. Covariance determinants and amplitude normalizations are
included; lower is better. The scalar-minus-baseline predictive improvement is
T=**-0.0914125**, so there is no preference for the candidate. Even the simpler
profile chi-square comparison has the same sign. T_cal=0.276664 is irrelevant
to promotion because the primary test failed.

4096 fixed simulations ran with32 process workers:3072 LambdaCDM nulls spanning
six H0/covariance settings and1024 injections of the ACTUAL v1 candidate
w=-0.911899, not a stronger w=-0.8 signal. Largest tested-grid plus-one p=
**0.545809**. Per-group p-values lie between0.4971 and0.5458. These are
conditional on fixed trained curves, not full BAO-uncertainty propagation or
global composite-null certification. All case scores and seeds are saved.

## Why this does not rule out the model

Before scoring observations, the profiled noiseless distance between the
candidate and baseline was only0.1804 in nominal uncertainty units (0.1604 with
full SPS uncertainty). The models are nearly indistinguishable with these data.
Only2/1024 candidate injections passed the strict primary rule; none passed
both the primary and CC-calibration rule. The primary-power95% binomial interval
is[0.000237,0.007037]. Zero full-rule successes is not proof of zero true power.

Uniformly reducing ALL errors at the same redshifts would require a factor
roughly17-19 to reach a noiseless shape distance of3. This is a conditional
scaling exercise, not a3-sigma observed result, observing proposal, cost estimate
or promise: correlated stellar-model errors do not disappear by gathering more
galaxies. The useful lesson is to check separability after nuisance fitting
before expanding an observational search.

## Step5: decision

Retire the fixed constant-w BAO/SN candidate as a discovery lead. The original
SN gain missed its frozen gate, the separate SN calibration explanation remains
unresolved, and the CC probe is insufficiently discriminating and shows no
preference. None establishes w=-1 or falsifies quintessence. Do not append more
samples or change thresholds until a preferred significance appears.

Any future discovery search should first identify a quantitatively different
prediction that survives nuisance freedom and exceeds available error floors.
More fits to nearly indistinguishable expansion curves are not a productive
next step. No automatic new model search or renewed ten-step batch is running.

## Verification and local restart

20 focused tests pass (12 previous +8 follow-up). Exact offline replay of all4096
cases and observed scores with FOUR workers; independent SN grid and optimum
also replay exactly. All previous v1 checksum-index entries remain unchanged.
Literal-loop covariance construction matches the vectorized implementation.
Finite-prior amplitude integration is tested against independent quadrature.
Canonical output: `data/derived/chronometer-prediction-v1/`.
Verification: `data/derived/chronometer-followup-verification-v1/verification.json`.

[Diagnostic figure](../data/derived/chronometer-followup-verification-v1/chronometer_prediction.png).
This displays marginal error bars; inference uses full covariance.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/cross_probe_followup_sources.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/verify_chronometer_followup.py
```

The acquisition script verifies cached files without downloading them again.
Source index: `data/index/cross_probe_followup_sources_v1.json`; immutable Git
blobs, lengths, hashes and URLs retained. Added818,844source bytes, retained
783,674compressed bytes; cumulative counted acquisition2,317,436,466bytes.
Free disk at verification131,618,000,896bytes, above100GiB floor.
No installs, paid work, outreach, data deletion or background jobs.

One bookkeeping-only acquisition failure occurred before science: duplicate
`bytes` keyword arguments prevented the first receipt write after saving the
4000-byte source file. Recovered that cache only after validating its pinned
Git blob. Original retrieval timestamp is explicitly unknown, not invented;
receipt marks recovery and later verification time. No scientific run failed.
The baseline audit's earlier six-source ledger was reconstructed from unchanged
receipts and its original hash verified after later CC receipts were appended.
