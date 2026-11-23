# EPTA Chain Processing Audit

The previous turn acquired a numerical chain and was progress. This batch
retained methods, checked the only top-level archive text file, and ran fixed
descriptive chain diagnostics. No discovery, combined-PTA inference or full
timing-likelihood reproduction is claimed.

## Source Qualification

Retained [2306.16214v1](https://arxiv.org/pdf/2306.16214v1), 2,184,282 bytes,
SHA256 `6ef81b80b1cdae90ee38d742402a8ff6d63e7deb844c53e44ee36adb2f24e3eb`.
`scripts/epta_methods_source.py` also fetched ZIP `file_list.txt` (977 bytes,
CRC verified): directory listing only, no processing instructions.
Receipts: `data/raw/epta-methods-source-v1/receipts.json`.
pdftotext emitted an xref-reconstruction warning but produced readable text;
the paper's HTML independently supports the cited table and method details.

Paper Sections3-4 and Tables1-2: amplitude log-prior[-18,-10], slope[0,7],
DR2new power-law9 bins, DE440, fixed single-pulsar white-noise estimates and
joint inference of other noise terms. PTMCMCSampler was the main sampler with
other samplers used for cross-checks; ENTERPRISE and FORTYTWO likelihoods were
compared. This does not identify the exact sampler version or provenance of
our individual archive member. No explicit burn-in/thinning prescription for
the released file was found in the inspected sources.

## Fixed Diagnostics

Protocol: `epta_chain_diagnostic_protocol_20260925.md`, written before summaries.
Script: `scripts/epta_chain_diagnostics.py`.
Output: `data/derived/epta-chain-diagnostics-v1/results.json`.
Source SHA verified again; all labelled entries finite; GW values within priors.

All-row descriptive 5/50/95 sample quantiles:

| Parameter | 5% | Median | 95% |
| --- | ---: | ---: | ---: |
| gamma | 1.9723 | 2.7108 | 3.9008 |
| log10 A | -14.4174 | -13.9365 | -13.6971 |

Across fixed0%,25%,50% prefix removal, median spread is0.003916 for gamma and
0.001201 for logA. Four consecutive block summaries also retained. Blocks are
not independent MCMC chains; no Rhat or convergence certification is inferred.
All rows remain preserved. No cut was selected for publication agreement.

The displayed paper central values (2.71,-13.94) agree to their rounding with
the uncut sample medians. Endpoints are not an exact reproduction: the paper
table/prose already differ in their lower gamma error (0.71/0.73). Estimator,
burn-in and rounding choices remain unqualified. Do not tune processing to
force agreement or interpret endpoint differences as physical tension.
One quantile/name-mapping unit test and four range-reader tests pass.

## Decision

This establishes a useful descriptive baseline and argues against a large
prefix-removal effect on its medians. It does not validate sampler correctness,
independence from NG15, or modified gravity. Exact package/version identification
is still missing. The2025 NG15 sampler fix must not be assumed to invalidate
all older PTA chains: identify when the affected code was introduced and which
sampling mode this release used before making any such claim.

Next bounded action: inspect the sampler fix's introduction history and the
EPTA-linked analysis repositories for version/processing evidence. If that
cannot qualify this archive member, stop escalating its posterior into a
discovery likelihood. No additional spectral-shape parameters or PTA pooling.
