# Discovery Batch 1: Source And Novelty Audit

Date: 2026-09-17. Twelve selected primary papers. Targeted equation-level
reading, not an exhaustive review or independent proof of each paper.
Decision: [batch report](discovery_batch1_20260917.md).

**Subsequent mediation audit:** [seven-paper follow-up](mediation_prior_art_results_20260917.md)
completed later on 2026-09-17. The general transfer/concurrence calculation is
already in van Velsen (2005), Eq. (27); our Bell ceiling is a corollary, not
demonstrated novelty. The transfer-bound search is stopped. This original
twelve-paper ledger and its batch-specific byte counts are retained as history;
the later report supplies the new source hashes and cumulative acquisition.

## Provenance

All PDFs are stored in
`data/raw/physics-bridge-references/discovery-audit-v1/` with adjacent JSON
receipts. The authoritative byte counts, SHA256 hashes, retrieval timestamps,
versioned URLs and resolved URLs are in
[the acquisition ledger](../data/derived/discovery-audit-v1/sources_20260917T101141636217Z.json).
[An offline recheck](../data/derived/discovery-audit-v1/sources_20260917T101402237686Z.json)
verified the same twelve payloads. Hashes establish local byte identity, not
independent publisher attestation, scientific correctness or novelty.

Manifest v1 stopped at Aziz-Howl before storing its oversized payload: its PDF
is 9,357,466 bytes, exceeding that paper's initial 5 MB reservation. No bad or
partial PDF was retained. [Manifest v2](../config/discovery_source_audit_v2.json)
reallocates unused individual reservations; the 39 MB PDF and 40 MB inclusive
ceilings did not increase. The original manifest remains intact. Restart
verified the eight cached papers before fetching the remaining four.

Actual acquisition: 18,033,522 PDF bytes + 4,501 receipt bytes = **18,038,023**.
Previous counted acquisition 2,114,997,815; updated count **2,133,035,838**.
One HTTP request at a time. No observational products or executable author
code acquired. Source-transfer traffic is not measured by this storage ledger.

## Equation, Assumption And Novelty Matrix

The locators below refer to the **pinned versions**, not necessarily journal
equation numbers. Code/data availability is not certified: we acquired PDFs
and their included formulae/figures/appendices, not a released implementation.
No claim of exact numerical replication is made for any of these twelve.

| ID / selected paper | Locators inspected and operative relation | Essential assumptions / consequence for our proposal |
| --- | --- | --- |
| A1 [Feng, Chen, Wu: Metric Reconstruction from Timelike Entanglement Entropy, 2608.16517v1](https://arxiv.org/abs/2608.16517v1), 17 Aug 2026 | Introduction, inverse equations, sec. 3.4.2 and conclusion; eq. (3.95): `H(W)=-(1/f) dz/dW`, `f h=W z^4` | Chosen complex contour, branch and geometric anchor. Three branch functions, two relations. The real/imaginary parts of this complex transform do not supply two independent metric probes. The ambiguity is **KNOWN**, not our discovery. |
| A2 [Wang, Guo: Timelike Entanglement from Spacetime Density Matrices: A Lattice Realization, 2609.10967v1](https://arxiv.org/abs/2609.10967v1), 10 Sep 2026 | Introduction, eqs. (1)-(8): `tr[T(O0 tensor O1)]=Tr[rho0 O0 U^dagger O1 U]`; reduced moments and quadratic lattice Hamiltonian | Free scalar, specified boundary conditions and logarithm/real-time prescriptions. `T` is generally non-Hermitian; do not substitute it for an ordinary positive density matrix. Microscopic temporal construction is **KNOWN**; gravitational dictionary is not supplied by this calculation alone. |
| A3 [Bilson: Extracting spacetimes using the AdS/CFT conjecture, 0807.3695v2](https://arxiv.org/abs/0807.3695v2), 30 Jul 2008 | Secs. 3.1-3.2, eqs. (16)-(23), (33)-(34), conclusion. `ds^2=-f dt^2+dr^2/h+r^2 dOmega^2`; spacelike length fixes `h`, null data then constrain `f` | Static spherical asymptotically AdS class; entanglement/geodesic use in three bulk dimensions; reach limited by circular null orbits. Combining entropy and an independent probe is **KNOWN**. Not a direct planar-black-brane recipe. |
| A4 [Jokela, Ponni: Towards precision holography, 2007.00010v2](https://arxiv.org/abs/2007.00010v2), 14 Jan 2021 | Sec. II, eqs. (3)-(13), statistical model. `a(z)=1+sum a_i f_i(z)`; `(4G_N/R^3 V)dS/dl=1/z_*^3` | Finite noisy entropy data and a restricted AdS5 metric ansatz. Its fixed relation between time and radial components supplies information entropy lacks. Noise-aware inference is **KNOWN**; derived probes are not independent measurements. |
| A5 [Hashimoto: Building bulk from Wilson loops, 2008.10883v2](https://arxiv.org/abs/2008.10883v2), 23 Sep 2020 | Metric/probe definitions, inversion and proof, eqs. (1)-(18). `ds^2=-f dt^2+g dx^2+deta^2`; temporal and spatial Wilson loops constrain `f,g` | String-frame metric, assumed Nambu-Goto dictionary, symmetry, monotonicity and reachable turning points. Extra-probe reconstruction is **KNOWN**, not evidence that all entanglement is a literal string. |
| A6 [Jokela, Liimatainen, Sarkkinen, Tzou: Bulk metric reconstruction from entanglement data via minimal surface area variations, 2504.07016v2](https://arxiv.org/abs/2504.07016v2), 19 Dec 2025 | Secs. 1.2, 3-5; eq. (1.4) radial entropy-derivative inversion; sec. 5 assumes small perturbations and a left inverse of the linearized area map | Fixed gauge/class, regularity, decay and local perturbative assumptions. Higher variations and restricted nonlinear iteration are **KNOWN**. Not a proof of arbitrary Lorentzian action identification. |
| A7 [Fan, Yang: Inverse problem of correlation functions in holography, 2310.10419v3](https://arxiv.org/abs/2310.10419v3), 2 Dec 2025 | Sec. 3, lemmas/conditions, eqs. (3.1)-(3.12). `V=2 dK(rho,rho)/drho`, GLM kernel, two scalar masses and metric boundary-value problem | Static planar class, scalar stability, spectral input and normalization/scale conditions. Two-operator inversion is **KNOWN**. Use latest title/authors; the original 2023 version has different metadata. |
| A8 [Fan, Yang: Application of Solving Inverse Scattering Problem in Holographic Bulk Reconstruction, 2511.12886v2](https://arxiv.org/abs/2511.12886v2), 24 Nov 2025 | Sec. 2.1, eqs. (2.1)-(2.14); sec. 4, eq. (4.1), figs. 8-12 and conclusion | Single scalar at two momenta, noise/truncation and iterative Kramers-Kronig filtering already covered. Both broad proposals are **KNOWN**. Exact filter discretization, subtraction and tail choices remain unreplicated locally. |
| B1 [Aziz, Howl: Classical theories of gravity produce entanglement, 2510.19714v3](https://arxiv.org/abs/2510.19714v3), 1 Jul 2026 | Secs. 4-6, eq. (5), Appendix B.7 and selected later discussion. `H_int=-(1/2) integral h_munu T^munu`; matter propagators retained with classical `h` | Quantum matter field, localized initial/final modes, finite-time and nonrelativistic approximations require reconciliation. Their interpretation is **CONTESTED**. v3 has 51 numbered pages and is not assumed identical to the 2025 journal article cited by critics. |
| B2 [Marletto, Oppenheim, Vedral, Wilson: Classical gravity cannot mediate entanglement, 2511.07348v1](https://arxiv.org/abs/2511.07348v1), 10 Nov 2025 | Main argument pp. 1-4: under claimed isolation `H=(H1+V1) tensor I + I tensor (H2+V2)`, hence product evolution | Their critique concerns inconsistent approximations, the propagator and mediation versus a classical control. Exact product-unitary non-entanglement is **KNOWN**. Applying it requires fixing which subsystem partition and propagations are allowed. |
| B3 [Gundhi, Infantino, Bassi: Can classical theories of gravity produce entanglement?, 2604.19696v3](https://arxiv.org/abs/2604.19696v3), 7 Aug 2026 | Main derivation, eqs. (1)-(17), five-site hopping example; `H=J sum(a^dagger_(n+1)a_n+h.c.)` | Number-conserving quadratic field evolution; distinguishes evolved-particle modes from fixed spatial regions and a projected sector. Diffusion/partition counterexample is **KNOWN**. Latest revision added the lattice example; do not attribute an earlier-version claim to this text. |
| B4 [Tibau Vidal, Iyer: Matter-Field Exchange Generates Entanglement, Not Classical Gravity, 2607.03429v1](https://arxiv.org/abs/2607.03429v1), 3 Jul 2026 | Mechanism/equation scan, eqs. (48)-(57), secs. VI/conclusion. Particle factorization need not imply separability across fixed interferometer modes after exchange/postselection | Indistinguishability, accessible spin modes, postselected sector and success probability matter. Distinct species and barriers are **KNOWN** proposals. A controlled leakage robustness claim needs additional operational assumptions. |

## Selection-Relevant Cross-Checks

The strongest change to A is A8: it explicitly covers **both** measurement
noise and spectral truncation. A proposal merely to test those effects would
not have survived this audit. A4 also illustrates why a fit that recovers the
time metric from equal-time entropy can be importing a metric relation.

B1-B4 cannot be reconciled by voting on titles. Track the Hilbert-space
partition, Hamiltonian terms, limiting order, propagation time, projection
and spin readout. Critics' equation references point to earlier/journal
layouts, not automatically to B1 v3's numbering. A classical parameter
enabling a quantum-matter channel is not by itself a quantum gravitational
mediator. No side's complete perturbation calculation was replicated here.

## Search Trail And Remaining Novelty Risk

Online targeted searches, citation trails and version records were checked
on 2026-09-17. Search themes: timelike entropy two-function reconstruction;
entropy plus null/correlator/Wilson-loop inversion; noisy holographic inverse
problems; scalar momentum reconstruction; and the Aziz-Howl dispute with
particle diffusion, distinguishability and postselection. Within the selected
set, A8 cites A7 and A7 discusses the older null-geodesic approach; B3/B4 discuss
the earlier claims and objections. These supplied backward and forward leads.

Additional adversarial queries after selecting the filter question:

- `"2511.12886" code filtering Kramers Kronig`
- `Kramers Kronig iterative averaging projection idempotent noise Hilbert transform paper`
- `"Kramers-Kronig" "causal noise"`

They exposed substantial older finite-window/analytic-continuation literature.
For example, the [NIST record for Dienstfrey and Greengard (2001)](https://www.nist.gov/publications/analytic-continuation-singular-value-expansions-and-kramers-kronig-analysis)
explicitly describes an ill-posed finite-window problem and regularized
reconstruction. This is a **metadata/abstract lead**, not a thirteenth selected
equation-audited paper. No additional PDF was acquired. It blocks any claim
that finite-window ill-posedness itself is new. Domain-specific optical KK
phase-retrieval methods may apply nonlinear or extra constraints and are not
identical to the simple simultaneous averaging map studied in our proposal.

No author implementation was identified and acquired in this bounded search;
that is not proof none exists. We have not checked every citation, every
journal revision or every numerical detail. The filter's algebra is standard;
whether a method-specific quantitative limitation would be publishably new
is **UNRESOLVED**. Stop after the pilot if only known projection facts remain.

## Post-Pilot Reassessment

The [approved pilot](discovery_filter_results_20260917.md) is now complete.
The cached A8 section 4 and conclusion were rechecked against its actual
scope; no new paper or author code was acquired. Our finite-window synthetic
implementation exhibits conditional noise reduction, tail-dependent bias and
discretization effects. It does not reproduce the source's CFT figures or
establish a novel theorem or a published error. The generic effects remain
prior art. Decision: stop expanding A and prepare B's operational-calibration
question, whose novelty remains unresolved. This is a local source comparison,
not an exhaustive fresh literature search. The twelve original receipts and
acquisition total are unchanged.

## Mediation-Calibration Follow-Up

The approved [calibration batch](quantum_mediation_calibration_results_20260917.md)
is complete. The [pre-run source comparison](quantum_mediation_calibration_derivation_20260917.md)
rechecks B1-B4 and records precise missing prior-art leads. A phase-independent
Bell-fidelity ceiling follows within the declared closed quadratic four-mode
model, with an explicit attaining family and exact numerical checks. That
formula was not found in the inspected sections, but originality across
passive optics/identical-particle entanglement is unresolved. No extra source
was acquired, no full QFT dispute was replicated, and no experiment was fitted.
Proposed next: novelty/model-validity audit before any further scan.

## Recheck Recipe

```bash
.venv/bin/python scripts/audit_discovery_sources.py
.venv/bin/python scripts/audit_discovery_sources.py --fetch-sources
pdftotext -layout data/raw/physics-bridge-references/discovery-audit-v1/fan_yang_2511.12886v2.pdf -
```

The first command is offline; the second acquires only missing pinned PDFs
and rechecks cached receipts. Neither performs a science run. An orphaned
receipt or mismatched payload is an error, not permission to overwrite it.
Wang-Guo's PDF produced a font-type warning from `pdftotext`; the relevant
operator definitions remained readable. No extraction warning was silently
treated as scientific evidence.
