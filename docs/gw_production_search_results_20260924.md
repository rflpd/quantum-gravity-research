# Bounded production-configuration search

## Evidence collected

Read cached release README and complete file inventory, the primary paper
[2605.27227v2](https://arxiv.org/html/2605.27227v2), and targeted public searches
for FullPop/peak_constraint. Checked current developers repository tree at
`513de8858c7ad7fcd575704e8faee1c5ed4d8559`; its listed wrappers blob matches the
already inspected source. Its tags query returned an empty list. None of these
checks identifies the authors' exact production commit or conversion function.
Search-engine absence is not proof that code does not exist publicly.

Acquired every15 Python/notebook files in the cached Zenodo20378418 inventory,
total271,742bytes, within2MiB cap. Originals in `data/raw/gw-release-code-v1`.
Each size and publisher MD5 verified, each SHA256 and URL retained in receipt.
Notebook code cells parsed as plain JSON and scanned without execution. No
pickle/object deserialization; downloaded files were not imported.

`scripts/gw_release_code_audit.py` scanned all code sources for
peak_constraint, run_sampler, hierarchical_likelihood, likelihood_variance_thr,
neffINJ, neffPE, and conversion_function. No matches. Inspected source/import
summaries show result loading, plotting and catalog utilities. For example,
`result_path.py` loads existing Bilby result files; `systematics_plot.ipynb`
loads a result-path registry. This is bounded evidence of an unresolved
production contract, not an exhaustive proof based solely on keyword absence.

Replay rehashes every file and reproduces the retained audit:

```bash
env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/gw_release_code_audit.py
```

Replay passed. Cumulative retained-source bytes3,628,502,579. No running jobs,
package installations, deletion, inference or all-event transfer.

## Branch decision

Defer exact235-event FullPop replication as the immediate route. Keep its
specification and acquired inputs; do not relabel it reproduced. Remaining
gaps are likelihood/model configuration, peak_constraint conversion, numerical
cuts, exact injection provenance and full event coverage within budget.
Reopen only with new decisive source evidence, not another generic repo search.

## Next physical question

Use the already inventoried released modified-propagation results to test
prior sensitivity, explicitly as secondary analysis of published posteriors.
Two named inputs: `icarogw_fullpop_spectral_xi0_narrow.json`39,329,897bytes and
`icarogw_fullpop_spectral_xi0_wide.json`41,524,663bytes, each publisher-checksummed
in the saved release manifest. Combined80,854,560bytes; next batch cap85MiB,
100GiB disk floor, sequential downloads, originals retained.

Before any comparison, parse priors, parameterizations, constraints, likelihood
metadata and sample weights. Do not assume only Xi0 changes: H0 or other priors
may differ. Only when density ratios and support are known, reweight to a
predeclared common supported prior and report effective weights, quantiles and
CDF differences. If required prior factors are unresolved, stop the reweighting
and report that missing condition rather than manufacture a Bayes factor.
These are same-data runs, not independent confirmations. No discovery threshold
or GR exclusion follows merely from marginal posterior shifts or exclusion of
a single point. No arbitrary KDE density at GR used as discovery evidence.

The goal is to establish whether a proposed gravitational-propagation deviation
is identifiable under defensible assumptions. This is closer to a testable
physical question than continuing synthetic bookkeeping. It does not guarantee
new physics or bridge quantum mechanics and GR by itself. The ultimate goal
remains open, and earlier heavy-field curvature findings remain unchanged.
