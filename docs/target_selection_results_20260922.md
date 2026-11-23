# Three-target selection results

Date: 2026-09-22. Decision: **NO_PRODUCTION_TARGET_QUALIFIED_THIS_BATCH**.
No new physics, model exclusion, or probability of discovering a final theory.
The previous constant-w discovery lead stays retired. Its SN covariance-component
issue and all earlier ringdown convergence/cost closures stay open/closed as
recorded; this batch does not supersede their scientific conclusions.

## Approved steps

1. Previous candidate closed and preserved: complete, no scientific rerun.
2. Three-target current-source comparison: complete within inspected releases.
3. Detectability screen: numerical local BAO calculation complete; GW amplitude
   identifiability established structurally; ringdown forecast reused. Full
   empirical nuisance/calibration sensitivity is NOT established for any lane.
4. Production selection: none passes all required inputs and independent
   prediction gates. This is a local readiness decision, not a claim that these
   fields cannot produce discoveries or their data are globally unavailable.
5. Frozen production experiment: NOT RUN, conditional gate not satisfied.

## Comparison

| Target | Sensitivity after parameter freedom | Required input / prediction gate |
| --- | --- | --- |
| Evolving dark energy, CPL | Cached 13 BAO entries: local sigma(wa) 1.673 after profiling log distance scale, Omega_m, w0; 0.06637 if those are fixed. | Verified joint 2026 Ly-alpha AP/BAO likelihood and calibration treatment, plus a genuinely separate prediction sample. Existing SN component mismatch is unresolved. |
| Modified GW amplitude propagation | With unconstrained per-event distances the damping response is absorbed exactly; real population/galaxy information can break this. No empirical catalog power estimated here. | Event likelihoods/prior corrections, detection-selection inputs and galaxy completeness/redshift model assembled and baseline reproduced; then nonoverlapping events for a frozen redshift-dependent prediction. |
| Independent black-hole ringdown spectrum | Existing toy single-mode shift is absorbed by mass/spin; two-mode forecast depends on assumed, not measured, errors. | Converged independent mode-frequency/damping likelihood and noise/start-time controls; then a second mode or separate event not used to tune the claim. |

## What the numerical screen means

Use w(a)=w0+wa(1-a), flat matter+CPL expansion, reference (Omega_m,w0,wa)
=(0.3,-1,0). Fit only c/(H0*r_s) at that reference: 29.58273108794.
Whiten derivatives with the full released 2025 BAO covariance; SVD-project the
wa derivative out of the other three derivative columns. Nuisance rank is 3.
Retained wa Fisher information is 0.00157349, or 0.15735% of the fixed-nuisance
information. The sigma degradation is about 25.2-fold. These are local Gaussian
response estimates, not posterior intervals or new measured cosmological values.
The large sigma makes nonlinear posterior interpretation especially inappropriate.
Free curvature, radiation and additional calibration freedom were not included;
this restricted result does not certify full systematic robustness. Smaller
finite differences and doubled quadrature reproduce sigma to better than 1e-8.

For GW amplitude damping use
R(z)=dL_GW/dL_EM=Xi0+(1-Xi0)/(1+z)^n.
At GR, Xi0=1, dlog(R)/dXi0=1-(1+z)^(-n), while dR/dn=0.
An unrestricted distance for every event spans this signal exactly. The saved
four-redshift identity-matrix calculation is an algebraic control, not four
observations or a claim that real sirens contain no information. At z=0.01,
n=2.5, a change deltaXi0=0.1 gives only a 0.24569% distance-ratio change.
There is no observational significance attached to that arbitrary example.
Dispersion tests are a different propagation family, not interchangeable here.

The reused ringdown forecast gives chi2=0 for a single mode's 5% frequency shift
after mass/spin refit; its two-mode illustrative case gives 2.19944. The latter
uses optimistic independent log errors [0.01,0.02,0.03,0.06], not an event
covariance. Neither number is a discovery statistic on real strain.

## Current primary-source audit

- [DESI DR2 release page](https://data.desi.lbl.gov/doc/papers/dr2/) lists the
  July 2026 AP paper. The [paper's data statement](https://arxiv.org/html/2607.27410v3)
  refers to future public DR2/Zenodo products. No usable joint 2026 covariance
  was verified in this inspection. Cached 2025 BAO is not renamed 2026; AP and
  BAO on overlapping spectra cannot be appended as independent observations.
- [GWTC-5 cosmology release](https://zenodo.org/records/20378418) is public, about
  1.1 GB overall. Its [README](https://zenodo.org/records/20378418/files/README.md)
  identifies Bilby posterior outputs, event lists and completeness products.
  Xi0 narrow/wide-prior results and spectral/dark-siren variants are real files,
  but variants analyze overlapping events, not independent replication samples.
  We fetched the full release metadata, not the posterior archives. Event-level
  likelihood/selection reconstruction and baseline reproduction remain undone;
  published hyperposteriors alone do not establish those gates for a new model.
- [Latest cosmology paper](https://arxiv.org/html/2605.27227) explicitly discusses
  modified-propagation/merger-rate degeneracy and reports no GR departure.
  This is published prior work, not our measurement.
- [GWTC-5 TGR paper record](https://dcc.ligo.org/LIGO-P2500781/public/) says
  GW240621_195059 contains spurious high-frequency content preventing a
  spectroscopic constraint despite the overtone identification. This event does
  not by itself reopen our independent-mode gate. This says nothing universal
  about every event or every full-signal GR test.
- [TGR data release](https://dcc.ligo.org/LIGO-P2600410/public/) lists QNMRF
  (~1.2 MB), RD (~396 MB), and pSEOB (~678 MB) archives for figure reproduction.
  Availability is verified; archive contents and our independent likelihood
  reconstruction are not. No author notebooks were executed.

## Concrete continuation criterion

The best-defined **next qualification task**, not a selected discovery run, is
GW propagation: use the verified GWTC-5 event list and documented inference
packages to inventory exact event-prior, injection/selection and galaxy inputs.
Reproduce one published GR baseline before implementing a new damping fit.
Freeze a nonoverlapping event split before inspecting test outcomes, and test
whether population flexibility absorbs a specified predicted effect. Public
posterior replotting can validate file handling, but is not a new physical test.
No justified inter-lane discovery-probability ranking was obtained here.
Do not repeat this same screen or order large downloads without addressing a
named missing input. Independent calibration/redshift information is the needed
kind of progress; more workers cannot break an identifiability degeneracy.

## Reproduction and accounting

Contract: `docs/target_selection_contract_20260922.md`.
Calculation: `scripts/target_selection_screen.py`.
Artifact: `data/derived/target-selection-v1/screen.json`.
Five retained source pages/metadata files and URL/time/byte/SHA256 receipts:
`data/raw/target-selection-v1/receipts.json`. Other linked pages were inspected
through browsing and not retained; their contents may change. Source hashes
record what was received, not a publisher authenticity signature.

Offline verification (5 unittest tests, all pass, including exact BAO replay):

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/target_selection_screen.py --test
```

New retained source payload: 69,141 bytes, under the frozen 4 MiB cap.
Cumulative counted scientific acquisition: 2,317,505,607 bytes. This accounting
excludes browser traffic and generated artifacts, consistent with earlier batches.
No bulk download, installation, outreach, paid work, deletion or background jobs.
One numerical worker was appropriate for this sub-second matrix calculation.
