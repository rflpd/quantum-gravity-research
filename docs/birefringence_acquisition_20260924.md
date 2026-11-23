# Anisotropic birefringence: acquired, not inferred

Date: 2026-09-24. Previous turn was progress: a bounded estimand comparison
closed without manufacturing a discrepancy. This batch acquired a different
physical-test product; it did not reopen scalar MDR or nonlinear ringdown.

Candidate observable: direction-dependent differences in gravitational-wave
polarization propagation in a specified spacetime-symmetry-breaking model.
Such a signal would test modified propagation, not uniquely identify quantum
gravity or a theory of everything. This is an existing test, not a new idea.

## Provenance and integrity

Official release: [LIGO-P2600129-v2](https://dcc.ligo.org/LIGO-P2600129/public),
Section 3.2 SSB archive. The release states CC BY 4.0 unless otherwise noted;
its requested collaboration acknowledgment must accompany any eventual reuse
in a public work. No public release or outreach made here.

Local: `data/raw/gw-birefringence-v1/SSB.tar.gz`

    URL: https://dcc.ligo.org/public/0206/P2600129/002/SSB.tar.gz
    Bytes: 56941608
    SHA256: 615eec957532fc46ee69e32c62ddaee5b3d543eb9ad36c270a2ddf109fbbb56c

`scripts/birefringence_inventory.py` implements serial bounded acquisition,
65 MiB download cap, 512 MiB expanded-size cap, and a 100 GiB free-space floor.
It rejects absolute/traversal paths and non-file/directory archive members.
No filesystem extraction or author-code execution occurs. Partial failures
are retained, not silently overwritten or treated as resumed successfully.
Offline archive hash/inventory replay passed. No publisher checksum has been
verified, so the SHA proves local consistency, not independent authenticity.

The archive contains ten entries, 61,621,460 expanded bytes. The main HDF is
61,513,832 bytes; other files include plotting scripts, a combination module,
README and published figure/table outputs. Inventory and README retained in
`data/raw/gw-birefringence-v1/inventory.json`.

## Inspection and limits

README says the HDF contains event posteriors and weights correcting a
windowing issue and a cosmology sampling difference. Their validity was not
independently tested. HDF sample values have NOT been examined this batch.

The archived `kv5_to_kij_reweighting.py` was read as text, not imported. Its
`once_run` draws weighted event samples, randomly assigns a sign to the third
row, constructs spherical-harmonic columns and performs SVD solves for sixteen
coefficients. This describes code behavior only. It does not establish the
meaning of the third row, the correctness of a global posterior, or a defect.
The source's random-sign construction prevents interpreting a symmetric output
by itself as an independently demonstrated physical null result.

## Next bounded test

Before any posterior combination, read the release plotting script and the
paper's Section 3.2 to fix field names, units, coefficient-sign convention,
likelihood symmetry, priors and which events are included. Inspect HDF schema
without loading every sample. Determine whether a signed common coefficient
is identifiable from the released likelihood information or whether the
release supports only magnitude constraints under declared assumptions.

Do not call an SVD-transformed cloud of samples a joint physical posterior
without deriving its likelihood/prior relationship. No blind search over
harmonic orders, no code installation, no existing 200,000-solve run. If the
release cannot support a distinguishable test, document that promptly rather
than launch another chain of preparatory simulations.

Reproduce inventory: `.venv/bin/python scripts/birefringence_inventory.py`.
Two runs completed successfully; no long-running job remains from this batch.
Cumulative counted scientific-source bytes: 4,347,808,101 (previous
4,290,866,493 plus archive; local generated inventory excluded). No discovery,
parameter limit or experimental deviation inferred. Overall goal remains active.
