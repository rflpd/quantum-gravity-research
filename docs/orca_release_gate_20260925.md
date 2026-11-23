# ORCA Release Access Gate

## Outcome

The previous goal turn was a status explanation, not research progress. This
batch changed the empirical situation: all five files of the ORCA6 433 kt-y
public release are now local and match the publisher's MD5 checksums and sizes.
No event analysis, oscillation reproduction, decoherence fit, or discovery yet.
The heavy-field and fixed-scale laboratory closures remain closed.

## Provenance

- Dataset: https://opendata.km3net.de/dataset.xhtml?persistentId=doi:10.5072/FK2/Y0UXVW
- Dataverse version 2.3, released 2025-07-22, file format v0.5, CC BY 4.0.
- Metadata: `data/raw/orca-source-gate-v1/dataset.json`, SHA256
  `24630f0aac62279a5c1a512b1b4709ccf2cfa27eb316988152de1b5eccfdf3ed`.
- Acquisition: `scripts/orca_source_gate.py`, then `scripts/orca_release_fetch.py`.
- Receipts in both raw directories record URLs, timestamps, sizes, hashes,
  runner hashes and outcomes. Both scripts exited zero. No retries or private
  access, no external messages, no upstream software executed.
- Software metadata: https://zenodo.org/api/records/15715220
- Repository documentation: https://github.com/KM3NeT/KM3OpenOsc.jl
  The saved main-branch README is a timestamped hash snapshot, NOT a pinned
  executable dependency. Pin software before using it for calculations.
- Primary addendum: https://doi.org/10.1007/JHEP10(2025)041
  PDF acquired from https://inspirehep.net/files/0e089d936b2bc815dc4b2f03de81e46c
  and extracted locally. Use explicit publication dates, not search-engine ages.

## Acquired Files

In `data/raw/orca-release-v1/`:

| File | Bytes | Contents described by publisher |
| --- | ---: | --- |
| ORCA6_433kt-y_opendata_v0.5.root | 14294107 | Binned observations, atmospheric muons, neutrino response |
| README.md | 10922 | Schema, weighting instructions and limitations |
| bins_433kt-y_v0.5.json | 2332 | True and reconstructed bin edges |
| chi2_landscape_IO.csv | 54724 | Standard-oscillation inverted-ordering fit surface |
| chi2_landscape_NO.csv | 51927 | Standard-oscillation normal-ordering fit surface |

ROOT SHA256: `79453657367c8b8582f6ec384837e6d0ac3ce62fc45378984d4d6d33c58441c3`.
The ROOT contents have NOT yet been independently inspected; `uproot` is not
installed in the current virtual environment. Schema claims below are from the
release README, not measured local tree counts.

README describes 900 observed bins, 900 muon-background bins, and 592099
nonempty response entries. Three analysis classes: high-purity tracks,
showers, low-purity tracks. Charged-current predictions require response
weights times flux-weighted flavor transition probabilities; neutral-current
weights use summed initial active fluxes in the stated prescription.
This is binned data, not individual timestamped events or light curves.

## Qualification Still Required

1. Independently read ROOT trees; verify counts, bin indices, finite and
   nonnegative weights, observed integer counts, class totals and JSON axes.
2. Pin and inspect the collaboration's implementation and dependencies; obtain
   the specified Honda Frejus solar-minimum, no-mountain flux table. Validate
   exposure/time normalization: the README calls W exposure-scaled but labels
   it GeV*m^2*sr while flux carries per-second units. Resolve from implementation
   and published rate totals before multiplying by any time factor.
3. Reproduce standard-oscillation event spectra using Earth matter propagation,
   antineutrinos, detector response and atmospheric background. Do not substitute
   a vacuum oscillation calculation for the detector prediction.
4. Inventory nuisance response variations, priors and finite-Monte-Carlo
   likelihood inputs. The five-file listing alone does not demonstrate these
   are available. Published profiled chi-square surfaces do NOT supply nuisance
   responses for a different physical model.
5. Only after baseline qualification, choose one physically valid decoherence
   model and assess identifiable differences from standard nuisances. A modified
   transition probability is not uniquely a quantum-gravity signature. This
   standard-oscillation release is not yet verified equivalent to the sample
   used in the separate ORCA decoherence paper.

No parameter scans, model selection, confidence limits or anomaly claims are
justified by this access batch. Next action is the bounded ROOT integrity and
standard-prediction contract check, not another source-only route search.
