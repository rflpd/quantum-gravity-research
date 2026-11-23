# Stochastic Background Initial Replay

Previous GPS closure was progress: a bounded source check changed the research
route. This batch acquires one historical SGWB spectrum and tests a fixed
published baseline. No model search, peak selection or new-physics claim.

## Sources And Current-Data Warning

Retained official release page, two plotting scripts and current paper PDF in
`data/raw/sgwb-source-gate-v1/`, with URL/time/status/size/SHA256 receipts.
Author scripts were inspected as text, not executed. Both expect precombined
NPZ products; they do not establish the TXT combination/masking procedure.
Their referenced NPZ filenames are not listed on the inspected release page.

The newer [paper P2600217-v10](https://dcc.ligo.org/public/0207/P2600217/010/O4bc1_Isotropic.pdf)
reports revised frequency cuts and reanalysis of earlier O4 data. Its discussion
attributes an earlier spectral-index feature to noise removed by the new cuts.
Therefore the old O4a release is a historical reproduction input only, not
current search-ready data. Newer and older combined products overlap and cannot
be treated as independent validation samples. The paper reports no detection.

## Frozen Baseline And Outcome

Before acquisition/fitting, selected alpha=0, a constant energy-density spectrum,
and the O4a-only row of Table II in
[P2500349-v9](https://dcc.ligo.org/public/0200/P2500349/009/isotropic_stochastic_paper_resubmitted_3.pdf).
Its published estimate and standard error are (-2.2 +/- 5.8)*1e-9.
Read the four-column header from the official
[C_O4a_HL.txt](https://dcc.ligo.org/public/0204/G2502630/001/C_O4a_HL.txt):
frequency, point estimate, sigma, frequency mask. No other template was fitted.

`scripts/sgwb_o4a_replay.py` takes mask=1 as included, within 20-1726 Hz.
It checks ordered finite frequencies, binary masks and valid included values
and uncertainties. The conditional diagonal-noise calculation is

    w_i = 1/sigma_i^2
    estimate = sum(w_i*C_i)/sum(w_i)
    sigma = 1/sqrt(sum(w_i))

This assumption about mask semantics/weighting is under verification, not
certified merely by the column name. There are 54,593 rows, 49,993 included
and 4,600 masked. Result:

    estimate = -2.128982206871411e-9
    sigma    =  5.821895338235382e-9

Uncertainty rounds as published, but estimate rounds to -2.1, not -2.2.
The prewritten absolute tolerance of 0.051 in units of 1e-9 fails for the
estimate. Difference is only about 0.012 of the quoted standard error, but
that does NOT excuse claiming exact reproduction. Receipt explicitly records
`matches_rounded_table_II: false`. No mask/endpoints/weights were tuned afterward.
Negative point estimates are allowed for this noise-dominated cross-correlation
estimator; this is not negative physical energy density.

Data and download receipt: `data/raw/sgwb-o4a-replay-v1/`.
Result and input/script hashes: `data/derived/sgwb-o4a-replay-v1/checks.json`.
Two unit tests pass (analytic weighted mean and invalid-uncertainty rejection).
Those tests do not validate the released spectrum's full noise likelihood.

## Next Bound

1. Audit original estimator equations, bandwidth/endpoints, calibration treatment
   and mask semantics to explain the small historical mismatch. Do not change
   the comparison tolerance or select a variant based on closeness alone.
2. Locate a primary release of revised O4a and O4b-O4c1 spectra/notch lists.
   Keep updated O4a distinct from the legacy product. No newer amplitude data
   have been downloaded or fitted here.
3. Only after the baseline and current input contract pass, choose one derived
   physical template and assess distinguishability from the compact-binary
   foreground and correlated instrumental noise. No broad spectral-index or
   peak scan before those gates.

This route remains in qualification. No evidence for new physics, no discovery
threshold established, and the ultimate research goal is incomplete.
