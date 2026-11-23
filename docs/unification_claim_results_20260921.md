# Operational Gravity Comparison: Results

Date: 2026-09-21. Approved steps 1-3 COMPLETE.
Decision: **STOP_NO_NOVEL_BOUNDED_COMPARISON_SELECTED**.
This closes the approved screening batch, not the ultimate research objective.

## Outcome

The proposed question leads back to an already-audited dispute. No novel,
controlled model discriminator passed selection. This is not evidence that
quantum gravity is inaccessible, nor a resolution of the entire literature.
No new simulation, empirical fit, theoretical discovery or observation.

1. Claim contract: completed in [the execution contract](unification_claim_contract_20260921.md).
2. Source/assumption comparison: completed below, targeted equation reading of
   five primary texts, with two cached model papers checked for overlap.
3. Selection: no-go; [specialist-review packet](unification_specialist_packet_20260921.md)
   prepared locally. Steps 4-10 NOT launched. No outreach or publication.

## Source And Assumption Matrix

Locators use the pinned arXiv PDFs, not journal numbering. Reading was targeted,
not a replication of every derivation or an exhaustive novelty certification.

| Source | Equations and assumptions | Meaning for this decision |
| --- | --- | --- |
| [Aziz/Howl2510.19714v3](https://arxiv.org/abs/2510.19714v3), 1 July 2026 | Secs.3-5, Eqs.(2),(5),(41)-(58): quantized metric versus classical metric coupled to a quantum scalar field; initially superposed localized N-particle objects. Restricted final branch amplitudes, weak-field/nonrelativistic and long-time approximations. Appendix B.9, pp.39-40, Eqs.(205)-(209), changes to quantum-position boundaries and vacuum amplitudes. | Quantum branch phases and classical-background matter exchange are already calculated. The boundary example is not automatically the same preparation/readout as the bulk-matter experiment. |
| [Di Biagio2511.02683v5](https://arxiv.org/abs/2511.02683v5), 16 September 2026 | Sec.II, pp.3-4, Theorem1/Eqs.(1)-(4): independently initialized mediator, circuit decomposition and classicality. Sec.IV discusses gauge constraints; Sec.V, pp.9-10, Eqs.(15)-(18), includes other quantum matter modes. Sec.VI, p.11, compares existing scaling predictions. | Information-theoretic locality differs from spacetime causality. This is an assumption analysis, not a new matched apparatus likelihood. Its discussion of the earlier discarded-amplitude criticism must not substitute for reading Gundhi v3. |
| [Schneider/Huggett/Linnemann2511.19242v3](https://arxiv.org/abs/2511.19242v3), 14 March 2026 | Sec.2, pp.2-4; Eq.(1), p.3. Classical Newton-Cartan geometry as mediator; quantum comparison uses differing branch geometries. With one common connection the geometry-difference contribution vanishes. Footnote2 explicitly qualifies the mediation notion. | A conditional statement about gravitational mediation, not exclusion of every quantum-matter communication channel in a classical background. The paper itself identifies further derivation questions. No paired noisy-readout model provided. |
| [Gundhi/Infantino/Bassi2604.19696v3](https://arxiv.org/abs/2604.19696v3), 7 August 2026 | Main pp.i-iv, Eqs.(1)-(19), supplementary Secs.I,III-IV. Number-conserving quadratic evolution; product of evolved modes versus fixed spatial partition and projected occupancy sector. Five-site free-hopping example, Eqs.(8),(12)-(14). | Transfer/partition counterexample already published. v3 acknowledges a previous error and is not the original omitted-amplitude-only objection. Its criticism does not mean all modes remain separable under every partition. |
| [Tibau Vidal/Iyer2607.03429v1](https://arxiv.org/abs/2607.03429v1), 3 July 2026 | Secs.IV-VII, pp.11-14, Eqs.(46)-(57). Identical field excitations, exchange, fixed local modes, selected number sector and spin labels. | Matter exchange, postselection, distinct species, barriers and spin-readout qualifications are already discussed. Neither its title nor its rebuttal of an earlier version settles every later criticism. |

## One Model Pair And Common Protocol Screened

Screened pair, not approved production models:

```text
Q: H_int = -(1/2) integral h_hat^(mu nu) T_hat_(mu nu) d^3x
C: H_int = -(1/2) integral h^(mu nu)     T_hat_(mu nu) d^3x
```

These are the two interactions in Aziz/Howl Eqs.(2),(5). C requires a declared
classical source prescription; it is not every possible classical-quantum theory.
Q's Newtonian branch phase in Eq.(41) is proportional to G M^2 t/(hbar d_ij).
Computing that known scaling again does not supply novelty.

Our proposed common protocol would keep the same separated preparations,
interaction time, trapping controls and local recombination, and record BOTH
joint readout outcomes and occupancy failures. A selected-sector witness must
be accompanied by its selection probability; these are not interchangeable
with a mode-entanglement calculation. No noise distribution or trap model was
invented to finish this specification. It remains an input requirement.

Nuisance inputs needing physical calibration include geometry, localization,
mass, coherence, stray interactions, transfer channels, readout error and
selection efficiency. A free nuisance function could erase an apparent
distinction; a fixed zero nuisance could manufacture one. No identifiability
claim is justified without their allowed domains.

## Why No Candidate Passed

| Proposed contribution | Assessment |
| --- | --- |
| Entanglement alone proves a quantum gravitational mediator | Assumptions contested; not an eligible theory-independent conclusion. |
| Clarify evolving modes versus fixed regions | Already addressed in the source matrix and our September17 audit. |
| Compare time/mass scaling of Q and C | Already presented by the cited authors; no new nuisance-controlled calculation selected. |
| Add species labels, barriers, spin or occupancy postselection | Known proposals/qualifications; realistic implementation still needs matched dynamics. |
| General leakage-to-witness ceiling | Prior local branch closed as a known-method corollary; not reopened. |
| Fit noise/response instead | Oppenheim/Sajjad2605.05375v1 Eqs.(80),(89) and Hirotani/Matsumura2603.29230v2 Secs.IV-VI already underlie our closed parameter-map comparison. No new model pair instantiated here. |

The papers do not all answer an identical operational question. Some disagreement
concerns subsystem definitions and mediation; there is also a substantive dispute
about approximations and which propagation remains. We have NOT shown that every
disagreement is semantic, that a published calculation is wrong, or that any
remaining matched calculation is novel and bounded.

## Provenance And Verification

Acquisition/extraction utility: `scripts/unification_claim_sources.py`; manifest:
`config/unification_claim_sources_v1.json`. Execute without `--fetch` for offline
PDF/receipt verification and reproducible `pdftotext -layout` extraction.
Reports: `data/derived/unification-claim-v1/sources_*.json`.
The last report includes cached-source checks and redundant-download identities.

Four PDFs fetched, but only TWO were new to the local archive: Di Biagio and
Schneider et al. Aziz/Howl and Gundhi were redundantly downloaded before the
older discovery-audit directory was checked. Their SHA256 hashes match the
cached copies. This was a cache-search mistake, not new scientific coverage.
Tibau Vidal/Iyer was reused without downloading. No files deleted or old
receipts changed. Count all newly retained duplicates conservatively.

New PDFs plus receipts: **13,156,180 bytes**. Cumulative counted acquisition:
**2,213,979,527 bytes**. The first Aziz/Howl request exceeded a 6 MB individual
reservation and stored nothing; its 9,357,466-byte PDF then passed a 10 MB
reservation within the unchanged 50 MiB total batch cap. Transfer traffic is
not measured by this retained-byte ledger.

Di Biagio text extraction returned a font-type mismatch warning, exit0. PDF
page3 was rendered and inspected against the theorem/state-space text; the
warning remains in the receipt report. Local hashes demonstrate byte identity,
not publisher attestation or scientific correctness. No full historical test
suite or numerical science check was needed or run.

## Restart Rule

Do not automatically schedule another novelty audit or prerequisite batch.
Use the specialist packet to obtain a concrete external theoretical input,
with separate approval before contacting or paying anyone. Until a bounded
new claim and matched inputs exist, this branch stays stopped. Preserve the
older branch closures. The ultimate unification objective remains unfinished.
