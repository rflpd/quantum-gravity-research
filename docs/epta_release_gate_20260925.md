# EPTA Results Acquisition

Previous goal turn made progress: NG15 nuisance sensitivity was measured and
did not support promoting its HD-only slope into new physics. This batch
acquired a separate collaboration's actual numerical chain for baseline replay.

## Source And Acquisition

[EPTA DR2 search release](https://zenodo.org/records/8091568), linked by
[Antoniadis et al. 2306.16214v1](https://arxiv.org/html/2306.16214), provides
`chains.zip`, 649,471,499 bytes, publisher MD5 b3180fb1e8560a875fa3de5be001c4aa.
Metadata request8091567 resolved to file URLs under8091568; retained metadata
records that resolution. Whole ZIP was not downloaded or MD5-verified.

`scripts/epta_release_inventory.py` retained metadata and receipt under
`data/raw/epta-release-gate-v1/`. `scripts/epta_remote_inventory.py` read the
29-entry ZIP directory through three exact HTTP206 ranges, 2,193 bytes total.
Inventory: `data/raw/epta-remote-inventory-v1/inventory.json`.

Selected before numerical inspection: EPTA-only modern-system DR2new HD
power-law chain, not DR2new+ (which adds InPTA) or overlapping full-span runs.
`scripts/epta_chain_source.py` retrieved `chains/DR2new/hd_pl.tar.gz`,
20,742,158 bytes, via bounded ranges (20,750,716 transferred bytes).
Python ZIP reader verified its CRC32 203232499. Local SHA256:
`f10ab49e6a2f530f9c2e798ce6e9eb3098e834ba2b8ad834850ea1ef9db175f8`.
CRC is transport-integrity evidence, not cryptographic publisher authentication.
Range requests require exact Content-Range and reject full-body HTTP200.

Retained under `data/raw/epta-dr2new-powerlaw-v1/`: compressed member, receipt
with every range, TAR inventory. TAR contents inspected in memory; no extractall,
remote code, pickle or package installation. No need for the full649MB archive.

## Numerical Inventory

`scripts/epta_chain_inventory.py` rehashed the retained member, parsed labels
and numerical columns. `data/derived/epta-chain-inventory-v1/inventory.json`:
29,990 rows, 71 columns, 67 unique parameter labels; all labelled values finite.
Zero-based columns65 and66 are gw_hd_gamma and gw_hd_log10_A. Four trailing
columns lack labels in this product and are not yet assigned meanings.
Noise parameter names identify25 pulsars, retained in the inventory.

Four tests pass in `tests/test_epta_remote_inventory.py`: valid range, rejecting
HTTP200, rejecting wrong Content-Range, enforcing budget before network access.
These do not validate the released MCMC or scientific likelihood.

## Independence And Remaining Qualification

The chain names J1713+0747, also explicitly included in the locally retained
NG15 evidence paper. Thus shared pulsars exist; a complete alias-normalized
overlap count and observing-epoch audit have not been performed. Shared pulsars
do not necessarily mean duplicate telescope observations, but common signal
and pulsar noise can still correlate inferences. Do not multiply posteriors or
claim independent confirmation from these files alone.

EPTA's release describes comparisons of different software pipelines. We have
not established which pipeline/version produced this member, whether burn-in
was removed, thinning conventions, effective sample size or convergence.
No posterior quantiles, combined result or new-physics inference computed.
PPTA's [author repository](https://github.com/danielreardon/PPTA-DR3) explicitly
omits a large free-spectrum chain; no PPTA payload downloaded in this batch.

Next: retain/read EPTA methods and release processing notes; qualify priors,
burn-in, sampler history and reference summaries before replay. Treat a missing
processing contract as uncertainty, not license to choose a favorable burn-in.
Keep DR2new/full/+ subsets separate. Research goal remains active, unachieved.
