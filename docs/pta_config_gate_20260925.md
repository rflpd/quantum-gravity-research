# PTA Configuration Gate

## Outcome

The cleanup-only preceding turn did not advance the scientific goal. This batch
resumed the pending PTA configuration audit and identified a material baseline
mismatch before fitting: the original common power-law model uses 14 Fourier
frequencies, whereas the acquired corrected free-spectrum KDE has 30. No fit,
anomaly, or independent physical validation is claimed.

## Retained Evidence

`scripts/pta_config_sources.py` retained five files (392,805 bytes) under
`data/raw/pta-config-sources-v1/`; receipts record URLs, timestamps, SHA256 and
HTTP results. The official companion repository is pinned to commit
`a3e8b8776a646208ca2d307f83c20bc70e029933`.
Notebooks were parsed as JSON and inspected, never executed or installed.

The [parameter-estimation notebook](https://github.com/nanograv/15yr_stochastic_analysis/blob/a3e8b8776a646208ca2d307f83c20bc70e029933/tutorials/parameter_est.ipynb)
has the following zero-based cells:

- 17: uniform log10 GW amplitude [-18,-14], slope [0,7]; intrinsic red-noise
  amplitude [-20,-11], slope [0,7]. These are tutorial settings, not proof of
  the corrected production configuration.
- 21: 30 intrinsic red-noise bins, 14 common power-law bins; white noise fixed,
  timing model marginalized. HD alternative is commented out in this cell.
- 48: HD free spectrum with 30 common bins via `model_general`; the log-rho
  prior is not explicit and depends on the imported package's defaults.

The repository README explicitly warns that tutorial data are reduced and may
not exactly reproduce published results. Figure 4's notebook is an optimal-
statistic calculation using 14-bin correlations, not a corrected Bayesian
power-law posterior reference. Do not download its correlation archive for
this purpose. The known-issues file concerns empirical proposal serialization;
it is not a certification that sampler correction/configuration is matched.

The publisher erratum PDF endpoint returned HTTP200 after redirect to an access
check, but failed PDF signature validation. No purported PDF was retained.
This is an acquisition failure, not a successful read of the erratum.

## Frequency Decision

[Johnson et al., 2306.16223v3](https://arxiv.org/html/2306.16223v3), Sec.II.1,
explicitly distinguishes 14 common power-law frequencies from 30 free-spectrum
frequencies and warns that extra frequencies can bias the simple power-law
parameters without a richer noise model. Its Table 1 priors are narrowed
simulation-validation priors, not the production free-spectrum priors.

Therefore retire the proposed all-30-bin *reproduction* of the original simple
power-law result. The comparison target should use the first 14 bins by the
published convention, fixed before any fit, unless a verified corrected
production configuration specifies otherwise. Using 14 marginal KDEs from a
30-bin fit still is not exactly a direct 14-bin timing fit: nuisance treatment
and frequency factorisation must be qualified. Do not claim equivalence merely
because the displayed frequency ranges agree.

## Next Action

Find explicit production log-rho prior bounds in the NG15 evidence paper or
released production configuration, and establish whether the corrected release
preserved them. Do not infer bounds solely from the KDE plotting grid or from
current, unpinned enterprise_extensions defaults. Qualify a matched reference
before setting a numerical reproduction tolerance. If no reference is available,
a later conditional compressed fit must be labelled exploratory, not validated
against obsolete summaries. No alternative-model or frequency-range scan yet.

The full research goal remains active and unachieved. This audit prevents a
known analysis mismatch; it does not constitute new physics.
