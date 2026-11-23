# GW231123 Candidate And Release Qualification

Previous goal turn: progress (pinned pyRing source check). This batch acquires
new primary sources and author analysis scripts. No fit or discovery claim.

## Sources Acquired

- https://arxiv.org/html/2511.02691v1 (Siegel et al.)
- https://arxiv.org/html/2509.02047v1 (Wang et al.)
- https://zenodo.org/records/17518871 (Siegel author release)

The two versioned HTML sources total631,571bytes, with receipts under
`data/raw/gw231123-mode-qualification-v1`. Version2 URLs returned404; the
arXiv abstract pages list v1. This is not a claim about every journal revision.
The public Zenodo HTML returned429 in the browser, but its API succeeded.
Release metadata and three Python scripts total15,272bytes under
`data/raw/gw231123-release-inventory-v1`. Publisher MD5, local SHA256 and sizes
pass. Scripts were AST-parsed and NOT executed; their argument handling uses
eval, so any local runner must replace that with safe parsing.

## Event And Theory Match

This is GW231123_135430, not GW190521 or GW250114. The new sources support
investigating multiple damped components, but not treating the second component
as uniquely330. Wang et al. interpret it as200. Siegel et al. compare200 and210,
with different mass/spin implications, and discuss waveform systematics and
early-time validity. These analyses reuse the same event, not independent data.
Their published consistency results are not our measurements.

Our existing METRICS source covers210 as well as220/330, making210 a concrete
theory lead, but the local quantitative response comparison only qualified
220/330 at selected spins. Neither200 predictions nor210 high-spin coverage
are established by that comparison. Do not reuse a330 coefficient for210.
Do not label a mismatch with an IMR mass/spin estimate a failure of GR.

## Author Script Contract

The static AST inventory records actual fit method arguments:

- H1/L1 cleaned time series, fixed sky/polarization and reference epoch.
- Duration0.2s; start is reference time plus CLI offset times reference mass.
- Reference mass296.1559199356923 solar masses; mass bounds half to1.5times
  that reference; spin bounds0 to0.99. These bounds are not posterior coverage.
- Conditioning f_min10Hz, downsample factor4, digital_filterTrue, trim0.1;
  ACF calculated with f_min10Hz. Runtime semantics require pinned ringdown code.
- Kerr script has no free frequency/damping shifts; TGR script adds df/dg
  bounds from command-line arguments. Exact per-run CLI values are not supplied
  by the script alone.
- Agnostic script sets f bounds0--150 and g bounds0--250 with frequency ordering;
  units/prior measure and marginalized amplitude semantics need library audit.

The release describes two example220/210 posteriors, at offsets4 and12, whose
filenames match the Kerr script output pattern, not the TGR pattern. Treat them
as advertised Kerr-conditional outputs pending embedded metadata inspection.
They cannot directly become an off-Kerr likelihood via posterior reweighting:
the GR model imposes a lower-dimensional spectral relation. The listing does
not include separate TGR/agnostic posterior files. Notebook contents remain
uninspected; do not assert the release contains no further information.

## Download Decision And Next Action

Deferred but fully listed with URLs/sizes/publisher checksums:
two example posteriors107,624,560 and107,681,752bytes; two cleaned strain files
1,069,552,656bytes each; plotting notebook3,722,908bytes. No large file downloaded.

This candidate is NOT yet qualified for modified-gravity production. The next
specific action is inspect the notebook and embedded metadata of the later-time
example to establish library version, run settings and spin coverage, then
compare the actual210 theoretical domain. Stop this candidate if coverage fails;
do not clip the posterior or silently choose the mode that favors a deviation.
If proceeding to strain inference, model identification must be a discrete
alternative and line cleaning/start time must enter robustness tests.

## Replay

    .venv/bin/python scripts/gw231123_release_inventory.py --verify

The paper acquisition reuses `edgb_independent_sources` with RAW set to
`data/raw/gw231123-mode-qualification-v1` and IDS set to
`('2511.02691v1','2509.02047v1')`; invoke main without --acquire to verify.
Both offline replays pass. All jobs terminal; broad goal incomplete.
