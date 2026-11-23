# Gravity-related collapse radiation: aggregate reproduction

## Status and scope

The preceding user-facing status turn was no progress by the goal's evidence
criterion. This batch advances the route decision with an executed numerical
reproduction, rather than another proposed search. Overall goal remains active;
no discovery, independently reviewed result, or new empirical limit established.
The already-closed heavy-field and ORCA scale tests are not restarted.

Question: can existing low-background photon measurements test a specific
gravity-related collapse model with a physically measurable prediction?
This tests one proposed modification of quantum dynamics, not all quantum
gravity and not a black-hole observation.

## Source and access

Existing primary PDF: arXiv:2111.13490v1,
https://arxiv.org/pdf/2111.13490v1 . SHA256:
`f4a89602fb9ec29f2bec7d4d416d1d654c3491a4d42ba70ddab9a3275c5e79a7`.
No duplicate PDF downloaded. Printed PDF page31 visually inspected with
pdftoppm and view_image; text also read on pages13-15 and29-34.

Publisher https://www.nature.com/articles/s41567-020-1008-4 advertises
source XLSX files for Figures3 and4. Indexed publisher page checked today;
direct web-tool open redirects to inaccessible idp.nature.com authorization.
No authentication bypass attempted. Searches for indexed supplement/figshare
links did not identify actual download URLs. Neither spreadsheet acquired.
Do not infer full public likelihood availability from figure-data labels.
Publisher states experimental simulation details are manufacturer-NDA protected;
simulation results are available. No protected details requested or accessed.

## Executed check

Command: `.venv/bin/python -W error scripts/dp_radiation_count_control.py`
completed exit0. Immutable output:
`data/derived/dp-radiation-count-control-v1/report.json`.
Runner and source hashes retained in report.

Paper inputs: observed576, background506 in1000-3800keV (p13);
expected signal `a/R0^3`, with `a=1.756e-29 m^3` from Eq28,p33
(main text rounds this to1.8e-29). This coefficient already includes the
authors' simulated efficiencies and exposure; it is not independently rebuilt.

- Eq23 gamma quantile: total mean upper value617.0710335865027.
- Separate root solve of Poisson CDF at0.05 gives same value to1e-8.
- Retaining paper Eq19's +2 convention gives R0 lower value5.44008e-11m,
  reproducing the rounded published5.4e-11m within2%.
- A separate one-sided Poisson upper limit, attributing all counts to signal
  and subtracting no background, gives conditional R0 lower3.05302e-11m.
  Unknown nonnegative background cannot invalidate the total-mean upper bound
  on signal; this does NOT eliminate uncertainty in the signal coefficient.
- Fixed-background sensitivity values are diagnostics, not a fitted or
  marginalized background model. No significance attached to576-506.

The gamma and Poisson computations are two numerical formulations of the
same identity, not independent experimental confirmation. The paper's prior
is flat in total mean with its stated truncation, not flat in R0. Its +2
construction is reproduced, not endorsed as a full uncertainty treatment.

## Decision and next gate

The aggregate calculation is reproducible and useful as a baseline, but cannot
establish a new spectrum, anomaly, colored-noise constraint, or discovery.
Do not repeat aggregate scans or treat this known result as novel.
Any new model comparison requires actual numerical spectral measurements,
signal response versus energy, and background/calibration uncertainty inputs.
The figure spreadsheets alone may still be insufficient. A next acquisition
must target a concrete public product with those inputs or a documented
likelihood; no repeated inaccessible publisher requests without new evidence.
No jobs remain running, no data deleted, no external messages sent.
