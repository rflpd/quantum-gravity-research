# Released Run Does Not Match the Tested Configuration

## Result

The selected early-time amplitude-test posterior file and the configuration
at the same pinned repository commit have different stored model metadata.
This prevents direct attribution of our current-plugin runtime behavior to
the released run. It is a reproducibility/provenance finding, not new physics,
proof of a wrong posterior, or an allegation about the authors.

| Static setting | Pinned configuration | Released HDF attribute |
| --- | --- | --- |
| ringdown approximant | NRSur7dq4_remove_qqnm | NRSur7dq4_quadratic |
| quadratic mode list | 10 modes | 6 modes |
| omitted parent mode | 224 | not stored |
| parent-fit draw | gaussian | not stored |
| mass-scaled fit grid | 6 7 8 9 10 | not stored |

Both declare toffset=0.001 seconds and the same set of 12 variable parameter
names, including quadratic_tgr. Matching parameter names alone does not
establish matching physical semantics, priors, likelihoods or waveforms.
Missing attributes are not proof that a feature was disabled: they could
reflect implicit defaults or a stripped export.

The only root group is `samples`; no `config_parser` group, software-version
group or source-commit attribute is present. Root attributes identify the
file as `posterior_file`, hierarchical model and dynesty sampler. Posterior
dataset names/shapes were inventoried, but no numerical sample values or
evidence values were read. HDF config pickle deserialization was unnecessary.

The source audit of the current plugin remains valid for that code. Its q=0
and q=1 endpoint interpretation must NOT be transferred to the differently
named released approximant without recovering its implementation. Similarly,
six-versus-ten metadata does not prove that either release is scientifically
invalid. It does establish that our exact-reproduction contract has not passed.

## Verified Acquisition

Repository commit: `74aca485e28cd5a46de595bb55e211f2ebfc3d02`.
Member: `posterior/H1L1-INFERENCE_TGR4.hdf`.
URL: https://raw.githubusercontent.com/yi-fan-wang/nonlinear-ringdown-GW250114/74aca485e28cd5a46de595bb55e211f2ebfc3d02/posterior/H1L1-INFERENCE_TGR4.hdf

- Bytes:90,664,168, below100MiB batch cap.
- Git blob SHA1:0c9f8ed4ea6870186c01c6df015a2c5ddd20c364, verified.
- SHA256:b33a0c662093eb9efc7e8175fdde82cd5030f91e2cd0bd97e15ad80d1d87f052.
- Cumulative retained scientific sources:4,290,834,381bytes.

Local source and receipt: `data/raw/nonlinear-release-v1/`.
Structured comparison: `data/derived/nonlinear-ringdown-inventory-v1/release_metadata.json`.
Scripts: `scripts/nonlinear_release_fetch.py`, `scripts/nonlinear_release_metadata.py`.
Both offline integrity verification and exact metadata-comparison replay pass.
No sampler, posterior fitting, additional event selection or running process.

## Next Decision

Inspect a bounded public history of this HDF member, its configuration and the
old approximant registration. At most three small history/source responses
and4MiB retained text. Determine whether this is an older run retained alongside
updated configs, a documented rename, or an unresolved provenance mismatch.
Do not download additional posterior files just to find a convenient match.

If public history cannot tie exact generating code to the release, retain the
mismatch and defer any claim about the published numerical result. We can
still study the current implementation conditionally, but that is a different
experiment requiring its own nuisance/noise contract. Do not hide that change
of scope. The broader research objective remains active and unachieved.
