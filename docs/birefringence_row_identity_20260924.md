# Cross-release identity: direct prior transfer not qualified

Date: 2026-09-24. Previous turn was progress: selective full-event retrieval.
This batch tested the frozen same-row mapping without downloading more data.

For GW230601_224134, both products contain 28,346 rows. All rows match exactly
in stored order for ra, dec, luminosity_distance and ssb_coeff. Neither sorting
nor fitted transformations were used. The additional comparisons fail:

| Curated vs full field | Maximum absolute difference |
| --- | --- |
| kv5_eff vs kv5 | 1.214769345464759e-13 |
| logL vs log_likelihood | 38.534685059622305 |

These are identity diagnostics, not relative physical errors, likelihood
ratios between models, statistical significance, or evidence of corruption.
Coordinate and coefficient matches strongly support common sample provenance;
they do not validate the subsequent correction/transformation.

The full file records bilby 2.5.2, bilby-tgr 0.2, bilby_pipe 1.6.0 and
bilby.cython 0.5.1 in its package metadata. These version strings are not
source-commit or binary hashes and do not prove the precise runtime code.
No package was installed or executed. A web attempt to inspect a candidate
source URL returned a cache miss, not verified source contents.

The curated README already identifies windowing and cosmology corrections.
They are a plausible reason for the differences, not an independently checked
explanation. The full file's flat kv5 prior therefore cannot be assigned
directly to curated kv5_eff without the transformation and reweighting Jacobian.
Even agreement for one event would not determine all forty event priors.

## Decision

Close direct common-coefficient inference from this attempted prior transfer.
Retain the usable archive and integrity results, but do not multiply curated
marginal densities under a guessed flat prior or run the full SVD as a
discovery statistic. No author error or GR violation established.

This is a lane-specific stop under the predeclared mapping gate, not a claim
that the public products cannot ever support inference. Reopening requires
an explicit verified post-processing map, event prior supports, and a joint
likelihood contract. Do not append another automatic conversion/provenance
subproject to this branch. The generic signed-handedness question was already
unsupported by the supplied magnitude prescription.

Next broader action: assess a physical discriminator with available likelihood
inputs, or a controlled theoretical calculation with a stated novelty case.
Do not equate more file checks or existing-limit reproductions with progress
toward a new physical theory. No discovery probability is assigned.

## Reproducibility

`env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/birefringence_row_identity.py`

Input SHA256 checks pass. Results are retained in
`data/derived/gw-birefringence-v1/row_identity.json`; exact replay passed.
No chain/model test or full-project suite was run; this is a standalone data
comparison. No acquisitions or jobs; cumulative scientific-source count remains
4,375,978,153 bytes. Overall research objective active and unresolved.
